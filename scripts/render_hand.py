"""Renders the hand that lays down the cards (colour picture and thumb mask).

    pip install bpy pillow
    python render_hand.py right.glb OUTDIR 72 0 1 2 3

right.glb is the generic hand of the WebXR Input Profiles, npm package
@webxr-input-profiles/assets 1.0.20, dist/profiles/generic-hand/right.glb,
(c) 2019 Amazon, MIT licence (see README). Phases 0-3 run from the grip to the
open hand; g<k>.png is the picture, m<k>.png the mask of the thumb. Afterwards
pack_renders.py turns the pictures into the WebP files for daily_timer.html.
"""
import math
import sys

import bpy  # first, it brings bmesh and mathutils
import bmesh
from mathutils import Matrix, Vector, noise
from mathutils.bvhtree import BVHTree

GLB = sys.argv[1]
D = sys.argv[2].rstrip('/') + '/'

def load():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=GLB)
    o=bpy.data.objects.get('Icosphere'); 
    if o: bpy.data.objects.remove(o)
    return bpy.data.objects['Armature'],bpy.data.objects['r_handMeshNode']
PH=['metacarpal','phalanx-proximal','phalanx-intermediate','phalanx-distal','tip']
def rot(arm,name,axis,deg):
    for pre in ['thumb','index-finger','middle-finger','ring-finger','pinky-finger']:
        if name.startswith(pre): part=name[len(pre)+1:]; break
    chain=[f'{pre}-{p}' for p in PH[PH.index(part):] if f'{pre}-{p}' in arm.pose.bones]
    M=arm.matrix_world; ms={n:M@arm.pose.bones[n].matrix for n in chain}; h=ms[name].translation.copy()
    R=Matrix.Translation(h)@Matrix.Rotation(math.radians(deg),4,Vector(axis).normalized())@Matrix.Translation(-h)
    for n in chain: arm.pose.bones[n].matrix=M.inverted()@R@ms[n]
    bpy.context.view_layer.update()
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
CARD=-1.0; GX=.046; GY=.050 # card turn against the hand; thumb tip inside the picture
B=dict(index=(38,42,18),middle=(44,46,20),ring=(50,60,30),pinky=(55,62,30),roll=-18)
def pose(o): # o: 0 grip .. 1 open
    return dict(B,index=(38-10*o,42-14*o,18-6*o),middle=(44-8*o,46-12*o,20-5*o),thumb=[('metacarpal',(0,1,0),-34+16*o),('metacarpal',(0,0,1),-18+20*o),('phalanx-proximal',(0,1,0),-14+8*o),('phalanx-proximal',(0,0,1),-10+10*o)])
def skin():
    m=mat('skin',(.62,.34,.235),.46); nt=m.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']
    b.inputs['Subsurface Weight'].default_value=.55; b.inputs['Subsurface Radius'].default_value=(1,.32,.16); b.inputs['Subsurface Scale'].default_value=.0045
    b.inputs['Specular IOR Level'].default_value=.42
    tc=N.new('ShaderNodeTexCoord'); at=N.new('ShaderNodeAttribute'); at.attribute_name='red'
    n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=55; n1.inputs['Detail'].default_value=5
    L.new(tc.outputs['Object'],n1.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[0].color=(.585,.30,.20,1); r.color_ramp.elements[1].position=.7; r.color_ramp.elements[1].color=(.665,.375,.262,1)
    L.new(n1.outputs[0],r.inputs[0])
    mx=N.new('ShaderNodeMixRGB'); mx.inputs[2].default_value=(.66,.21,.155,1); L.new(at.outputs['Fac'],mx.inputs[0]); L.new(r.outputs[0],mx.inputs[1]); L.new(mx.outputs[0],b.inputs['Base Color'])
    v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=1100; v.feature='DISTANCE_TO_EDGE'; L.new(tc.outputs['Object'],v.inputs['Vector'])
    n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=240; n2.inputs['Detail'].default_value=8; L.new(tc.outputs['Object'],n2.inputs['Vector'])
    b1=N.new('ShaderNodeBump'); b1.inputs['Strength'].default_value=.22; b1.inputs['Distance'].default_value=.0004; L.new(v.outputs[0],b1.inputs['Height'])
    b2=N.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=.35; b2.inputs['Distance'].default_value=.0007; L.new(n2.outputs[0],b2.inputs['Height']); L.new(b1.outputs[0],b2.inputs['Normal']); L.new(b2.outputs[0],b.inputs['Normal'])
    return m
def cloth(name,col,scale,strength):
    m=mat(name,col,.85); nt=m.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']; b.inputs['Sheen Weight'].default_value=.06
    uv=N.new('ShaderNodeUVMap'); w1=N.new('ShaderNodeTexWave'); w1.inputs['Scale'].default_value=scale; w2=N.new('ShaderNodeTexWave'); w2.inputs['Scale'].default_value=scale; w2.bands_direction='DIAGONAL'
    L.new(uv.outputs[0],w1.inputs['Vector']); L.new(uv.outputs[0],w2.inputs['Vector']); a=N.new('ShaderNodeMath'); a.operation='ADD'; L.new(w1.outputs[1],a.inputs[0]); L.new(w2.outputs[1],a.inputs[1])
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=strength; bp.inputs['Distance'].default_value=.0004; L.new(a.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
    return m
def tube(name,c,y0,y1,rx,rz,flare,wr,seed,m,th=.0016,shear=(0,0)):
    bm=bmesh.new(); uvl=bm.loops.layers.uv.new('UVMap'); nu,nv=96,90; g=[]
    for j in range(nv+1):
        t=j/nv; y=y0+(y1-y0)*t; row=[]
        for i in range(nu):
            a=2*math.pi*i/nu; k=1+flare*t
            p=Vector((math.cos(a)*1.4,math.sin(a)*1.4,y*26+seed)); w=wr*(noise.noise(p)+.5*noise.noise(p*2.3+Vector((3,1,7))))*min(1,t*3+.12)
            # sleeve folds: rings that lean
            w+=wr*.8*math.sin(y*210+2.2*math.sin(a+seed)+1.3*noise.noise(p))*min(1,t*2)*max(0,.5+.5*math.cos(a-1.9))
            row.append(bm.verts.new((c.x+shear[0]*(y-y0)+math.cos(a)*(rx*k+w),y,c.z+shear[1]*(y-y0)+math.sin(a)*(rz*k+w))))
        g.append(row)
    for j in range(nv):
        for i in range(nu):
            f=bm.faces.new((g[j][i],g[j][(i+1)%nu],g[j+1][(i+1)%nu],g[j+1][i])); f.smooth=True
            for l,(u,v) in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))): l[uvl].uv=(u/nu*6,v/nv*(abs(y1-y0)/.035))
    me=bpy.data.meshes.new(name); bm.to_mesh(me); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); me.materials.append(m)
    s=o.modifiers.new('s','SOLIDIFY'); s.thickness=th; s.offset=1; bv=o.modifiers.new('b','BEVEL'); bv.width=.0006; bv.segments=3; bv.limit_method='ANGLE'
    return o
def nail(arm,me,pre,up,w,l,m):
    dg=bpy.context.evaluated_depsgraph_get(); bvh=BVHTree.FromObject(me,dg); 
    ev=me.evaluated_get(dg); M=me.matrix_world
    a=pos(arm,pre+'-phalanx-distal'); t=pos(arm,pre+'-tip'); d=(t-a).normalized(); n=(up-up.dot(d)*d).normalized(); s=d.cross(n)
    c=t+d*(-.0005); bm=bmesh.new(); g=[]; K=22
    inv=M.inverted()
    for j in range(K+1):
        row=[]
        for i in range(K+1):
            u=(i/K*2-1); v=(j/K*2-1); 
            # squircle outline
            x=u*math.sqrt(1-v*v*.36); yv=v*math.sqrt(1-u*u*.30)
            p=c+s*x*w/2+d*yv*l/2; o=p+n*.03
            h=bvh.ray_cast(inv@o,(inv.to_3x3()@(-n)).normalized())
            q=M@h[0] if h[0] else None
            if q is None or (q-p).length>.0075: q=p-n*.004
            e=max(abs(u),abs(v)); lift=.00045*(1-e**6)-.0003*e**10
            row.append(bm.verts.new(q+n*lift))
        g.append(row)
    for j in range(K):
        for i in range(K): f=bm.faces.new((g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i])); f.smooth=True
    mm=bpy.data.meshes.new('n'); bm.to_mesh(mm); ob=bpy.data.objects.new('nail',mm); bpy.context.scene.collection.objects.link(ob); mm.materials.append(m); 
    sm=ob.modifiers.new('s','SMOOTH'); sm.iterations=6; return ob
def scene(o,W=.230,H=.180,px=3.3,spp=64):
    arm,me=build(pose(o)); sc,co=setup()
    # redness: finger ends and knuckles
    at=me.data.attributes.new('red','FLOAT','POINT'); vg={g.index:g.name for g in me.vertex_groups}
    for v in me.data.vertices:
        r=0
        for g in v.groups:
            n=vg[g.group]
            r+=g.weight*(.55 if n.endswith('tip') else .34 if n.endswith('distal') else .22 if n.endswith('intermediate') else .06)
        at.data[v.index].value=r
    ta=me.data.attributes.new('thumb','FLOAT','POINT')
    for v in me.data.vertices: ta.data[v.index].value=sum(g.weight for g in v.groups if vg[g.group].startswith('thumb'))
    s=me.modifiers.new('s','SUBSURF'); s.render_levels=3; s.levels=3
    me.data.materials.clear(); me.data.materials.append(skin())
    bpy.context.view_layer.update()
    nm=mat('nail',(.74,.40,.32),.22); nb=nm.node_tree.nodes['Principled BSDF']; nb.inputs['Subsurface Weight'].default_value=.4; nb.inputs['Subsurface Scale'].default_value=.002; nb.inputs['Coat Weight'].default_value=.35; nb.inputs['Coat Roughness'].default_value=.15
    pad=(pos(arm,'index-finger-tip')-pos(arm,'thumb-tip')).normalized()
    nails=[nail(arm,me,'thumb',Vector((-.25,-.1,1)),.0142,.0155,nm)]
    for f in ['index']:
        p=pos(arm,f+'-finger-phalanx-distal'); q=pos(arm,f+'-finger-phalanx-intermediate'); t=pos(arm,f+'-finger-tip')
        ax=(p-q).cross(t-p).normalized(); dd=(t-p).normalized(); nails.append(nail(arm,me,f+'-finger',dd.cross(ax)*1.0,.0115,.0125,nm))
    w=pos(arm,'wrist'); print('wrist',w,'thumb',pos(arm,'thumb-tip'))
    # centre of the cut at the wrist
    dg=bpy.context.evaluated_depsgraph_get(); vs=[me.matrix_world@v.co for v in me.evaluated_get(dg).data.vertices]; ymin=min(v.y for v in vs); cut=[v for v in vs if v.y<ymin+.012]
    c=Vector(((min(v.x for v in cut)+max(v.x for v in cut))/2,0,(min(v.z for v in cut)+max(v.z for v in cut))/2)); rx=(max(v.x for v in cut)-min(v.x for v in cut))/2; rz=(max(v.z for v in cut)-min(v.z for v in cut))/2
    print('cut',c,rx,rz,ymin)
    sh=(-.12,0)
    tube('cuff',c,ymin+.020,ymin-.05,rx+.0045,rz+.0045,.03,.0006,1.5,cloth('shirt',(.86,.88,.92),16,.10),.0020,sh)
    c2=Vector((c.x-sh[0]*.0,c.y,c.z)); tube('sleeve',Vector((c.x+sh[0]*(-.016),0,c.z)),ymin+.004,ymin-.26,rx+.0095,rz+.0095,.22,.0019,4.2,cloth('jacket',(.022,.034,.075),22,.22),.003,sh)
    # light: big soft window upper left, weak warm bounce from the table
    for ob in list(bpy.data.objects):
        if ob.type=='LIGHT': bpy.data.objects.remove(ob)
    def area(loc,size,e,col):
        l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=e; l.color=col; q=bpy.data.objects.new('a',l); q.location=loc; q.rotation_euler=(Vector(loc)-Vector((0,0,0))).to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(q)
    T=Matrix.Rotation(CARD,4,'Z'); area(T@Vector((-.42,.40,.55)),.32,6.2,(1,.96,.90)); area(T@Vector((.6,-.2,.5)),.5,1.1,(.80,.88,1))
    sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.30,.33,.38,1); sc.world.node_tree.nodes['Background'].inputs[1].default_value=.75
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35
    sc.render.film_transparent=True; sc.render.image_settings.color_mode='RGBA'
    sc.render.resolution_x=round(W*1000*px); sc.render.resolution_y=round(H*1000*px); sc.cycles.samples=spp; sc.cycles.use_denoising=True
    g=pos(arm,'thumb-tip') if o==0 else Vector((-.0209,.0528,.0336))
    co.data.ortho_scale=max(W,H); co.rotation_euler=(0,0,CARD); 
    off=Matrix.Rotation(CARD,4,'Z')@Vector((W/2-GX,-(H/2-GY),0)); co.location=(g.x+off.x,g.y+off.y,1)
    return sc,co,arm,me
def shot(sc,f): sc.render.filepath=D+f; bpy.ops.render.render(write_still=True)
def mask(sc):
    sc.cycles.samples=8; sc.cycles.use_denoising=False; sc.view_settings.view_transform='Raw'; sc.view_settings.look='None'; sc.view_settings.exposure=0
    for ob in bpy.data.objects:
        if ob.type!='MESH': continue
        m=bpy.data.materials.new('k'); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); e=N.new('ShaderNodeEmission'); out=N.new('ShaderNodeOutputMaterial'); m.node_tree.links.new(e.outputs[0],out.inputs[0])
        e.inputs[0].default_value=(0,0,0,1)
        if ob.name=='nail': e.inputs[0].default_value=(1,1,1,1)
        if ob.name.startswith('r_hand'):
            a=N.new('ShaderNodeAttribute'); a.attribute_name='thumb'; g=N.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.5; m.node_tree.links.new(a.outputs['Fac'],g.inputs[0]); m.node_tree.links.new(g.outputs[0],e.inputs[0])
        ob.data.materials.clear(); ob.data.materials.append(m)
if __name__=='__main__':
    spp=int(sys.argv[3])
    for k in sys.argv[4:]:
        sc,co,arm,me=scene([0,.4,.75,1][int(k)],spp=spp); shot(sc,f'g{k}.png'); mask(sc); shot(sc,f'm{k}.png')
