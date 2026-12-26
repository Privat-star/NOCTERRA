import bpy, math
from pathlib import Path
s=bpy.context.scene
def center(y):return 2.5*math.sin(y/11)
def level(y):return .20+sum(.45*(1+math.tanh((y-c)/.42))/2 for c in (15,29,42))
# Eliminate doubled overlapping strips, then create a single contiguous bank surface with a real sloping river edge.
for name in ['Left jungle bank','Right jungle bank','Left bank seamless ground','River left riparian berm','River far riparian berm']:
    o=bpy.data.objects.get(name)
    if o:bpy.data.objects.remove(o,do_unlink=True)
m=bpy.data.materials['Forest floor sediment']
def strip(name,x0,x1,zfun,mat):
    v=[];f=[];n=24
    for j in range(337):
        y=-14+j*.25
        for i in range(n+1):
            t=i/n;x=x0+(x1-x0)*t;v.append((center(y)+x,y,zfun(y,t,x)))
    for j in range(336):
        for i in range(n):
            a=j*(n+1)+i;f.append((a,a+1,a+n+2,a+n+1))
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.update();me.materials.append(mat)
    ob=bpy.data.objects.new(name,me);s.collection.objects.link(ob)
    for p in me.polygons:p.use_smooth=True
strip('Continuous left forest floor',-25,-1.7,lambda y,t,x:level(y)+.74+(.3+.23*math.sin(y*.85+x))*(1-t),m)
strip('Continuous trail river edge',1.72,2.4,lambda y,t,x:level(y)+.73*(1-t)-.10*t,m)
strip('Continuous opposite river bank',6.73,27,lambda y,t,x:level(y)-.12+.92*min(1,t*13)+.18*math.sin(y*.8+x)*min(1,t*8),m)
# Extend low underlying terrain to horizon so banks no longer expose a white void.
base=bpy.data.objects.get('Ground foundation')
if base:base.scale=(2,2,2)
for o in bpy.data.objects:
    if o.name.startswith('Distant forest hills'):
        # use solid thickness to close visible silhouettes under the hills
        mod=o.modifiers.new('Closed terrain volume','SOLIDIFY');mod.thickness=15;mod.offset=-1
# remove regular band appearance; orient material texture vertically and randomize noise
mat=bpy.data.materials['White-water streams']
n=mat.node_tree.nodes
mapping=next(x for x in n if x.type=='MAPPING')
mapping.inputs['Scale'].default_value=(1.8,1.8,.40)
tex=next(x for x in n if x.type=='TEX_NOISE');tex.inputs['Scale'].default_value=9;tex.inputs['Detail'].default_value=6
s.frame_set(1)
d=Path(__file__).resolve().parent
bpy.ops.wm.save_as_mainfile(filepath=str(d/'NOCTERRA_V21_JUNGLE.blend'))
s.cycles.device='CPU';s.cycles.use_denoising=False;s.cycles.samples=10;s.render.resolution_percentage=50
s.render.filepath=str(d/'NOCTERRA_V21_Korrigierte_Vorschau.png');bpy.ops.render.render(write_still=True)
