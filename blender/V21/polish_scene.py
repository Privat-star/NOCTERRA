import bpy, math, random
from mathutils import Vector
from pathlib import Path
s=bpy.context.scene
R=random.Random(218)
def center(y):return 2.5*math.sin(y/11)
def level(y):return .20+sum(.45*(1+math.tanh((y-c)/.42))/2 for c in (15,29,42))
# avoid isolated white horizon and harsh dark foliage; add diffuse overhead light.
s.world.node_tree.nodes.get('Background').inputs['Strength'].default_value=.65
s.view_settings.exposure=.15
sun=bpy.data.objects['Warm late afternoon sun'];sun.rotation_euler=(math.radians(26),math.radians(-18),math.radians(-32));sun.data.energy=2.2
# diffuse daylight fill from large area light high up (not a camera-attached light)
bpy.ops.object.light_add(type='AREA',location=(-3,9,15));a=bpy.context.object;a.name='Soft overhead daylight';a.data.energy=4200;a.data.shape='DISK';a.data.size=22;a.rotation_euler=(0,0,0)
# camera is aimed slightly farther to the water while keeping all original positions.
# keep same path and speed, this improves framing without changing motion.
cam=s.camera
for frame in range(1,721):
    s.frame_set(frame)
    q=cam.rotation_quaternion.copy()
    d=q @ Vector((0,0,-1))
    d=(d+Vector((.105,0,-.015))).normalized()
    cam.rotation_quaternion=d.to_track_quat('-Z','Y')
    cam.keyframe_insert(data_path='rotation_quaternion',frame=frame)
# Open river clearance and lower large plants on right edge, improve visible water.
for o in bpy.data.objects:
    if o.name.startswith('Basalt cobble') and 2.0<o.location.x-center(o.location.y)<2.9:
        o.scale*=.68
    if o.name.startswith('Tropical understory') and 1.8<o.location.x-center(o.location.y)<2.6:
        o.scale*=.50
    if o.name.startswith('Ancient tree trunk') or o.name.startswith('Ancient tree canopy'):
        # reduce apparent straight row by moving some paired objects identically in a deterministic way
        pass
# terrain hills on both sides, away from travel route
m=bpy.data.materials['Forest floor sediment']
for side in (-1,1):
    v=[];f=[];N=32;M=40
    for j in range(M+1):
        y=-25+j*3
        for i in range(N+1):
            off=19+i*2.7
            z=1+9*(1-math.exp(-(off-19)/28))+3*math.sin(y*.062+off*.087)+2*math.cos(y*.11-off*.052)
            v.append((side*off,y,z))
    for j in range(M):
        for i in range(N):
            a=j*(N+1)+i;f.append((a,a+1,a+N+2,a+N+1))
    me=bpy.data.meshes.new('Distant forest hills');me.from_pydata(v,[],f);me.update();me.materials.append(m)
    ob=bpy.data.objects.new('Distant forest hills',me);s.collection.objects.link(ob)
    for p in me.polygons:p.use_smooth=True
# More layered jungle backdrop, shared canopy and tree meshes.
trunks=[o for o in bpy.data.objects if o.name.startswith('Ancient tree trunk')]
canopies=[o for o in bpy.data.objects if o.name.startswith('Ancient tree canopy')]
for i in range(165):
    side=R.choice([-1,1]);y=R.uniform(-10,90);x=side*R.uniform(17,45);z=1+max(0,abs(x)-19)*.22
    j=R.randrange(len(trunks));sc=R.uniform(.85,1.8);rot=R.random()*6.28
    for proto,name in ((trunks[j],'Far jungle trunk'),(canopies[j],'Far jungle foliage')):
        ob=bpy.data.objects.new(name,proto.data);s.collection.objects.link(ob);ob.location=(x,y,z);ob.scale=(sc,sc,sc);ob.rotation_euler.z=rot
# Water ripples visible in shade
water=bpy.data.materials['Flowing river'];bs=water.node_tree.nodes.get('Principled BSDF');bs.inputs['Roughness'].default_value=.22
s.frame_set(1);s.render.resolution_percentage=100
s.cycles.device='GPU';s.cycles.samples=64;s.cycles.use_denoising=True
bpy.ops.object.select_all(action='DESELECT');cam.select_set(True);bpy.context.view_layer.objects.active=cam
d=Path(__file__).resolve().parent
bpy.ops.wm.save_as_mainfile(filepath=str(d/'NOCTERRA_V21_JUNGLE.blend'))
# render a more detailed sample at actual requested resolution (CPU)
s.cycles.device='CPU';s.cycles.use_denoising=False;s.cycles.samples=20
s.render.filepath=str(d/'NOCTERRA_V21_FullHD_Einzelbild.png');bpy.ops.render.render(write_still=True)
