"""wrender.py prep.blend texdir Prefix out.png W spp view... : weapon laid on a dark slate table, seen from above (view az,el around -Y). view = az,el,dist[,tx,ty,tz[,lens]] ; STAND=1 keeps the floor below"""
import bpy,sys,math,os
from mathutils import Vector
bl,td,pre,out=sys.argv[1:5]; W=int(sys.argv[5]); spp=int(sys.argv[6]); views=sys.argv[7:]; stand=os.environ.get('STAND'); back=os.environ.get('BACK'); asp=float(os.environ.get('ASP','.75'))
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(bl)); sc=bpy.context.scene; lo=Vector((1e9,)*3);hi=-lo
for o in [o for o in sc.objects if o.type=='MESH']:
    for c in o.bound_box: lo=Vector(map(min,lo,c)); hi=Vector(map(max,hi,c))
    m=o.data.materials[0]; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new; b=N('ShaderNodeBsdfPrincipled'); u=N('ShaderNodeOutputMaterial'); L(b.outputs[0],u.inputs[0])
    def T(k,nc=True):
        p=f'{td}/T_{pre}_{o.name.capitalize()}_{k}.png'
        if not os.path.exists(p): return None
        i=N('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.abspath(p)); i.image.colorspace_settings.name='Non-Color' if nc else 'sRGB'; return i
    nm=N('ShaderNodeNormalMap'); L(T('Normal').outputs[0],nm.inputs['Color']); L(nm.outputs[0],b.inputs['Normal']); L(T('BaseColor',False).outputs[0],b.inputs['Base Color']); s=N('ShaderNodeSeparateColor'); L(T('ORM').outputs[0],s.inputs[0]); L(s.outputs[1],b.inputs['Roughness']); L(s.outputs[2],b.inputs['Metallic'])
    e=T('Emissive',False)
    if e: L(e.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=2.5
c=(lo+hi)/2; R=(hi-lo).length/2; sg=-1 if back else 1
bpy.ops.mesh.primitive_plane_add(size=R*60,location=(c.x,c.y,lo.z) if stand else (c.x,hi.y if not back else lo.y,c.z),rotation=(0,0,0) if stand else (math.pi/2*sg,0,0)); g=bpy.context.object; gm=bpy.data.materials.new('g'); gm.use_nodes=True; g.data.materials.append(gm); nt=gm.node_tree; p=nt.nodes['Principled BSDF']; p.inputs['Roughness'].default_value=.62
tc=nt.nodes.new('ShaderNodeTexCoord'); no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=22/R; no.inputs['Detail'].default_value=9; cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(.046,.049,.054,1); cr.color_ramp.elements[1].color=(.056,.059,.065,1); cr.color_ramp.elements[0].position=.3; cr.color_ramp.elements[1].position=.75
nt.links.new(tc.outputs['Object'],no.inputs['Vector']); nt.links.new(no.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],p.inputs['Base Color']); bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Distance'].default_value=R*.006; bu.inputs['Strength'].default_value=.5; nt.links.new(no.outputs[0],bu.inputs['Height']); nt.links.new(bu.outputs[0],p.inputs['Normal'])
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; ev=nt.nodes.new('ShaderNodeTexEnvironment'); ev.image=bpy.data.images.load(os.path.expanduser('~/lib/hdri/studio_small_09.hdr')); mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],ev.inputs[0]); nt.links.new(ev.outputs[0],nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value=.7
if not stand: mp.inputs['Rotation'].default_value=(-math.pi/2*sg,0,0)
S=sc.collection.objects.link; key=bpy.data.objects.new('k',bpy.data.lights.new('k','AREA')); rim=bpy.data.objects.new('r',bpy.data.lights.new('r','AREA')); cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S(key);S(rim);S(cam); sc.camera=cam; cam.data.clip_start=.001
sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.cycles.max_bounces=5; sc.cycles.adaptive_threshold=.03; sc.render.use_persistent_data=True
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.45; sc.render.resolution_x=W; sc.render.resolution_y=int(W*asp)
aim=lambda o,t:setattr(o,'rotation_euler',(t-o.location).to_track_quat('-Z','Y').to_euler())
for i,v in enumerate(views):
    q=[float(x) for x in v.split(',')]; az,el=map(math.radians,q[:2]); t=Vector(q[3:6]) if len(q)>=6 else c; cam.data.lens=q[6] if len(q)>6 else 75
    d=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))); cam.location=t+d*R*q[2]; aim(cam,t)
    s=Vector((math.cos(az),math.sin(az),0)); key.location=c-s*R*2.6+d*R*2.4+Vector((0,0,R*3.4)); aim(key,c); key.data.size=R*1.6; key.data.energy=120*(R/.5)**2; rim.location=c+s*R*3.2+d*R*1.0+Vector((0,0,-R*1.6)) if not stand else c+s*R*3-d*R*3+Vector((0,0,R*2.5)); aim(rim,c); rim.data.size=R*1.1; rim.data.energy=60*(R/.5)**2; rim.data.color=(.8,.9,1)
    sc.render.filepath=os.path.abspath(out.replace('.png',f'_{i}.png')); bpy.ops.render.render(write_still=True)
