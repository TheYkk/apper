"""python render.py out.png W H samples az el file.glb  | batch: jobs json"""
import bpy,sys,json,math,mathutils,os
jobs=json.load(open(sys.argv[1]))
import numpy as np
for j in jobs:
    if not os.path.exists(j['glb']): print('missing',j['glb']); continue
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
    bpy.ops.import_scene.gltf(filepath=j['glb'])
    obs=[o for o in S.objects if o.type=='MESH']
    P=np.concatenate([np.array([o.matrix_world@mathutils.Vector(c) for c in o.bound_box]) for o in obs]); lo,hi=P.min(0),P.max(0)
    if j.get('box'): lo,hi=map(np.array,j['box'])
    lo[2]=max(lo[2],0)
    c=(lo+hi)/2; 
    S.render.engine='CYCLES'; S.cycles.samples=j.get('spp',24); S.cycles.use_denoising=True; S.cycles.device='CPU'; S.cycles.max_bounces=4
    S.render.resolution_x,S.render.resolution_y=j.get('res',(800,600)); S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(.45,.6,.85,1); bg.inputs[1].default_value=.75
    if not nt.nodes.get('World Output'):
        o=nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],o.inputs[0])
    sun=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); sun.data.energy=4; sun.data.angle=.01; sun.data.color=(1,.93,.82); S.collection.objects.link(sun)
    az,el=math.radians(j.get('az',-30)),math.radians(j.get('el',18))
    sun.rotation_euler=(math.radians(50),0,az-math.radians(48))
    me=bpy.data.meshes.new('g'); G=max(hi-lo)*40; me.from_pydata([(-G,-G,-.05),(G,-G,-.05),(G,G,-.05),(-G,G,-.05)],[],[(0,1,2,3)]); go=bpy.data.objects.new('g',me); S.collection.objects.link(go)
    gm=bpy.data.materials.new('g'); gm.use_nodes=True; gm.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.16,.17,.12,1); me.materials.append(gm)
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera=cam; cam.data.lens=j.get('lens',50); cam.data.clip_end=1e5
    d=mathutils.Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))
    cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); bpy.context.view_layer.update()
    R=cam.rotation_euler.to_matrix(); asp=S.render.resolution_x/S.render.resolution_y; tx=18/cam.data.lens; ty=tx/asp
    if asp<1: ty=18/cam.data.lens; tx=ty*asp
    corners=[mathutils.Vector((x,y,z)) for x in(lo[0],hi[0]) for y in(lo[1],hi[1]) for z in(lo[2],hi[2])]; C=mathutils.Vector(c); D=0
    for k in corners:
        v=R.transposed()@(k-C); D=max(D,abs(v.x)/tx+v.z,abs(v.y)/ty+v.z)
    cam.location=C+d*D*1.04*j.get('zoom',1)
    S.render.filepath=j['out']; S.render.image_settings.file_format='PNG' if j['out'].endswith('png') else 'JPEG'; bpy.ops.render.render(write_still=True)
    print('done',j['out'],flush=True)
