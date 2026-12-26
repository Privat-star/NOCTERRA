"""Upgrade NOCTERRA 30-second camera blockout. Run with the V20.2 .blend loaded."""
import bpy, math, random
from mathutils import Vector
from pathlib import Path
from math import sin, cos, pi
R=random.Random(310721)
s=bpy.context.scene
def center(y):return 2.5*sin(y/11)
def level(y):return .20+sum(.45*(1+math.tanh((y-c)/.42))/2 for c in (15,29,42))
def pathz(y):return level(y)+.75
# remove placeholders, retain camera, original terrain and river.
for ob in list(bpy.data.objects):
    if ob.name.startswith(('Tree trunk','Canopy cluster','Ground foliage','Riverbank boulder','Waterfall cliff','Waterfall splash zone','Main waterfall sheet','Cascade foam')):
        bpy.data.objects.remove(ob,do_unlink=True)
def mat(name,a,b,scale,rough=.7,bump=.15):
    m=bpy.data.materials.new(name);m.diffuse_color=(*a,1);m.use_nodes=True
    n=m.node_tree.nodes;l=m.node_tree.links;bs=n.get('Principled BSDF')
    bs.inputs['Roughness'].default_value=rough
    tex=n.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=scale;tex.inputs['Detail'].default_value=5;tex.inputs['Roughness'].default_value=.73
    coord=n.new('ShaderNodeTexCoord');l.new(coord.outputs['Object'],tex.inputs['Vector'])
    ramp=n.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].position=.2;ramp.color_ramp.elements[0].color=(*a,1);ramp.color_ramp.elements[1].position=.8;ramp.color_ramp.elements[1].color=(*b,1)
    l.new(tex.outputs['Fac'],ramp.inputs['Fac']);l.new(ramp.outputs['Color'],bs.inputs['Base Color'])
    bn=n.new('ShaderNodeBump');bn.inputs['Strength'].default_value=bump;bn.inputs['Distance'].default_value=.12;l.new(tex.outputs['Fac'],bn.inputs['Height']);l.new(bn.outputs['Normal'],bs.inputs['Normal'])
    return m
stone=mat('Weathered dark volcanic stone',(.021,.027,.021),(.19,.21,.15),3.7,.76,.65)
moss=mat('Dense forest moss',(.015,.028,.004),(.19,.29,.035),12,.9,.4)
bark=mat('Old tree bark',(.023,.013,.008),(.15,.081,.034),9,.93,.8)
sand=mat('Weathered trail fine gravel',(.077,.045,.02),(.37,.25,.12),20,.87,.3)
forest=mat('Forest floor sediment',(.023,.031,.009),(.14,.14,.045),6,.95,.5)
leaves=[]
for i,(a,b) in enumerate([((.014,.055,.009),(.11,.29,.025)),((.022,.075,.009),(.23,.39,.042)),((.019,.08,.027),(.06,.32,.15)),((.055,.10,.01),(.37,.43,.075))]):
    m=mat('Living leaf '+str(i),a,b,4,.43,.12);bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Subsurface Weight'].default_value=.06;leaves.append(m)
flower=mat('Orchid violet',(.23,.009,.05),(.84,.12,.32),9,.5,.08)
def mesh(name,verts,faces,materials,indices=None):
    me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update()
    for m in materials:me.materials.append(m)
    if indices:
        for p,i in zip(me.polygons,indices):p.material_index=i
    ob=bpy.data.objects.new(name,me);s.collection.objects.link(ob)
    for p in me.polygons:p.use_smooth=True
    return ob
def inst(data,name,loc,scale=(1,1,1),rot=0):
    ob=bpy.data.objects.new(name,data);s.collection.objects.link(ob);ob.location=loc;ob.scale=scale;ob.rotation_euler.z=rot;return ob
# real leaf blades, curved surfaces with central vein ridges; assembled into compact mesh assets.
def blade(v,f,ix,origin,axis,length,width,arch,mi):
    o=Vector(origin);d=Vector(axis).normalized();side=d.cross(Vector((0,0,1)))
    if side.length<.05:side=Vector((1,0,0))
    side.normalize();start=len(v)
    for j in range(7):
        t=j/6;w=width*(sin(pi*t)**.75)*(.94+.06*cos(t*20))
        c=o+d*(length*t)+Vector((0,0,arch*sin(pi*t)-.18*length*t*t))
        v.extend([tuple(c-side*w),tuple(c+Vector((0,0,width*.18*sin(pi*t)))),tuple(c+side*w)])
    for j in range(6):
        a=start+j*3;f.extend([(a,a+3,a+4,a+1),(a+1,a+4,a+5,a+2)]);ix.extend([mi,mi])
def plant_mesh(k):
    v=[];f=[];ix=[]
    for j in range(10):
        theta=2*pi*j/10+R.uniform(-.22,.22);d=Vector((cos(theta),sin(theta),R.uniform(.12,.6)))
        length=R.uniform(.65,1.3);arch=R.uniform(.26,.65)
        if k==0: # fern: leaflets down both sides of frond
            for n in range(1,11):
                t=n/12;pos=d*length*t+Vector((0,0,arch*sin(pi*t)))
                side=Vector((-sin(theta),cos(theta),.15))
                for sign in (-1,1):blade(v,f,ix,pos,side*sign+d*.36,.24*sin(pi*t)**.6,.035,0,j%4)
        else:blade(v,f,ix,(0,0,0),d,length,R.uniform(.105,.27),arch,j%4)
    ob=mesh('Fern prototype' if k==0 else 'Broadleaf prototype',v,f,leaves,ix)
    data=ob.data;bpy.data.objects.remove(ob,do_unlink=True);return data
fern=plant_mesh(0);broad=plant_mesh(1)
# uneven rocks (shared mesh prototypes)
rocks=[]
for k in range(8):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3)
    ob=bpy.context.object
    for v in ob.data.vertices:
        q=v.co;fac=1+.13*sin(q.x*8+k)*cos(q.y*7+q.z*6)+.08*sin(q.z*15+k)
        v.co*=fac
    for p in ob.data.polygons:p.use_smooth=True
    ob.data.materials.append(stone);rocks.append(ob.data);bpy.data.objects.remove(ob,do_unlink=True)
for name,material in [('Sand trail',sand),('Left jungle bank',forest),('Right jungle bank',forest),('Ground foundation',forest)]:
    ob=bpy.data.objects.get(name)
    if ob:ob.data.materials.clear();ob.data.materials.append(material)
# fill gaps between bank surfaces: continuous ground under river and track.
def strip(name,x0,x1,zfun,material):
    v=[];f=[];n=12
    for j in range(337):
        y=-14+j*.25
        for i in range(n+1):
            t=i/n;x=x0+(x1-x0)*t
            v.append((center(y)+x,y,zfun(y,t,x)))
    for j in range(336):
        for i in range(n):
            a=j*(n+1)+i;f.append((a,a+1,a+n+2,a+n+1))
    return mesh(name,v,f,[material])
strip('Left bank seamless ground',-24,-1.7,lambda y,t,x:pathz(y)-.08+(.5+.45*sin(y*.85+x))*(1-t),forest)
strip('River left riparian berm',1.8,2.4,lambda y,t,x:pathz(y)-.03-(.6*t),moss)
strip('River far riparian berm',6.9,10,lambda y,t,x:level(y)+.10+.8*t+.2*sin(y*1.1+x)*t,moss)
# rock placements and leaf undergrowth
for i in range(440):
    y=R.uniform(-4,65); side=R.choice([-1,1]);x=center(y)+ (R.uniform(-4,-2.05) if side<0 else R.choice([R.uniform(2.0,2.8),R.uniform(6.75,9.5)]))
    size=R.uniform(.13,.73)
    z=pathz(y)-.05 if x<center(y)+2.25 else level(y)+.15
    inst(R.choice(rocks),'Basalt cobble',(x,y,z),(size*1.2,size,size*R.uniform(.35,.8)),R.random()*6.28)
for i in range(1050):
    y=R.uniform(-5,70);side=R.choice([-1,1]);off=R.uniform(-13,-2.1) if side<0 else R.choice([R.uniform(2.0,2.4),R.uniform(7.7,17)])
    z=pathz(y)+R.uniform(.02,.18)
    sz=R.uniform(.32,.92) if abs(off)<4 else R.uniform(.5,1.5)
    inst(R.choice([fern,broad,broad]),'Tropical understory',(center(y)+off,y,z),(sz,sz,sz),R.random()*6.28)
# fallen twigs / gravel near path edges
for i in range(460):
    y=R.uniform(-4,65);off=R.choice([-1,1])*R.uniform(1.05,1.8);sc=R.uniform(.022,.115)
    inst(R.choice(rocks),'Trail gravel',(center(y)+off,y,pathz(y)+.02),(sc,sc*.75,sc*.45),R.random()*6.28)
# tubular tree limbs combined into one mesh; irregular taper
def tube(v,f,points,radii,sides=10):
    start=len(v)
    for j,P in enumerate(points):
        P=Vector(P);direction=Vector(points[min(j+1,len(points)-1)])-Vector(points[max(0,j-1)])
        d=direction.normalized();u=d.cross(Vector((0,1,0)))
        if u.length<.1:u=d.cross(Vector((1,0,0)))
        u.normalize();w=d.cross(u)
        for k in range(sides):
            a=2*pi*k/sides;rad=radii[j]*(1+.13*sin(k*3+j*.6));v.append(tuple(P+rad*(u*cos(a)+w*sin(a))))
    for j in range(len(points)-1):
        for k in range(sides):
            a=start+j*sides+k;b=start+j*sides+(k+1)%sides;f.append((a,b,b+sides,a+sides))
def tree_mesh(k):
    v=[];f=[];cv=[];cf=[];ix=[]
    h=R.uniform(8.5,12);rad=R.uniform(.24,.48);lean=R.uniform(-.6,.6)
    ps=[(lean*(j/8)**1.5,.23*sin(j*.7),h*j/8) for j in range(9)]
    tube(v,f,ps,[rad*(1.0-.84*j/8)*(1+.45*(j==0)) for j in range(9)],14)
    for j in range(7):
        a=j*2*pi/7;end=Vector((cos(a)*R.uniform(1.1,2.2),sin(a)*R.uniform(1.1,2.2),.04))
        tube(v,f,[ps[1],(end.x*.35,end.y*.35,.43),end],[rad*.55,rad*.4,.04],8)
    for j in range(12):
        t=.51+.44*j/11;a=j*2.399+k;length=R.uniform(1.5,3.8)*(1-.3*j/12)
        p=Vector((lean*t,0,h*t));d=Vector((cos(a),sin(a),R.uniform(.2,.8)));end=p+d*length
        tube(v,f,[p,p+d*length*.4,end],[rad*.48,rad*.26,.025],8)
        for q in range(10):
            ang=R.uniform(0,2*pi);pp=end+Vector((cos(ang)*R.uniform(.15,1.05),sin(ang)*R.uniform(.15,1.05),R.uniform(-.35,.8)))
            for l in range(18):
                angle=R.uniform(0,2*pi);axis=(cos(angle),sin(angle),R.uniform(-.55,.55))
                blade(cv,cf,ix,pp+Vector((R.uniform(-.48,.48),R.uniform(-.48,.48),R.uniform(-.25,.25))),axis,R.uniform(.28,.65),R.uniform(.085,.18),R.uniform(.04,.18),R.randrange(4))
    a=mesh('Trunk prototype',v,f,[bark]);b=mesh('Leaf canopy prototype',cv,cf,leaves,ix);ad=a.data;bd=b.data;bpy.data.objects.remove(a,do_unlink=True);bpy.data.objects.remove(b,do_unlink=True);return ad,bd
trees=[tree_mesh(i) for i in range(7)]
for i in range(125):
    y=R.uniform(-8,77);off=R.uniform(-19,-3.4) if i%2 else R.uniform(8,21);z=pathz(y)-.2;scale=R.uniform(.7,1.4);rot=R.random()*6.28
    a,b=R.choice(trees);p=(center(y)+off,y,z)
    inst(a,'Ancient tree trunk',p,(scale,scale,scale),rot);inst(b,'Ancient tree canopy',p,(scale,scale,scale),rot)
# cliffs: interlocked jagged basalt shapes rather than a row of pillars
wy=56;wx=center(wy)+4.4;base=level(wy)
for i in range(92):
    xx=wx+R.uniform(-8,8);yy=wy+R.uniform(.4,4.2);zz=base+R.uniform(.2,7)
    sc=R.uniform(.65,1.65);ob=inst(R.choice(rocks),'Cliff rock',(xx,yy,zz),(sc,sc*.8,sc*R.uniform(1.0,2.5)),R.random()*6.28);ob.rotation_euler.y=R.uniform(-.28,.28)
# water: physically descriptive surface, fine flowing noise translated in world Y.
water=bpy.data.materials['Flowing river'];bs=water.node_tree.nodes.get('Principled BSDF');bs.inputs['Roughness'].default_value=.19;bs.inputs['Metallic'].default_value=.16
ramp=next(n for n in water.node_tree.nodes if n.type=='VALTORGB');ramp.color_ramp.elements[0].color=(.007,.065,.058,1);ramp.color_ramp.elements[1].color=(.035,.25,.22,1)
# cascade surface with fine vertical texture flow
cascade=mat('White-water streams',(.07,.22,.21),(.79,.91,.9),12,.24,.29)
n=cascade.node_tree.nodes;l=cascade.node_tree.links;coord=next(x for x in n if x.type=='TEX_COORD');tex=next(x for x in n if x.type=='TEX_NOISE');mapping=n.new('ShaderNodeMapping');l.new(coord.outputs['Object'],mapping.inputs['Vector']);l.new(mapping.outputs['Vector'],tex.inputs['Vector']);mapping.inputs['Scale'].default_value=(2.7,1.3,.15);mapping.inputs['Location'].driver_add('default_value',2).driver.expression='frame*0.095'
foam=mat('White water froth',(.23,.49,.43),(.86,.95,.9),14,.47,.35)
# vertical falls
v=[];f=[]
for j in range(53):
    t=j/52
    for i in range(39):
        x=wx+(i/38-.5)*3.65
        v.append((x,wy-.65-1.0*t*t+.06*sin(i*1.71+j*.9),base+7.5*(1-t)))
for j in range(52):
    for i in range(38):
        k=j*39+i;f.append((k,k+1,k+40,k+39))
mesh('Main flowing waterfall',v,f,[cascade])
# visible small cascade bands and animated foam flecks
for y in (15,29,42):
    strip('Small cascade '+str(y),2.1,6.65,lambda yy,t,x:level(yy)+.027 if abs(yy-y)<.58 else level(yy)-.08,cascade)
for i in range(110):
    y=R.choice([15,29,42,54.4])+R.uniform(-1.4,-.14);x=center(y)+R.uniform(2.3,6.6);sz=R.uniform(.025,.11)
    ob=inst(R.choice(rocks),'Animated foam',(x,y,level(y)+.035),(sz*1.6,sz*.5,sz*.12),R.random()*6.28)
    ob.data=ob.data.copy();ob.data.materials.clear();ob.data.materials.append(foam)
    ob.keyframe_insert(data_path='location',frame=1);ob.location.y-=.8;ob.keyframe_insert(data_path='location',frame=49)
    for fc in ob.animation_data.action.fcurves:
        fc.extrapolation='LINEAR';fc.modifiers.new('CYCLES')
# a restrained scattering of orchids
for i in range(50):
    y=R.uniform(1,49);off=R.choice([-1,1])*R.uniform(2,2.5);x=center(y)+off;z=pathz(y)+R.uniform(.3,.55)
    v=[];f=[];ix=[]
    for j in range(6):
        a=j*2*pi/6;blade(v,f,ix,(0,0,0),(cos(a),sin(a),.3),.15,.065,.035,0)
    ob=mesh('Orchid flower',v,f,[flower],ix);ob.location=(x,y,z)
# Lighting
s.world.node_tree.nodes.get('Background').inputs['Strength'].default_value=.20
sky=next(n for n in s.world.node_tree.nodes if n.type=='TEX_SKY');sky.sun_elevation=math.radians(26);sky.sun_rotation=math.radians(38)
bpy.ops.object.light_add(type='SUN',location=(0,0,12));sun=bpy.context.object;sun.name='Warm late afternoon sun';sun.rotation_euler=(math.radians(41),math.radians(-38),math.radians(-28));sun.data.energy=2.1;sun.data.angle=math.radians(6);sun.data.color=(1,.86,.65)
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=-.25
s.render.engine='CYCLES';s.cycles.device='GPU';s.cycles.samples=64;s.cycles.use_denoising=True;s.cycles.max_bounces=6;s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=3
s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100;s.render.fps=24;s.frame_start=1;s.frame_end=720;s.render.image_settings.file_format='PNG';s.render.filepath='//render/NOCTERRA_'
s.frame_set(1)
bpy.ops.object.select_all(action='DESELECT');s.camera.select_set(True);bpy.context.view_layer.objects.active=s.camera
for scr in bpy.data.screens:
    for ar in scr.areas:
        if ar.type=='VIEW_3D':ar.spaces.active.region_3d.view_perspective='CAMERA';ar.spaces.active.shading.type='SOLID';ar.spaces.active.shading.color_type='MATERIAL'
d=Path(__file__).resolve().parent
bpy.ops.wm.save_as_mainfile(filepath=str(d/'NOCTERRA_V21_JUNGLE.blend'))
print('SAVED',len(bpy.data.objects),len(bpy.data.meshes),flush=True)
# cloud proof: actual Cycles still, not full animation
s.cycles.device='CPU';s.cycles.use_denoising=False;s.cycles.samples=14;s.render.resolution_percentage=50;s.render.filepath=str(d/'Preview_960x540.png');bpy.ops.render.render(write_still=True)
