import bpy,sys,math,os,glob
from mathutils import Vector,Matrix
# render.py glb out.png az el dist tx ty tz lens samples w h mode(day|night) debug
a=sys.argv[1:]; glb,out=a[:2]; az,el,dist,tx,ty,tz,lens=map(float,a[2:9]); sp,w,h=map(int,a[9:12]); mode=a[12]; dbg=a[13]=='1'
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=glb)
lights=[]
for o in list(bpy.data.objects):
    if 'convcolonly' in o.name: bpy.data.objects.remove(o)
    elif o.name.startswith('light_'): lights.append(o)
for m in bpy.data.materials:
    if not m.node_tree: continue
    N=m.node_tree.nodes;L=m.node_tree.links; b=next((n for n in N if n.type=='BSDF_PRINCIPLED'),None)
    if not b: continue
    if m.name=='turf':
        if not any(n.type in('VERTEX_COLOR','ATTRIBUTE') for n in N):
            s=b.inputs['Base Color'].links[0].from_socket; v=N.new('ShaderNodeVertexColor'); v.layer_name=next(x for x in bpy.data.meshes if x.color_attributes).color_attributes[0].name; x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L.new(s,x.inputs[6]); L.new(v.outputs[0],x.inputs[7]); L.new(x.outputs[2],b.inputs['Base Color'])
    if m.name=='lamp': b.inputs['Emission Strength'].default_value=40 if mode=='night' else .4
    if dbg and m.use_backface_culling:
        o=next(n for n in N if n.type=='OUTPUT_MATERIAL'); g=N.new('ShaderNodeNewGeometry'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,0,1,1); e.inputs[1].default_value=3; x=N.new('ShaderNodeMixShader'); L.new(g.outputs['Backfacing'],x.inputs[0]); L.new(b.outputs[0],x.inputs[1]); L.new(e.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs[0])
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; nt=W.node_tree; bg=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground')
if mode=='day':
    sk=nt.nodes.new('ShaderNodeTexSky'); sk.sky_type='MULTIPLE_SCATTERING'; sk.sun_elevation=math.radians(42); sk.sun_rotation=math.radians(130); sk.sun_disc=False; nt.links.new(sk.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.13
    s=bpy.data.lights.new('sun','SUN'); s.energy=4.2; s.angle=.009; s.color=(1,.93,.83); o=bpy.data.objects.new('sun',s); S.collection.objects.link(o); d=math.radians(az+55); o.rotation_euler=Vector((math.cos(d)*.75,math.sin(d)*.75,.75)).to_track_quat('Z','Y').to_euler()
else:
    bg.inputs[0].default_value=(.03,.045,.09,1); bg.inputs[1].default_value=1.
    for e in lights:
        l=bpy.data.lights.new('s','SPOT'); l.energy=5200; l.spot_size=math.radians(105); l.spot_blend=.8; l.shadow_soft_size=.25; l.color=(1,.96,.9); o=bpy.data.objects.new('s',l); S.collection.objects.link(o); o.matrix_world=e.matrix_world@Matrix.Rotation(math.pi/2,4,'X')
me=bpy.data.meshes.new('gnd'); me.from_pydata([(-900,-900,-.12),(900,-900,-.12),(900,900,-.12),(-900,900,-.12)],[],[(0,1,2,3)]); go=bpy.data.objects.new('gnd',me); S.collection.objects.link(go); gm=bpy.data.materials.new('gnd'); gm.use_nodes=True
P=gm.node_tree.nodes['Principled BSDF']; c={'09':(.42,.35,.24,1),'10':(.07,.10,.035,1)}.get(os.path.basename(glb)[9:11],(.15,.15,.105,1)); P.inputs[0].default_value=c; P.inputs['Roughness'].default_value=1; me.materials.append(gm)
if '_10_' in glb or '10_yayla' in glb: go.location.z=-9.3
C=bpy.data.cameras.new('c'); C.lens=lens; C.clip_end=3000; co=bpy.data.objects.new('c',C); S.collection.objects.link(co); S.camera=co; A,E=math.radians(az),math.radians(el); T=Vector((tx,ty,tz)); co.location=T+Vector((math.cos(A)*math.cos(E),math.sin(A)*math.cos(E),math.sin(E)))*dist; co.rotation_euler=(co.location-T).to_track_quat('Z','Y').to_euler()
S.render.engine='CYCLES'; S.cycles.samples=sp; S.cycles.use_denoising=True; S.cycles.max_bounces=5; S.cycles.transparent_max_bounces=24; S.cycles.use_adaptive_sampling=True; S.render.threads_mode='FIXED'; S.render.threads=int(os.environ.get('TH','4'))
S.render.resolution_x=w; S.render.resolution_y=h; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=0. if mode=='day' else .3
S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=93; S.render.filepath=out; bpy.ops.render.render(write_still=True)
