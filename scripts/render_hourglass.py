"""Renders the hourglass of the focus view.

    pip install bpy pillow
    python render_hourglass.py OUTDIR 160 bf

hb.png is the frame with plinth and brass plate, hf.png the glass alone with
transparency. The sand is drawn live by drawFocusSand() in daily_timer.html,
which uses the same inner radius (rad) and the same camera. Afterwards
pack_renders.py turns the pictures into WebP files.
"""
import math
import sys

import bpy  # first, it brings bmesh and mathutils
import bmesh
from mathutils import Matrix, Vector, noise
from mathutils.bvhtree import BVHTree

D = sys.argv[1].rstrip('/') + '/'

FING=['index','middle','ring','pinky']
def flex(arm,f,a,b,c,spread=0):
    # world frame after root turn: fingers +y, thumb +z, palm -x ; flexing turns y towards -x = +z axis
    for j,d in zip(['proximal','intermediate','distal'],[a,b,c]): rot(arm,f'{f}-finger-phalanx-{j}',(0,0,1),d)
    if spread: rot(arm,f'{f}-finger-phalanx-proximal',(1,0,0),spread)
def build(p):
    arm,me=load(); arm.rotation_mode='XYZ'; 
    arm.matrix_world=Matrix.Rotation(math.radians(90),4,'X')@arm.matrix_world; bpy.context.view_layer.update()
    for f in FING: flex(arm,f,*p[f])
    for n,ax,d in p['thumb']: rot(arm,'thumb-'+n,ax,d)
    R=Matrix.Rotation(math.radians(p.get('pitch',0)),4,'X')@Matrix.Rotation(math.radians(p['roll']),4,'Y')
    arm.matrix_world=R@arm.matrix_world; bpy.context.view_layer.update()
    return arm,me
def pos(arm,n): return arm.matrix_world@arm.pose.bones[n].head
def setup(res=420):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.use_denoising=False; sc.render.resolution_x=res; sc.render.resolution_y=res
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.4,.42,.45,1)
    l=bpy.data.lights.new('l','SUN'); l.energy=3; lo=bpy.data.objects.new('l',l); lo.rotation_euler=(-.5,-.6,0); sc.collection.objects.link(lo)
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); sc.camera=co
    return sc,co
def mat(name,col,rough=.5):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; return m
def look(co,d,at,scale):
    d=Vector(d).normalized(); co.data.ortho_scale=scale; co.location=Vector(at)+d; co.rotation_euler=d.to_track_quat('Z','Y').to_euler()
E=math.radians(9)
RN,RB=.0135,.205
def rad(z):
    t=abs(z-.5)/.30
    return RN+(RB-RN)*(.5-.5*math.cos(math.pi*min(1,t/.6)))**.8 if t<.6 else RB*math.sqrt(1-((t-.6)/.4)**2*.42)
def lathe(name,prof,m,n=128,smooth=True):
    bm=bmesh.new(); rows=[]
    for r,z in prof: rows.append([bm.verts.new((r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z)) for i in range(n)])
    for a,b in zip(rows,rows[1:]):
        for i in range(n): f=bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i])); f.smooth=smooth
    bm.normal_update(); me=bpy.data.meshes.new(name); bm.to_mesh(me); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); me.materials.append(m); return o
def disc(name,r,z0,z1,m,b=.008):
    p=[(0.0001,z0),(r-b,z0)]+[(r-b+b*math.sin(a),z0+b-b*math.cos(a)) for a in [i*math.pi/16 for i in range(1,9)]]+[(r-b+b*math.cos(a),z1-b+b*math.sin(a)) for a in [i*math.pi/16 for i in range(0,9)]]+[(.0001,z1)]
    return lathe(name,p,m)
def wood():
    m=mat('w',(.12,.05,.02),.34); nt=m.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']; b.inputs['Coat Weight'].default_value=.3; b.inputs['Coat Roughness'].default_value=.12
    tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.2,9,16); mp.inputs['Rotation'].default_value=(.12,.05,.03); L.new(tc.outputs['Object'],mp.inputs[0])
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.6; n.inputs['Detail'].default_value=9; n.inputs['Distortion'].default_value=.9; L.new(mp.outputs[0],n.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.33; e[0].color=(.022,.009,.005,1); e[1].position=.68; e[1].color=(.23,.095,.036,1); x=e.new(.5); x.color=(.10,.040,.016,1)
    L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color']); return m
def box(name,w,d,z0,z1,m,bev,y=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,y,(z0+z1)/2)); o=bpy.context.object; o.name=name; o.scale=(w,d,z1-z0); bpy.ops.object.transform_apply(location=False,scale=True); o.data.materials.append(m)
    v=o.modifiers.new('b','BEVEL'); v.width=bev; v.segments=5; 
    for f in o.data.polygons: f.use_smooth=True
    o.modifiers.new('wn','WEIGHTED_NORMAL'); return o
def build2():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc,co=setup()
    for o in list(bpy.data.objects):
        if o.type=='LIGHT': bpy.data.objects.remove(o)
    brass=mat('b',(.80,.56,.24),.2); brass.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1
    plate=mat('p',(.83,.62,.31),.33); plate.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1
    w=wood(); solid=[]
    solid+=[box('foot',.74,.50,-.012,.012,brass,.004),box('plinth',.72,.48,.012,.165,w,.012),box('plate',.50,.012,.042,.136,plate,.004,-.2415)]
    for sx in (-1,1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.0065,location=(sx*.232,-.247,.089)); o=bpy.context.object; o.scale=(1,.5,1); o.data.materials.append(brass); solid.append(o)
        for f in o.data.polygons: f.use_smooth=True
    solid+=[disc('d1',.272,.165,.196,brass),disc('d2',.272,.804,.832,brass),disc('cap',.235,.832,.866,w,.014)]
    # turned columns: left, right and one behind the glass
    for a in (0,180,90):
        pr=[(.0001,.19)]
        for i in range(121):
            t=i/120; z=.192+.616*t; r=.0088+.0022*math.cos((t-.5)*math.pi)
            for c0,rr,h in ((.03,.0175,.02),(.075,.0135,.012),(.5,.0165,.022),(.465,.0125,.01),(.535,.0125,.01),(.925,.0135,.012),(.97,.0175,.02)): r=max(r,rr*math.sqrt(max(0,1-((t-c0)/h)**2)))
            pr.append((r,z))
        o=lathe('col',pr,brass,40); o.location=(.247*math.cos(math.radians(a)),.247*math.sin(math.radians(a)),0); solid.append(o)
    g=mat('g',(1,1,1),0); b=g.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value=1; b.inputs['IOR'].default_value=1.45
    zs=[.2+.6*i/240 for i in range(241)]; th=.0065
    glass=lathe('glass',[(rad(z)+th,z) for z in zs]+[(rad(z),z) for z in reversed(zs)]+[(rad(zs[0])+th,zs[0])],g,192)
    rings=[lathe('ring',[(rad(z)+.004+.010*math.sin(math.pi*k/12),z-.009+.018*k/12) for k in range(13)],brass) for z in (.205,.797)]
    solid+=rings
    def soft(loc,at,sx,sy,e,col=(1,1,1)):
        l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=e; l.color=col; q=bpy.data.objects.new('a',l); q.location=loc; q.rotation_euler=(Vector(loc)-Vector(at)).to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(q)
    # a tall window on the left (two panes), a strip on the right, a rim light from behind
    c=(0,0,.5)
    soft((-1.9,-1.35,1.25),c,.62,1.15,62,(1,.98,.94)); soft((-1.35,-1.95,1.25),c,.48,1.15,40,(1,.98,.94))
    soft((2.1,-.5,.7),c,.22,1.7,22,(.86,.92,1)); soft((.6,2.2,1.5),c,1.2,.5,11); soft((0,-2.4,.1),(0,0,.09),1.8,.35,9,(1,.95,.88))
    sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.06,.075,.10,1); sc.world.node_tree.nodes['Background'].inputs[1].default_value=.8
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.render.film_transparent=True; sc.cycles.film_transparent_glass=True; sc.cycles.film_transparent_roughness=.1; sc.render.image_settings.color_mode='RGBA'
    sc.cycles.use_denoising=True; sc.cycles.max_bounces=16; sc.cycles.transmission_bounces=12
    W,H=.80,1.06; PX=760; sc.render.resolution_x=PX; sc.render.resolution_y=round(PX*H/W)
    co.data.ortho_scale=H; co.rotation_euler=(math.pi/2-E,0,0); d=Vector((0,-math.cos(E),math.sin(E))); up=Vector((0,math.sin(E),math.cos(E)))
    # picture: z*cos(E)+y*sin(E); centre it on v0
    co.location=d*4+up*V0; return sc,solid,glass
V0=.415
if __name__=='__main__':
    spp=int(sys.argv[2]); sc,solid,glass=build2(); sc.cycles.samples=spp
    if 'b' in sys.argv[3]:
        glass.hide_render=True; sc.render.filepath=D+'hb.png'; bpy.ops.render.render(write_still=True); glass.hide_render=False
    if 'f' in sys.argv[3]:
        # glass alone: the metalwork still shows up in its reflections, but not itself
        for o in solid:
            if o.name.split('.')[0] in ('d2','cap','ring'): o.is_holdout=True
            else: o.visible_camera=False; o.visible_transmission=False
        for l in bpy.data.lights: l.energy*=3.2
        sc.render.filepath=D+'hf.png'; bpy.ops.render.render(write_still=True)
