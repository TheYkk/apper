"""cl.py <asset> size "az,el,dist,x,y,z" ... : clay close-ups of base.glb (dist in metres) joined into ~/out/<asset>/cl.png"""
import bpy,sys,math,os,hashlib,colorsys
from mathutils import Vector
a=sys.argv[1]; S=int(sys.argv[2]); O=os.path.expanduser(f'~/out/{a}'); bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=O+'/base.glb'); sc=bpy.context.scene
for m in bpy.data.materials:
    b=m.node_tree.nodes.get('Principled BSDF'); h=int(hashlib.md5(m.name.encode()).hexdigest()[:6],16)
    b.inputs['Base Color'].default_value=(*colorsys.hsv_to_rgb((h%360)/360,.45,.6),1); b.inputs['Metallic'].default_value=0; b.inputs['Roughness'].default_value=.5
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=.7; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1)
l=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); l.data.energy=2.5; l.rotation_euler=(.7,.3,-.5); sc.collection.objects.link(l); cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); cam.data.lens=50; cam.data.clip_start=.01; sc.collection.objects.link(cam); sc.camera=cam
sc.render.engine='CYCLES'; sc.cycles.samples=10; sc.cycles.use_denoising=True; sc.cycles.max_bounces=2; sc.render.resolution_x=sc.render.resolution_y=S; sc.view_settings.view_transform='Standard'; sc.render.use_persistent_data=True; fs=[]
for i,v in enumerate(sys.argv[3:]):
    q=[float(x) for x in v.split(',')]; az,el=map(math.radians,q[:2]); t=Vector(q[3:6]); d=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))); cam.location=t+d*q[2]; cam.rotation_euler=(t-cam.location).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f'{O}/cl_{i}.png'; fs.append(sc.render.filepath); bpy.ops.render.render(write_still=True)
from PIL import Image
I=[Image.open(f).convert('RGB') for f in fs]; s=Image.new('RGB',(S*len(I),S)); [s.paste(x,(i*S,0)) for i,x in enumerate(I)]; s.save(O+'/cl.png')
