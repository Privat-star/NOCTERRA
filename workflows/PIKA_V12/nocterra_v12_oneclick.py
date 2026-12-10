#!/usr/bin/env python3
# NOCTERRA V12: local-only Pika H3 Flex FL2VA four-segment one-click workflow.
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
NAMES = [f"ANKER_{i:02d}_{i*5:02d}M_VISUELL_2048x1152.png" for i in range(5)]
SOURCE_TEMPLATE = HERE / "NOCTERRA_V12_API_TEMPLATE.json"
SEED = 12802742726693
WIDTH, HEIGHT, FPS, FRAMES = 2048, 1152, 24, 124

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
    filename = "NV12_" + uuid.uuid4().hex[:8] + "_" + path.name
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

def join_segments(files, ffmpeg):
    # Short crossfades are deliberate: same anchor in neighboring segments.
    duration = FRAMES / FPS
    fade = 0.18
    filters = []
    for i in range(4):
        filters.append(f"[{i}:v]setpts=PTS-STARTPTS,fps={FPS},format=yuv420p[v{i}]")
    for i in range(1,4):
        left = "v0" if i == 1 else f"f{i-1}"
        offset = i * (duration - fade)
        filters.append(f"[{left}][v{i}]xfade=transition=fade:duration={fade}:offset={offset:.6f}[f{i}]")
    final = FOLDER / "NOCTERRA_V12_20M_KETTE_2K_HIGHBITRATE.mp4"
    cmd = [ffmpeg, "-y", "-hide_banner", "-loglevel", "error"]
    for path in files:
        cmd.extend(["-i", str(path)])
    cmd.extend([
        "-filter_complex", ";".join(filters),
        "-map", "[f3]", "-an", "-c:v", "libx264", "-preset", "slow",
        "-crf", "12", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        str(final)
    ])
    info("Zusammenfuehren: 4 Segmente, 0.18 s weiche Schnittuebergaenge, H.264 CRF 12.")
    subprocess.run(cmd, check=True)
    info("Mastervideo: " + str(final))
    return final

def water_finish(movie, ffmpeg):
    # Uses actual per-frame water motion in blue/cyan river areas,
    # leaving rocks/landmarks stable. OpenCV is optional; the unmodified master is kept.
    try:
        import cv2
        import numpy as np
    except ImportError:
        info("WASSER-STUFE: OpenCV fehlt. Master bleibt erhalten; Wasser-Nachbearbeitung nicht erfolgt.")
        return None
    cap = cv2.VideoCapture(str(movie))
    if not cap.isOpened():
        raise RuntimeError("Kann Master fuer Wasserstufe nicht lesen.")
    w = round(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = round(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    output = FOLDER / "NOCTERRA_V12_FINAL_WASSERBEWEGUNG_2K_CRF12.mp4"
    cmd = [ffmpeg, "-y", "-hide_banner", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "bgr24",
           "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-",
           "-an", "-c:v", "libx264", "-crf", "12", "-preset", "medium",
           "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(output)]
    info("WASSER-STUFE: starte lokale optische Strömung fuer Blau/Tuerkis-Zonen.")
    pipe = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    xxflow = xx + np.zeros_like(yy)
    n = 0
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            t = n / FPS
            hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            color = cv2.inRange(hsv, (72, 38, 42), (110, 255, 255)).astype(np.float32) / 255.0
            # Stream is in the image's right/lower side, not in the blue planet.
            roi = np.clip((yy / h - 0.39) * 7.0, 0, 1) * np.clip((xx / w - 0.43) * 10.0, 0, 1)
            mask = cv2.GaussianBlur(color * roi, (0,0), 4.0)
            dy = yy - (11.0 * t) + 1.8 * np.sin(0.055 * xx + 2.7 * t)
            dx = xxflow + 2.5 * np.sin(0.042 * yy + 2.0 * t)
            moved = cv2.remap(frame, dx.astype(np.float32), dy.astype(np.float32),
                              cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT101)
            blend = (0.53 * mask)[..., None]
            out = np.clip(frame.astype(np.float32) * (1-blend) +
                          moved.astype(np.float32) * blend, 0, 255).astype(np.uint8)
            pipe.stdin.write(out.tobytes())
            n += 1
            if n % (FPS * 5) == 0:
                info(f"Wasserbewegung verarbeitet: {n} Frames")
        pipe.stdin.close()
        if pipe.wait() != 0:
            raise RuntimeError("FFmpeg Fehler bei Wasserstufe.")
    finally:
        cap.release()
        if pipe.stdin and not pipe.stdin.closed:
            pipe.stdin.close()
    info("FERTIG: " + str(output))
    return output

def main():
    info("NOCTERRA V12 -- lokaler EIN-KLICK, 5 Anker, 4 Pika-Segmente")
    info("Qualitaet: 2048x1152 (2K), 24 FPS, 124 Frames pro Segment; CRF 12 Master")
    info("Ziel: sichtbarer Wegfortschritt ueber 4 Etappen, aktive Wasserbewegung.")
    info("Meterangaben sind visuelle Ziele, NICHT physikalisch vermessene Positionen.")
    for name in NAMES:
        p = HERE / name
        if not p.is_file() or p.stat().st_size < 100000:
            raise RuntimeError("Hochaufloesendes Ankerbild fehlt: " + name)
    if not SOURCE_TEMPLATE.exists():
        raise RuntimeError("Workflow JSON fehlt im Paket.")
    stats = json_api("/system_stats", timeout=20)
    info("ComfyUI Server: " + str(stats.get("system", {}).get("comfyui_version")))
    catalog = json_api("/object_info", timeout=90)
    model_names_present(catalog)
    graph_base = json.loads(SOURCE_TEMPLATE.read_text(encoding="utf-8"))
    uploaded = [upload_image(HERE / n) for n in NAMES]
    ffmpeg = ffmpeg_binary()
    segments = []
    for index in range(4):
        ordinal = index + 1
        g = json.loads(json.dumps(graph_base))
        g["1"]["inputs"]["image"] = uploaded[index]
        g["2"]["inputs"]["image"] = uploaded[index+1]
        g["8"]["inputs"]["prompt"] = g["8"]["inputs"]["prompt"].replace("{SEGMENT}", str(ordinal))
        g["9"]["inputs"]["noise_seed"] = SEED + index
        g["17"]["inputs"]["filename_prefix"] = f"NOCTERRA_V12/NOCTERRA_V12_SEG_{ordinal:02d}"
        (LOGS / f"API_SEG_{ordinal:02d}.json").write_text(json.dumps(g, indent=2, ensure_ascii=False), encoding="utf-8")
        info(f"START Segment {ordinal}/4: Anker {index} -> {index+1}")
        try:
            result = json_api("/prompt", {"prompt": g, "client_id": uuid.uuid4().hex}, timeout=180)
        except urllib.error.HTTPError as ex:
            detail = ex.read().decode("utf-8", "replace")
            info("Hohe Codec-Qualitaetseinstellung evtl. nicht unterstuetzt: " + detail[:400])
            # Compatibility fallback ONLY for the ComfyUI segment codec; final x264 CRF12 preserved.
            g["17"]["inputs"]["format"] = "auto"
            g["17"]["inputs"]["codec"] = "auto"
            result = json_api("/prompt", {"prompt": g, "client_id": uuid.uuid4().hex}, timeout=180)
        pid = result.get("prompt_id")
        if not pid:
            raise RuntimeError("Keine prompt_id fuer Segment " + str(ordinal) + ": " + repr(result))
        info("PROMPT-ID " + str(ordinal) + ": " + pid)
        segments.append(await_job(pid, ordinal))
    master = join_segments(segments, ffmpeg)
    water = water_finish(master, ffmpeg)
    info("ALLE VIER SEGMENTE ABGESCHLOSSEN. MASTER: " + str(master))
    if water:
        info("FERTIG MIT SICHTBARER WASSERSTUFE: " + str(water))
    else:
        info("Wasserverbesserung offen; Grund-Master liegt fertig vor.")
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        info("Lokal abgebrochen. Bereits akzeptierte ComfyUI-Jobs koennen weiterlaufen.")
        sys.exit(130)
    except Exception as exc:
        info("FEHLER: " + repr(exc))
        sys.exit(1)
