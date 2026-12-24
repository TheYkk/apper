"""look.py asset "az,el,dist_m,x,y,z[,lens]" ... : fast flat-colour views of base.glb, sheet in ~/out/<a>/look.jpg. HIDE=regex hides parts"""
import bpy,sys,math,os,re,hashlib,colorsys
from mathutils import Vector
from PIL import Image
a=sys.argv[1]; vs=[[float(v) for v in x.split(',')] for x in sys.argv[2:]]; D=os.path.expanduser(f'~/out/{a}'); W=int(os.environ.get('W','800')); Hh=int(W*.625)
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=D+'/base.glb'); sc=bpy.context.scene; hd=os.environ.get('HIDE'); tr=0
C=dict(body_paint=(.55,.16,.03),glass=(.1,.12,.13),rubber=(.02,.02,.02),carbon=(.05,.05,.055),black_plastic=(.03,.03,.03),inner_dark=(.01,.01,.01),mesh_dark=(.02,.02,.02),chrome=(.8,.8,.8),lens_red=(.5,.01,.01),lens_clear=(.7,.75,.8),led_white=(1,1,1),lens_amber=(.6,.2,.01),alcantara=(.10,.10,.11),liner=(.015,.015,.015),red_paint=(.45,.02,.02),screen=(.05,.2,.35),black_paint=(.03,.03,.03))
for o in [o for o in sc.objects if o.type=='MESH']:
    if hd and re.match(hd,o.name): o.hide_render=True; continue
    o.data.calc_loop_triangles(); tr+=len(o.data.loop_triangles)
print('tris',tr,'objects',len(sc.objects))
for m in bpy.data.materials:
    b=m.node_tree and m.node_tree.nodes.get('Principled BSDF'); n=m.name.split('.')[0]
    if not b: continue
    h=int(hashlib.md5(n.encode()).hexdigest()[:6],16); c=C.get(n) or colorsys.hsv_to_rgb((h%360)/360,.35,.4); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Metallic'].default_value=0; b.inputs['Roughness'].default_value=.3
    if n=='glass': b.inputs['Alpha'].default_value=.25
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; ev=nt.nodes.new('ShaderNodeTexEnvironment'); ev.image=bpy.data.images.load(os.path.expanduser('~/lib/hdri/studio_small_09.hdr')); nt.links.new(ev.outputs[0],nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value=1.3
bpy.ops.mesh.primitive_plane_add(size=60); cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam; sc.render.engine='CYCLES'; sc.cycles.samples=10; sc.cycles.use_denoising=True; sc.cycles.max_bounces=3; sc.render.use_persistent_data=True; sc.render.resolution_x=W; sc.render.resolution_y=Hh; cam.data.clip_start=.01
s=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); s.data.energy=1.5; s.rotation_euler=(.7,.3,-.5); sc.collection.objects.link(s); ims=[]
for i,v in enumerate(vs):
    A,E=math.radians(v[0]),math.radians(v[1]); d=Vector((math.sin(A)*math.cos(E),-math.cos(A)*math.cos(E),math.sin(E))); cam.data.lens=v[6] if len(v)>6 else 60; cam.location=Vector(v[3:6])+d*v[2]; cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f'{D}/{os.environ.get("LK","lk")}{i}.png'; bpy.ops.render.render(write_still=True); ims.append(Image.open(f'{D}/{os.environ.get("LK","lk")}{i}.png').convert('RGB'))
S=Image.new('RGB',(W*2,Hh*((len(ims)+1)//2))); [S.paste(m,(i%2*W,i//2*Hh)) for i,m in enumerate(ims)]; S.save(f'{D}/'+os.environ.get('LK','look')+'.jpg',quality=88)
