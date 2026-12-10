#!/usr/bin/env python3
# NOCTERRA V13: local-only Pika H3 Flex FL2VA four-segment one-click workflow.
# Each segment uses two adjacent anchor images made from one real 4K source.
# The 20 m markers are VISUAL TARGETS, not surveyed physical camera coordinates.
# No paid cloud APIs, no background ChatGPT tasks; runs locally when launched.
import datetime
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

HERE = pathlib.Path(__file__).resolve().parent
SERVER = "http://127.0.0.1:8188"
FOLDER = HERE / "ERGEBNISSE"
FOLDER.mkdir(exist_ok=True)
LOGS = HERE / "logs"
LOGS.mkdir(exist_ok=True)
LOGFILE = LOGS / ("V12_" + datetime.datetime.now().strftime("%Y%m%d_%H%M%S") + ".txt")
NAMES = ["NOCTERRA_V13_START_1536x864.png", "NOCTERRA_V13_END_PATHLEFT_1536x864.png"]
SOURCE_TEMPLATE = HERE / "NOCTERRA_V13_API.json"
SEED = 12802742726693
WIDTH, HEIGHT, FPS, FRAMES = 1536, 864, 24, 124

def info(s):
    message = datetime.datetime.now().strftime("%H:%M:%S") + " | " + str(s)
    print(message, flush=True)
    with LOGFILE.open("a", encoding="utf-8") as fh:
        fh.write(message + "\n")

def json_api(path, payload=None, timeout=60):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        SERVER + path, data=data,
        headers={"Content-Type": "application/json"} if data is not None else {},
        method="POST" if data is not None else "GET",
    )
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return json.load(response)

def upload_image(path):
    boundary = "----NOCTERRA" + uuid.uuid4().hex
    filename = "NV13_" + uuid.uuid4().hex[:8] + "_" + path.name
    raw = path.read_bytes()
    body = (
        (f"--{boundary}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{filename}\"\r\n"
         "Content-Type: image/png\r\n\r\n").encode("utf-8")
        + raw
        + (f"\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"type\"\r\n\r\n"
           f"input\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\n"
           f"false\r\n--{boundary}--\r\n").encode("utf-8")
    )
    req = urllib.request.Request(
        SERVER + "/upload/image", data=body, method="POST",
        headers={"Content-Type": "multipart/form-data; boundary=" + boundary},
    )
    with urllib.request.urlopen(req, timeout=180) as response:
        result = json.load(response)
    name = result.get("name")
    if not name:
        raise RuntimeError("Bild-Upload nicht bestaetigt: " + repr(result))
    info("Bild registriert: " + name)
    return name

def model_names_present(cat):
    checks = [
        ("UNETLoader", "unet_name", "minimax_h3_fl2va_pruned_int8_convrot.safetensors"),
        ("CLIPLoader", "clip_name", "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors"),
        ("VAELoader", "vae_name", "minimax_h3_video_vae_int8_convrot.safetensors"),
        ("VAELoader", "vae_name", "minimax_h3_audio_vae_fp32.safetensors"),
        ("LoraLoaderModelOnly", "lora_name", "pika_h3_flex_fl2va_v1_bf16.safetensors"),
    ]
    for cls, opt, model in checks:
        if cls not in cat:
            raise RuntimeError("Fehlender ComfyUI Node: " + cls)
        values = cat[cls].get("input", {}).get("required", {}).get(opt, [[]])[0]
        if isinstance(values, list) and model not in values:
            raise RuntimeError("Modell ist ComfyUI nicht bekannt: " + model + ". ComfyUI neu starten.")
    info("Modellpruefung: 5 von 5 erfolgreich; keine Downloads erforderlich.")

def video_from_history(record, number):
    found = []
    for node in record.get("outputs", {}).values():
        if not isinstance(node, dict):
            continue
        for items in node.values():
            if not isinstance(items, list):
                continue
            for entry in items:
                if isinstance(entry, dict) and str(entry.get("filename", "")).lower().endswith((".mp4", ".mov", ".mkv", ".webm")):
                    found.append(entry)
    if not found:
        raise RuntimeError("Render fertig, aber keine Videodatei in /history gefunden.")
    entry = found[0]
    params = urllib.parse.urlencode({
        "filename": entry["filename"], "subfolder": entry.get("subfolder", ""),
        "type": entry.get("type", "output")
    })
    path = FOLDER / f"V12_SEGMENT_{number:02d}.mp4"
    with urllib.request.urlopen(SERVER + "/view?" + params, timeout=3600) as remote, path.open("wb") as target:
        shutil.copyfileobj(remote, target)
    if path.stat().st_size < 20000:
        raise RuntimeError("Unerwartet kleine Ausgabedatei: " + str(path))
    info(f"SEGMENT {number} Video: {path.name}, {path.stat().st_size//1024} KiB")
    return path

def await_job(pid, index):
    deadline = time.monotonic() + 3 * 3600
    last_report = 0
    while time.monotonic() < deadline:
        time.sleep(8)
        try:
            record = json_api("/history/" + urllib.parse.quote(pid), timeout=30).get(pid)
        except Exception as exc:
            info("Statusabfrage: " + repr(exc))
            continue
        if not record:
            if time.monotonic() - last_report > 35:
                info(f"Segment {index}: wartet/rendert; prompt_id={pid}")
                last_report = time.monotonic()
            continue
        status = record.get("status", {})
        if status.get("status_str") == "error":
            (LOGS / f"ERROR_SEGMENT_{index}.json").write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
            raise RuntimeError("ComfyUI meldet Renderfehler: " + json.dumps(status.get("messages", []), ensure_ascii=False)[:5000])
        if status.get("completed") or status.get("status_str") == "success":
            info("Render Segment " + str(index) + " abgeschlossen.")
            return video_from_history(record, index)
    raise RuntimeError("Zeitgrenze fuer Render-Status erreicht. prompt_id=" + pid)

def ffmpeg_binary():
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    for p in (r"C:\ffmpeg\bin\ffmpeg.exe", r"C:\Program Files\ffmpeg\bin\ffmpeg.exe"):
        if pathlib.Path(p).exists():
            return p
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        info("FFmpeg nicht vorhanden. Installiere kostenlos das Paket imageio-ffmpeg ...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", "imageio-ffmpeg"])
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()


def remux_high_quality(path):
    """Optional H264 CRF 12 output, never add fake water motion."""
    target = FOLDER / "NOCTERRA_V13_FINAL_CRF12.mp4"
    try:
        ffmpeg = ffmpeg_binary()
        cmd = [ffmpeg, "-y", "-hide_banner", "-loglevel", "error", "-i", str(path),
               "-map", "0:v:0", "-map", "0:a?", "-c:v", "libx264",
               "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p",
               "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(target)]
        info("Kodierung mit H.264 CRF12 (nur Qualitaets-Export, keine Pixel-Wasseranimation).")
        subprocess.run(cmd, check=True)
        if target.is_file() and target.stat().st_size > 20000:
            info("HOCHWERTIGE MP4: " + str(target))
            return target
    except Exception as exc:
        info("CRF12-Export nicht moeglich; Comfy Original bleibt erhalten: " + repr(exc))
    return path

def motion_report(path):
    """Non-destructive analysis only: compare sampled images and river/leaf ROI."""
    try:
        import cv2
        cap = cv2.VideoCapture(str(path))
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        frames = []
        for ix in [0, total//4, total//2, total*3//4, total-1]:
            cap.set(cv2.CAP_PROP_POS_FRAMES, ix)
            ok, frame = cap.read()
            if ok:
                frames.append((ix, cv2.resize(frame, (480, 270))))
        cap.release()
        if len(frames) < 3:
            return
        import numpy as np
        bgr = np.float32
        # River in lower right, foliage in upper/left; differences are proxies, not fluid proof.
        for key, ys, xs in [
            ("Bach", slice(153, 252), slice(295, 470)),
            ("Laub", slice(15, 145), slice(20, 180)),
            ("Gesamtbild", slice(0, 270), slice(0,480))]:
            diffs=[]
            for (_,a),(_,b) in zip(frames, frames[1:]):
                diffs.append(float(np.mean(np.abs(a[ys,xs].astype(np.float32)-b[ys,xs].astype(np.float32)))))
            info(f"Bewegungs-Check {key}, Mittelwerte je 1.3s: " + ", ".join(f"{n:.2f}" for n in diffs))
        info("Hinweis: dieser Pixelvergleich beweist allein weder Wasserfluss noch echte Wegverfolgung.")
    except ImportError:
        info("Optionaler Bewegungscheck: OpenCV/numpy nicht installiert.")
    except Exception as e:
        info("Bewegungscheck nicht verfuegbar: " + repr(e))

def main():
    info("NOCTERRA V13 — Pfad links + lebendiger Fluss und Blaetter — 1 Testclip")
    info("Render 1536x864, 124 Frames, 24 fps, Pika H3 FL2VA, 6 LCM-Schritte.")
    info("Keine nachtraegliche Wasserillusion oder Video-Frame-Anker.")
    for name in NAMES:
        p = HERE / name
        if not p.is_file() or p.stat().st_size < 100000:
            raise RuntimeError("Hochaufloesendes Bild fehlt: " + name)
    stats = json_api("/system_stats", timeout=20)
    info("ComfyUI v" + str(stats.get("system",{}).get("comfyui_version")))
    cat=json_api("/object_info", timeout=90)
    model_names_present(cat)
    if not SOURCE_TEMPLATE.exists():
        raise RuntimeError("17-Node Workflow fehlt: " + str(SOURCE_TEMPLATE))
    g=json.loads(SOURCE_TEMPLATE.read_text(encoding="utf-8"))
    uploaded=[upload_image(HERE/name) for name in NAMES]
    g["1"]["inputs"]["image"]=uploaded[0]
    g["2"]["inputs"]["image"]=uploaded[1]
    g["17"]["inputs"]["filename_prefix"]="NOCTERRA_V13/NOCTERRA_V13_PATH_LEFT_WATER_WIND"
    # Preserve official node codec settings; high quality comes from separate CRF12 export.
    g["17"]["inputs"]["format"]="auto"
    g["17"]["inputs"]["codec"]="auto"
    (LOGS/"V13_SUBMITTED_GRAPH.json").write_text(json.dumps(g,indent=2,ensure_ascii=False),encoding="utf-8")
    info("START Pika Video-Render — beide Bilder erfolgreich hochgeladen.")
    try:
        result=json_api("/prompt", {"prompt":g,"client_id":uuid.uuid4().hex},timeout=120)
    except urllib.error.HTTPError as ex:
        detail=ex.read().decode("utf-8","replace")
        raise RuntimeError("ComfyUI Graph abgelehnt: "+detail[:3000])
    pid=result.get("prompt_id")
    if not pid:
        raise RuntimeError("Keine prompt_id: "+repr(result))
    info("PROMPT-ID BESTAETIGT: "+pid)
    path=await_job(pid, 1)
    info("ORIGINALGERENDERTES VIDEO: "+str(path))
    motion_report(path)
    final=remux_high_quality(path)
    info("FERTIG: "+str(final))
    info("Bitte den Clip visuell pruefen: Fuessweg links, Wasserstroemung, Blaetterwind, keine Szenenspruenge.")
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        info("Abbruch am Terminal. Ein bereits gestarteter ComfyUI-Job kann weiterlaufen.")
        sys.exit(130)
    except Exception as exc:
        info("FEHLER: "+repr(exc))
        sys.exit(1)
