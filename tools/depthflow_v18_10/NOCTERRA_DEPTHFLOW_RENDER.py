"""NOCTERRA V18.10: deterministic gentle parallax baseline.

Unlike Wan FLF, no frames are generated independently by diffusion.
The virtual camera path is linear; DepthFlow estimates a depth map
and geometrically renders the frame series from one fixed reference.
"""
from __future__ import annotations

import os
import shutil
from pathlib import Path

from depthflow.scene import DepthScene

ROOT=Path(__file__).resolve().parent
IMAGE=ROOT/'BILDER'/'NOCTERRA_JUNGLE_START.png'
CLOUD=Path.home()/'Nextcloud'/'Nocterra'
DEST=(CLOUD/'NOCTERRA'/'V18_10_DEPTHFLOW') if CLOUD.is_dir() else (ROOT/'ERGEBNISSE')
DEST.mkdir(parents=True,exist_ok=True)
OUTPUT=DEST/'NOCTERRA_V18_10_DEPTHFLOW_CONSTANT_GLIDE_5S_16FPS.mp4'

# DepthFlow needs a FFmpeg executable. On first run imageio-ffmpeg
# provides one; copying into this local directory makes it discoverable.
def ensure_ffmpeg():
    if shutil.which('ffmpeg'):
        return
    try:
        import imageio_ffmpeg
        original=Path(imageio_ffmpeg.get_ffmpeg_exe())
        if not original.exists():
            raise FileNotFoundError(original)
        tools=ROOT/'LOCAL_TOOLS'
        tools.mkdir(exist_ok=True)
        target=tools/'ffmpeg.exe' if os.name=='nt' else tools/'ffmpeg'
        if not target.exists():
            shutil.copy2(original,target)
            if os.name!='nt':
                target.chmod(target.stat().st_mode | 0o111)
        os.environ['PATH']=str(tools)+os.pathsep+os.environ.get('PATH','')
        print('FFmpeg made available locally: '+str(target),flush=True)
    except Exception as exc:
        raise RuntimeError('FFmpeg missing; install ffmpeg in PATH. Reason: '+str(exc))


class ConstantSpeedGlide(DepthScene):
    def update(self):
        # tau: normalized [0,1] animation time, according to DepthFlow docs.
        t=max(0.0,min(1.0,float(self.tau)))
        # Fixed depth projection; no periodic wobble or easing.
        self.state.height=0.27
        self.state.isometric=0.53
        self.state.steady=0.23
        # Linear camera path, gentle parallax over 5 seconds.
        # It is a controlled SIDEWAYS/SLIGHT-VERTICAL glide, not free 3D flight.
        self.state.offset=(-0.045 + 0.090*t, -0.012 + 0.024*t)
        self.state.zoom=1.0


def main():
    if not IMAGE.is_file():
        raise FileNotFoundError('Input image not found: '+str(IMAGE))
    ensure_ffmpeg()
    print('INPUT : '+str(IMAGE),flush=True)
    print('OUTPUT: '+str(OUTPUT),flush=True)
    print('5 seconds / 16 FPS / gentle linear camera trajectory / NO FLF',flush=True)
    scene=ConstantSpeedGlide(backend='headless')
    scene.input(image=IMAGE)
    scene.ffmpeg.h264(preset='medium',crf=17)
    scene.main(output=OUTPUT,fps=16,time=5,width=880,height=1568,ssaa=1.0)
    if not OUTPUT.exists() or OUTPUT.stat().st_size==0:
        raise RuntimeError('DepthFlow returned without a usable video file: '+str(OUTPUT))
    print('VIDEO COMPLETE: '+str(OUTPUT),flush=True)
    if os.name=='nt':
        os.startfile(str(DEST))


if __name__=='__main__':
    main()
