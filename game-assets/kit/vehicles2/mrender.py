"""render.py prep.blend texdir Prefix out.png [res] [spp] [view...]  view = az,el,dist[,tx,ty,tz[,lens]]"""
import bpy,sys,math,os
from mathutils import Vector
bl,td,pre,out=sys.argv[1:5]; W=int(sys.argv[5]); spp=int(sys.argv[6]); views=sys.argv[7:]; clay=os.environ.get('CLAY'); KEY=float(os.environ.get('KEY','1')); ASP=float(os.environ.get('ASP','.75')); ENV=float(os.environ.get('ENV','.55'))
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(bl)); sc=bpy.context.scene
lo=Vector((1e9,)*3);hi=-lo
# POSE="DoorL:z:-55;Turret:z:25" turns moving groups (children follow) around their pivots; name:axis:degrees, name:x,y,z:degrees or name:t:dx,dy,dz to slide
if os.environ.get('POSE'):
    import json,re,numpy as np
    from mathutils import Matrix
    cf=json.load(open(os.environ['CFG'])); MOV=cf['moving']; parts=json.load(open(os.path.dirname(bl)+'/info.json'))['parts']; loc={}
    for s in os.environ['POSE'].split(';'):
        n,a,d=s.split(':'); mv_=a=='t'; ax={'x':(1,0,0),'y':(0,1,0),'z':(0,0,1),'t':(0,0,1)}.get(a) or tuple(float(v) for v in a.split(',')); pv=Matrix.Translation(Vector(MOV[n]['pivot'])); loc[n]=Matrix.Translation(Vector([float(v) for v in d.split(',')])) if mv_ else pv@Matrix.Rotation(math.radians(float(d)),4,Vector(ax))@pv.inverted()
    def full(k):
        M=loc.get(k,Matrix()); q=MOV[k].get('parent'); return full(q)@M if q else M
    grp=lambda pn:next((k for k,v in MOV.items() if re.match(v['rx'],pn.split('.')[0])),''); g=np.array(['']+[grp(p) for p in parts])
    for o in [o for o in sc.objects if o.type=='MESH']:
        me=o.data; pid=np.empty(len(me.polygons),np.float32); me.attributes['part_id'].data.foreach_get('value',pid); G=g[np.rint(pid).astype(int)]; lt=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_total',lt); lv=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',lv); lg=np.repeat(G,lt); co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
        for k in set(G)-{''}:
            M=np.array(full(k)); v=np.unique(lv[lg==k]); co[v]=co[v]@M[:3,:3].T+M[:3,3]
        me.vertices.foreach_set('co',co.ravel()); me.update()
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
    op=T('Opacity')
    if op and e: L(op.outputs[0],b.inputs['Alpha']); b.inputs['Specular IOR Level'].default_value=0      # hologram or light beam: no surface to reflect
    elif op:      # thin glass: painted dirt plus fresnel reflection, light passes straight through
        fr=N('ShaderNodeFresnel'); fr.inputs[0].default_value=1.45; mx=N('ShaderNodeMath'); mx.operation='MAXIMUM'; L(op.outputs[0],mx.inputs[0]); ge=N('ShaderNodeNewGeometry'); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY_ADD'; mu.inputs[1].default_value=-1; mu.inputs[2].default_value=1; L(ge.outputs['Backfacing'],mu.inputs[0]); m2=N('ShaderNodeMath'); m2.operation='MULTIPLY'; L(fr.outputs[0],m2.inputs[0]); L(mu.outputs[0],m2.inputs[1]); L(m2.outputs[0],mx.inputs[1]); L(mx.outputs[0],b.inputs['Alpha'])
    if op: sc.cycles.transparent_max_bounces=16
c=(lo+hi)/2; R=(hi-lo).length/2
bpy.ops.mesh.primitive_plane_add(size=R*60,location=(c.x,c.y,lo.z)); g=bpy.context.object; gm=bpy.data.materials.new('g'); gm.use_nodes=True; g.data.materials.append(gm); p=gm.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(.16,.165,.175,1); p.inputs['Roughness'].default_value=.55
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; ev=nt.nodes.new('ShaderNodeTexEnvironment'); ev.image=bpy.data.images.load(os.path.expanduser('~/lib/hdri/studio_small_09.hdr')); mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],ev.inputs[0]); nt.links.new(ev.outputs[0],nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value=ENV
key=bpy.data.objects.new('k',bpy.data.lights.new('k','AREA')); sc.collection.objects.link(key); rim=bpy.data.objects.new('r',bpy.data.lights.new('r','AREA')); sc.collection.objects.link(rim)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam
sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.cycles.transparent_max_bounces=16; sc.cycles.max_bounces=5; sc.cycles.adaptive_threshold=.03; sc.render.use_persistent_data=True
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35
sc.render.resolution_x=W; sc.render.resolution_y=int(W*ASP)
aim=lambda o,t:setattr(o,'rotation_euler',(t-o.location).to_track_quat('-Z','Y').to_euler())
for i,v in enumerate(views or ['-35,20,4.2']):
    q=[float(x) for x in v.split(',')]; az,el=map(math.radians,q[:2]); t=Vector(q[3:6]) if len(q)>=6 else c; cam.data.lens=q[6] if len(q)>6 else 75
    d=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))); cam.location=t+d*R*q[2]; aim(cam,t)
    s=Vector((math.cos(az),math.sin(az),0)); key.location=c-s*R*3+d*R*2+Vector((0,0,R*4)); aim(key,c); key.data.size=R*2.2; key.data.energy=KEY*95*(R/.5)**2; rim.location=c+s*R*3-d*R*3+Vector((0,0,R*2.5)); aim(rim,c); rim.data.size=R*1.5; rim.data.energy=KEY*110*(R/.5)**2; rim.data.color=(.8,.9,1)
    sc.render.filepath=os.path.abspath(out if len(views)<2 else out.replace('.png',f'_{i}.png')); bpy.ops.render.render(write_still=True)
