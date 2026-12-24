"""close clay views: closeup.py base.glb out.png az,el,dist_m,tx,ty,tz ..."""
import os,bpy,sys,math,hashlib,colorsys
from mathutils import Vector
from PIL import Image
src,out=sys.argv[1:3]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src); sc=bpy.context.scene
for m in bpy.data.materials:
    h=int(hashlib.md5(m.name.encode()).hexdigest()[:6],16); b=m.node_tree.nodes.get('Principled BSDF')
    if b: b.inputs['Base Color'].default_value=(*colorsys.hsv_to_rgb((h%360)/360,.45,.6),1); b.inputs['Metallic'].default_value=0; b.inputs['Emission Strength'].default_value=0
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.6
l=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); l.data.energy=2.5; sc.collection.objects.link(l)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); cam.data.lens=70; cam.data.clip_start=.001; sc.collection.objects.link(cam); sc.camera=cam
sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.use_denoising=True; sc.cycles.max_bounces=2; sc.render.resolution_x=900; sc.render.resolution_y=750; sc.view_settings.view_transform='Standard'
ims=[]
for i,v in enumerate(sys.argv[3:]):
    q=[float(x) for x in v.split(',')]; a,e=map(math.radians,q[:2]); d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))); t=Vector(q[3:6]); cam.location=t+d*q[2]; cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); l.rotation_euler=(math.radians(50),math.radians(20),a-.6)
    sc.render.filepath=f'/tmp/cu_{os.getpid()}_{i}.png'; bpy.ops.render.render(write_still=True); ims.append(Image.open(sc.render.filepath).convert('RGB'))
s=Image.new('RGB',(1800,750*((len(ims)+1)//2)))
for i,im in enumerate(ims): s.paste(im,((i%2)*900,i//2*750))
s.save(out)
