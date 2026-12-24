"""render.py prep.blend texdir Prefix out.png [res] [spp] [view...]  view = az,el,dist[,tx,ty,tz[,lens]]"""
import bpy,sys,math,os
from mathutils import Vector
bl,td,pre,out=sys.argv[1:5]; W=int(sys.argv[5]); KEY=float(os.environ.get('KEY','1')); spp=int(sys.argv[6]); views=sys.argv[7:]; clay=os.environ.get('CLAY')
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(bl)); sc=bpy.context.scene
lo=Vector((1e9,)*3);hi=-lo
for o in [o for o in sc.objects if o.type=='MESH']:
    for c in o.bound_box: lo=Vector(map(min,lo,c)); hi=Vector(map(max,hi,c))
    m=o.data.materials[0]; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new; b=N('ShaderNodeBsdfPrincipled'); u=N('ShaderNodeOutputMaterial'); L(b.outputs[0],u.inputs[0])
    def T(k,nc=True):
        p=f'{td}/T_{pre}_{o.name.capitalize()}_{k}.png'
        if not os.path.exists(p): return None
        i=N('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.abspath(p)); i.image.colorspace_settings.name='Non-Color' if nc else 'sRGB'; return i
    nm=N('ShaderNodeNormalMap'); L(T('Normal').outputs[0],nm.inputs['Color']); L(nm.outputs[0],b.inputs['Normal'])
    if clay: b.inputs['Base Color'].default_value=(.42,.42,.42,1); b.inputs['Roughness'].default_value=.5; continue
    L(T('BaseColor',False).outputs[0],b.inputs['Base Color']); s=N('ShaderNodeSeparateColor'); L(T('ORM').outputs[0],s.inputs[0]); L(s.outputs[1],b.inputs['Roughness']); L(s.outputs[2],b.inputs['Metallic'])
    e=T('Emissive',False)
    if e: L(e.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=2.5
    q=T('Opacity')
    if q and T('Emissive',False): L(q.outputs[0],b.inputs['Alpha']); b.inputs['Specular IOR Level'].default_value=0      # hologram or light beam: no surface to reflect
    elif q:                                  # alpha glass: keep reflections on the clear areas
        tr=N('ShaderNodeBsdfTransparent'); mx=N('ShaderNodeMixShader'); fr=N('ShaderNodeFresnel'); fr.inputs[0].default_value=1.45; ge=N('ShaderNodeNewGeometry'); fo=N('ShaderNodeMath'); fo.operation='SUBTRACT'; fo.inputs[0].default_value=1; L(ge.outputs['Backfacing'],fo.inputs[1]); ff=N('ShaderNodeMath'); ff.operation='MULTIPLY'; L(fr.outputs[0],ff.inputs[0]); L(fo.outputs[0],ff.inputs[1])      # no fresnel from inside: total reflection there turns thick panes black
        ma=N('ShaderNodeMath'); ma.operation='MAXIMUM'
        L(q.outputs[0],ma.inputs[0]); L(ff.outputs[0],ma.inputs[1]); L(ma.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(b.outputs[0],mx.inputs[2]); L(mx.outputs[0],u.inputs[0])
c=(lo+hi)/2; R=(hi-lo).length/2
bpy.ops.mesh.primitive_plane_add(size=R*60,location=(c.x,c.y,lo.z)); g=bpy.context.object; gm=bpy.data.materials.new('g'); gm.use_nodes=True; g.data.materials.append(gm); p=gm.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(.16,.165,.175,1); p.inputs['Roughness'].default_value=.55
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; ev=nt.nodes.new('ShaderNodeTexEnvironment'); ev.image=bpy.data.images.load(os.path.expanduser('~/lib/hdri/studio_small_09.hdr')); mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],ev.inputs[0]); nt.links.new(ev.outputs[0],nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value=float(os.environ.get('ENV','.55'))
key=bpy.data.objects.new('k',bpy.data.lights.new('k','AREA')); sc.collection.objects.link(key); rim=bpy.data.objects.new('r',bpy.data.lights.new('r','AREA')); sc.collection.objects.link(rim)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam
sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.cycles.max_bounces=5; sc.cycles.transparent_max_bounces=8; sc.cycles.adaptive_threshold=.03; sc.render.use_persistent_data=True
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35
sc.render.resolution_x=W; sc.render.resolution_y=int(W*float(os.environ.get('ASP','.75')))
aim=lambda o,t:setattr(o,'rotation_euler',(t-o.location).to_track_quat('-Z','Y').to_euler())
for i,v in enumerate(views or ['-35,20,4.2']):
    q=[float(x) for x in v.split(',')]; az,el=map(math.radians,q[:2]); t=Vector(q[3:6]) if len(q)>=6 else c; cam.data.lens=q[6] if len(q)>6 else 75
    d=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))); cam.location=t+d*R*q[2]; aim(cam,t)
    s=Vector((math.cos(az),math.sin(az),0)); key.location=c-s*R*3+d*R*2+Vector((0,0,R*4)); aim(key,c); key.data.size=R*2.2; key.data.energy=KEY*95*(R/.5)**2; rim.location=c+s*R*3-d*R*3+Vector((0,0,R*2.5)); aim(rim,c); rim.data.size=R*1.5; rim.data.energy=KEY*110*(R/.5)**2; rim.data.color=(.8,.9,1)
    sc.render.filepath=os.path.abspath(out if len(views)<2 else out.replace('.png',f'_{i}.png')); bpy.ops.render.render(write_still=True)
