"""One-click local launcher for an independent DepthFlow installation.

Does not modify the ComfyUI Python installation. Installs the open-source
third-party DepthFlow distribution into a dedicated local virtualenv.
"""
from __future__ import annotations

import datetime as dt
import os
import subprocess
import sys
import traceback
from pathlib import Path

HERE=Path(__file__).resolve().parent
VENV=Path(os.environ.get("LOCALAPPDATA", str(Path.home()/"AppData"/"Local")))/"NOCTERRA"/"V18_10_DEPTHFLOW"/"venv"
LOGDIR=HERE/"LOGS"
LOGDIR.mkdir(exist_ok=True)
LOG=LOGDIR/"depthflow_start.log"


def note(message: str):
    stamp=dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    print(f"[{stamp}] {message}",flush=True)
    with LOG.open('a',encoding='utf8') as f:
        f.write(f"[{stamp}] {message}\n")


def run(cmd: list[str], cwd=HERE):
    note("Command: " + " ".join(str(c) for c in cmd))
    proc=subprocess.Popen(cmd,cwd=str(cwd),stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,errors='replace',bufsize=1)
    with LOG.open('a',encoding='utf8') as f:
        assert proc.stdout is not None
        for line in proc.stdout:
            print(line,end='',flush=True)
            f.write(line)
        status=proc.wait()
    if status:
        raise RuntimeError(f"Command failed (exit code {status}). See {LOG}")


def main():
    note("=== NOCTERRA V18.10: deterministic DepthFlow camera pilot ===")
    note(f"System Python: {sys.executable}, version {sys.version.split()[0]}")
    if not ((3,10)<=sys.version_info[:2]<(3,14)):
        raise RuntimeError("Please use Python 3.10-3.13 (Python 3.12 recommended)")
    py=VENV/"Scripts"/"python.exe" if os.name=='nt' else VENV/"bin"/"python"
    VENV.parent.mkdir(parents=True,exist_ok=True)
    if not py.exists():
        note("Creating Python environment OUTSIDE Nextcloud (does NOT change ComfyUI)...")
        run([sys.executable,"-m","venv",str(VENV)])
    marker=VENV/"NOCTERRA_DEPTHFLOW_READY_v1.0.1"
    if not marker.exists():
        note("First use: installing free DepthFlow 1.0.1 and FFmpeg helper. Internet + disk space required.")
        run([str(py),"-m","pip","install","--disable-pip-version-check","depthflow==1.0.1","imageio-ffmpeg"])
        marker.write_text("depthflow==1.0.1\n",encoding='utf8')
    note("Running the fixed-speed 5-second camera test (no ComfyUI sampling, no FLF)...")
    run([str(py),str(HERE/"NOCTERRA_DEPTHFLOW_RENDER.py")])
    note("SUCCESS: video creation completed; inspect your output folder.")


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        note("ERROR: "+str(exc))
        with LOG.open('a',encoding='utf8') as file:
            traceback.print_exc(file=file)
        sys.exit(1)
