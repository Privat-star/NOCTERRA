"""NOCTERRA V20.2: procedural motion blockout, Blender 4.5.
Run only in a NEW Blender session: replaces scene objects.
No downloads. Saves a new uniquely named .blend beside the configured base.
Not a photorealistic asset pack. No render is started automatically.
"""
import bpy
import math
import random
from pathlib import Path
from mathutils import Vector

R = random.Random(42871)
scene = bpy.context.scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
scene.render.engine = 'CYCLES'
scene.cycles.device = 'GPU'
scene.cycles.samples = 64
scene.cycles.use_denoising = True
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 50
scene.render.fps = 24
scene.frame_start, scene.frame_end = 1, 720
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = '//render/NOCTERRA_'
scene.world = bpy.data.worlds.new('NOCTERRA Sky')
scene.world.use_nodes = True
nodes = scene.world.node_tree.nodes
sky = nodes.new('ShaderNodeTexSky')
sky.sky_type = 'NISHITA'
sky.sun_elevation = math.radians(42)
sky.sun_rotation = math.radians(35)
scene.world.node_tree.links.new(sky.outputs['Color'], nodes.get('Background').inputs['Color'])
nodes.get('Background').inputs['Strength'].default_value = 0.35

def mat(name, a, b, scale, roughness, bump=0.15, animate_axis=None):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*a, 1)
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    bs = n.get('Principled BSDF')
    bs.inputs['Roughness'].default_value = roughness
    tex = n.new('ShaderNodeTexNoise')
    tex.inputs['Scale'].default_value = scale
    tex.inputs['Detail'].default_value = 4
    coord = n.new('ShaderNodeTexCoord')
    mapping = n.new('ShaderNodeMapping')
    l.new(coord.outputs['Generated'], mapping.inputs['Vector'])
    l.new(mapping.outputs['Vector'], tex.inputs['Vector'])
    ramp = n.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = .25
    ramp.color_ramp.elements[0].color = (*a, 1)
    ramp.color_ramp.elements[1].position = .75
    ramp.color_ramp.elements[1].color = (*b, 1)
    l.new(tex.outputs['Fac'], ramp.inputs['Fac'])
    l.new(ramp.outputs['Color'], bs.inputs['Base Color'])
    bn = n.new('ShaderNodeBump')
    bn.inputs['Strength'].default_value = bump
    bn.inputs['Distance'].default_value = .12
    l.new(tex.outputs['Fac'], bn.inputs['Height'])
    l.new(bn.outputs['Normal'], bs.inputs['Normal'])
    if animate_axis is not None:
        # Continuous translation of the water texture; not a fluid simulation.
        d = mapping.inputs['Location'].driver_add('default_value', animate_axis).driver
        d.expression = 'frame * 0.025'
    return m

sand = mat('Sand and gravel', (.20,.11,.045), (.65,.44,.22), 45, .87)
soil = mat('Mossy ground', (.035,.055,.018), (.19,.24,.065), 24,.9)
stone = mat('Wet basalt', (.025,.039,.045), (.23,.25,.20), 8,.62,.35)
bark = mat('Alien bark', (.07,.045,.02), (.25,.16,.07), 14,.9,.45)
leaf = mat('Canopy', (.025,.10,.018), (.14,.36,.065), 7,.55)
accent = mat('Magenta flora', (.19,.018,.065), (.62,.09,.19), 9,.5)
water = mat('Flowing river', (.012,.13,.16), (.075,.55,.49), 23,.13,.25,1)
falls = mat('Animated cascade', (.11,.37,.45), (.87,.94,.96), 32,.22,.30,2)
foam = mat('Foam bands', (.35,.62,.62), (.95,.98,.99), 18,.33,.2,1)

def mesh(name, verts, faces, material):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new(name, me)
    scene.collection.objects.link(ob)
    ob.data.materials.append(material)
    return ob

def center(y):
    return 2.5 * math.sin(y / 11)
def level(y):
    # The current runs toward the start (negative Y).
    return .20 + sum(.45 * (1 + math.tanh((y-c)/.42))/2 for c in (15, 29, 42))
def path_z(y):
    return level(y)+.75

def strip(name, ys, width, xoffset, zfunc, material, transverse=10):
    v = []
    for y in ys:
        for i in range(transverse+1):
            t = i/transverse
            x = center(y) + xoffset + width * (t-.5)
            v.append((x,y,zfunc(y,t)))
    f = []
    k = transverse+1
    for j in range(len(ys)-1):
        for i in range(transverse):
            q=j*k+i
            f.append((q,q+1,q+k+1,q+k))
    ob=mesh(name,v,f,material)
    for p in ob.data.polygons: p.use_smooth=True
    return ob

ys=[-12+i*.25 for i in range(305)]
strip('Left jungle bank',ys,17,-10.0,lambda y,t:path_z(y)+.25+.28*math.sin(y*.9+t*8),soil)
strip('Sand trail',ys,3.8,0,lambda y,t:path_z(y)+.035*math.cos(y*2+t*8),sand)
strip('Right jungle bank',ys,16,15,lambda y,t:path_z(y)+.20+.35*math.sin(y*.72+t*7),soil)
strip('River',ys,5.1,4.4,lambda y,t:level(y),water)
for y in (15,29,42):
    strip('Cascade foam '+str(y),[y-.7+i*.1 for i in range(15)],4.85,4.4,
          lambda y,t:level(y)+.028,foam)

def sphere(name, loc, scale, material, subdivisions=2):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=subdivisions, location=loc)
    ob=bpy.context.object
    ob.name=name
    ob.scale=scale
    ob.data.materials.append(material)
    for p in ob.data.polygons: p.use_smooth=True
    return ob

for i in range(145):
    y=R.uniform(-6,61)
    x=center(y)+R.choice([-1,1])*R.uniform(2.4,3.1)
    if x>center(y): x+=R.choice([0,4.3])
    s=R.uniform(.25,.95)
    sphere('Riverbank boulder', (x,y,level(y)+.3), (s,s*R.uniform(.6,1.3),s*.65),stone)

for i in range(85):
    y=R.uniform(-8,62)
    side=R.choice([-1,1])
    offset=R.uniform(3.2,12) if side<0 else R.uniform(8,16)
    x=center(y)+side*offset
    z=path_z(y)
    h=R.uniform(4.5,12)
    rad=R.uniform(.12,.42)
    bpy.ops.mesh.primitive_cone_add(vertices=10,radius1=rad*1.35,radius2=rad*.65,
                                    depth=h,location=(x,y,z+h/2))
    trunk=bpy.context.object
    trunk.name='Tree trunk'
    trunk.data.materials.append(bark)
    for j in range(3):
        sphere('Canopy cluster',(x+R.uniform(-1.3,1.3),y+R.uniform(-1.6,1.6),
              z+h+R.uniform(-.7,1)),(R.uniform(1.7,3),R.uniform(1.5,2.7),R.uniform(.7,1.6)),leaf)
for i in range(115):
    y=R.uniform(-4,58)
    x=center(y)+R.choice([-R.uniform(2.1,3.5),R.uniform(7.2,8.5)])
    sphere('Ground foliage',(x,y,path_z(y)+.17),
           (R.uniform(.3,.8),R.uniform(.3,.9),R.uniform(.2,.6)),R.choice([leaf,leaf,leaf,accent]))

# Main waterfall at the head of the valley, with actual changing surface shading.
wy=56
wx=center(wy)+4.4
base=level(wy)
for i in range(17):
    x=wx+(i-8)*.70
    sphere('Waterfall cliff', (x,wy+.9,base+3.1),(.85,1.8,R.uniform(3.0,5.0)),stone)
v=[]; f=[]
for j in range(41):
    t=j/40
    z=base+7.0*(1-t)
    for i in range(25):
        x=wx+(i/24-.5)*4.0
        y=wy-.35-.95*t*t+.07*math.sin(i*1.7+j*.32)
        v.append((x,y,z))
for j in range(40):
    for i in range(24):
        q=j*25+i
        f.append((q,q+1,q+26,q+25))
ob=mesh('Main waterfall sheet',v,f,falls)
for p in ob.data.polygons:p.use_smooth=True
for i in range(12):
    sphere('Waterfall splash zone',(wx+R.uniform(-1.9,1.9),wy-1.6+R.uniform(-.55,.55),base+.05),
           (.45,.55,.08),foam)

# Arc-length resampling of camera path, constant spatial distance per frame.
def pos(y):
    return Vector((center(y),y,path_z(y)+1.55))
dense=[pos(0+46*i/2300) for i in range(2301)]
arc=[0.0]
for a,b in zip(dense,dense[1:]):arc.append(arc[-1]+(b-a).length)
camera_data=bpy.data.cameras.new('NOCTERRA 28mm')
camera_data.lens=28
camera_data.clip_end=250
camera=bpy.data.objects.new('NOCTERRA Continuous Camera',camera_data)
scene.collection.objects.link(camera)
scene.camera=camera
from bisect import bisect_right
def at_distance(d):
    if d<=0:return dense[0]
    if d>=arc[-1]:return dense[-1]
    i=bisect_right(arc,d)-1
    return dense[i].lerp(dense[i+1],(d-arc[i])/(arc[i+1]-arc[i]))
camera.rotation_mode='QUATERNION'
for frame in range(1,721):
    d=arc[-1]*(frame-1)/719
    p=at_distance(d)
    forward=(at_distance(min(d+3,arc[-1]))-at_distance(max(0,d-.5))).normalized()
    target=forward+Vector((.12,0,-.045))
    camera.location=p
    camera.rotation_quaternion=target.to_track_quat('-Z','Y')
    camera.keyframe_insert(data_path='location',frame=frame)
    camera.keyframe_insert(data_path='rotation_quaternion',frame=frame)
for frame,name in ((1,'START'),(241,'10 seconds'),(481,'20 seconds'),(697,'29 seconds')):
    scene.timeline_markers.new(name,frame=frame)
bpy.ops.mesh.primitive_plane_add(size=200, location=(0,30,-.32))
floor=bpy.context.object
floor.name='Ground foundation'
floor.data.materials.append(soil)
bpy.ops.object.select_all(action='DESELECT')
camera.select_set(True)
bpy.context.view_layer.objects.active=camera
scene.sync_mode='FRAME_DROP'
scene.frame_set(1)
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            area.spaces.active.region_3d.view_perspective='CAMERA'
            area.spaces.active.shading.type='SOLID'
            area.spaces.active.shading.color_type='MATERIAL'

dest=Path(__file__).resolve().parent
if not dest.is_dir():
    raise RuntimeError('Expected project folder not found; no file saved.')
out=dest/'NOCTERRA_V20_2_MOTION_BLOCKOUT.blend'
index=1
while out.exists():
    out=dest/f'NOCTERRA_V20_2_MOTION_BLOCKOUT_{index:02}.blend'
    index+=1
bpy.ops.wm.save_as_mainfile(filepath=str(out))
print('Motion blockout saved:',out)
print('Path length / approximate speed:',round(arc[-1],2),round(arc[-1]/(719/24),2))
