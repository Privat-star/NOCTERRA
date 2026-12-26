"""Render V21 locally with RTX OptiX, no CPU fallback. New output directory per run."""
import bpy, sys, datetime
from pathlib import Path
p=Path(bpy.data.filepath).parent
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
seconds=int(args[0]) if args else 6
if seconds not in (6,30): raise RuntimeError('Choose 6 or 30 seconds.')
prefs=bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX'
prefs.get_devices()
gpu=[d for d in prefs.devices if d.type=='OPTIX' and '4090' in d.name]
if not gpu:gpu=[d for d in prefs.devices if d.type=='OPTIX']
if not gpu:raise RuntimeError('No OptiX GPU detected; no silent CPU fallback.')
for d in prefs.devices:d.use=(d in gpu)
s=bpy.context.scene
s.render.engine='CYCLES';s.cycles.device='GPU';s.cycles.samples=64;s.cycles.use_denoising=True
s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100
s.render.fps=24;s.frame_start=1;s.frame_end=24*seconds;s.frame_step=1
s.render.image_settings.file_format='FFMPEG';s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264';s.render.ffmpeg.constant_rate_factor='HIGH';s.render.ffmpeg.audio_codec='NONE'
out=p/'ERGEBNISSE'/datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
out.mkdir(parents=True,exist_ok=False)
s.render.filepath=str(out/f'NOCTERRA_V21_{seconds}s_')
print('GPU:',[d.name for d in gpu], 'Output:',out,flush=True)
bpy.ops.render.render(animation=True)
print('COMPLETE:', list(out.glob('*.mp4')),flush=True)
