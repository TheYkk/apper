"""preview.py in.glb out.png [size] : quick Cycles clay/material-id sheet, 4 views"""
import bpy,sys,math,colorsys,hashlib
from mathutils import Vector
src,out=sys.argv[1:3]; S=int(sys.argv[3]) if len(sys.argv)>3 else 900
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
sc=bpy.context.scene
ms=[o for o in sc.objects if o.type=='MESH']; tris=0
dg=bpy.context.evaluated_depsgraph_get()
lo=Vector((1e9,)*3);hi=-lo
for o in ms:
    o.data.calc_loop_triangles(); tris+=len(o.data.loop_triangles)
    for c in o.bound_box:
        w=o.matrix_world@Vector(c); lo=Vector(map(min,lo,w)); hi=Vector(map(max,hi,w))
print("objects",len(ms),"tris",tris,"bounds",lo,hi, "mats",sorted({m.name for o in ms for m in o.data.materials if m}))
c=(lo+hi)/2; R=(hi-lo).length/2
for m in bpy.data.materials:
    h=int(hashlib.md5(m.name.encode()).hexdigest()[:6],16)
    b=m.node_tree.nodes.get('Principled BSDF')
    if b:
        b.inputs['Base Color'].default_value=(*colorsys.hsv_to_rgb((h%360)/360,.45,.6),1); b.inputs['Metallic'].default_value=0; b.inputs['Roughness'].default_value=.5
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.7
l=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); l.data.energy=2.5; l.rotation_euler=(.7,.3,-.5); sc.collection.objects.link(l)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); cam.data.lens=70; sc.collection.objects.link(cam); sc.camera=cam
sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.use_denoising=True; sc.cycles.max_bounces=2
sc.render.resolution_x=S; sc.render.resolution_y=int(S*.8); sc.view_settings.view_transform='Standard'
from PIL import Image
ims=[]
views=[(-1,-1.6,.8),(1.5,-1.1,.6),(-1.2,1.5,.7),(1.3,1.3,1.1)]
for i,d in enumerate(views):
    d=Vector(d).normalized(); cam.location=c+d*R*4.3; cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=f'/tmp/pv_{i}_{hashlib.md5(out.encode()).hexdigest()[:5]}.png'; bpy.ops.render.render(write_still=True); ims.append(Image.open(sc.render.filepath).convert('RGB'))
W,H=ims[0].size; sh=Image.new('RGB',(W*2,H*2))
for i,im in enumerate(ims): sh.paste(im,((i%2)*W,(i//2)*H))
sh.save(out)
