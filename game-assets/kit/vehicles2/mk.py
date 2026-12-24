"""builds mprep.py from the shared prep.py (moving parts, cull, glass) plus the vehicle kit's UV stacking and splitting"""
import os,re
K=os.path.expanduser('~/kit/'); p=open(K+'prep.py').read()
def R(a,b,c=1):
    global p
    assert p.count(a)>=1,a; p=p.replace(a,b,c)
R("import numpy as np\n","import numpy as np\nsys.path.insert(0,os.path.expanduser('~/kit')); from uvsplit import split\nimport collections\n")
R("for o in objs:                       # single user, world space","""inst={}      # repeated parts (name_0, name_1 ... from inst()) can share UV space: config "stack": {"part regex": variants}
STK=cfg.get('stack',{})
for o in objs:
    b=re.sub(r'([_.]\\d+)+$','',o.name)
    if b==o.name: continue
    q=next((v for rx,v in STK.items() if re.match(rx,b)),None)
    if q: inst[o.name]=(b,o.data.name,q)
for o in objs:                       # single user, world space""")
R("cull=0;tot=0\nfor o in objs:","cull=0;tot=0;dels={}\nckey=lambda o:inst.get(o.name,o.name)\nfor o in objs:")
R("dele.append(f)\n","dele.append(f)\n    dele=[f for f in dele]\n")
R("    cull+=len(dele); bmesh.ops.delete(bm,geom=dele,context='FACES'); bm.to_mesh(o.data); bm.free()","""    di=cfg.get('drop_in')      # inner side of thin body panels that nothing can see
    if di and re.match(di['rx'],o.name):
        S_=set(dele)
        for f in bm.faces:
            c=f.calc_center_median(); q=Vector((0,min(max(c.y,di['y'][0]),di['y'][1]),di['z']))-c
            if f.normal.dot(q.normalized())>di.get('dot',.35): S_.add(f)
        dele=list(S_)
    k=ckey(o); s={f.index for f in dele}; dels[k]=dels[k]&s if k in dels else s; bm.free()
for o in objs:
    s=dels[ckey(o)]
    if not s: continue
    bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); cull+=len(s); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in s],context='FACES'); bm.to_mesh(o.data); bm.free()""")
R("sets=cfg['sets']; bysets={k:[] for k in sets}","sets=cfg['sets']; bysets={k:[] for k in sets}; src_of={}; seen_=collections.defaultdict(list)")
R("parts.append(o.name); mid=","""parts.append(o.name)
    if o.name in inst:
        q=seen_[(inst[o.name],len(o.data.polygons))]
        if len(q)<inst[o.name][2]: q.append(len(parts))
        else: src_of[len(parts)]=q[len(parts)%inst[o.name][2]]
    mid=""")
a=p.index("    rules=cfg.get('uv_scale',{})"); b=p.index("    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.pack_islands")
g=open(K+'gprep.py').read(); x=g.index("    rules=cfg.get('uv_scale',{})"); y=g.index("    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.pack_islands")
p=p[:a]+g[x:y]+p[b:]
R("pack_islands(rotate=True","pack_islands(merge_overlap=True,rotate=True")
# bake only the first of each stacked family, so AO and positions come from one place
R("for o in joined:\n    me=o.data; uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,3,2)\n    ar=","for o in joined:\n    me=o.data; uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,3,2)\n    ar=")
R("# ---------- bakes ----------","""# ---------- bakes ----------
for o in joined:
    me=o.data; pid=np.empty(len(me.polygons),np.float32); me.attributes['part_id'].data.foreach_get('value',pid); dup=np.isin(np.rint(pid).astype(int),list(src_of)); uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,3,2)
    uv0=uv.copy(); uv[dup]=uv[dup]*1e-3-3; me.uv_layers[0].data.foreach_set('uv',uv.ravel()); o['dup']=int(dup.sum())
""")
# measured on the unique faces only
R("info['sets'][k]={'texel_m':float(math.sqrt(ar.sum()/uva.sum())/SIZE)","keep=uv[:,:,0].min(1)>-1; ntri=len(ar); ar=ar[keep]; uva=uva[keep]\n    info['sets'][k]={'texel_m':float(math.sqrt(ar.sum()/uva.sum())/SIZE)")
R("'tris':len(ar)}; log","'tris':ntri}; log")
open('mprep.py','w').write(p)
# renderer with camera light options and posed moving parts
p=open(K+'render.py').read()
R("clay=os.environ.get('CLAY')","clay=os.environ.get('CLAY'); KEY=float(os.environ.get('KEY','1')); ASP=float(os.environ.get('ASP','.75')); ENV=float(os.environ.get('ENV','.55'))")
R("default_value=.55\nkey=","default_value=ENV\nkey=")
R("int(W*.75)","int(W*ASP)"); R("energy=95*","energy=KEY*95*"); R("energy=110*","energy=KEY*110*")
R("lo=Vector((1e9,)*3);hi=-lo\n","""lo=Vector((1e9,)*3);hi=-lo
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
""")
R("key.location=c-s*R*3","key.location=c-s*R*3")
R("sc.cycles.use_denoising=True","sc.cycles.use_denoising=True; sc.cycles.transparent_max_bounces=16")
R("L(fr.outputs[0],mx.inputs[1])","ge=N('ShaderNodeNewGeometry'); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY_ADD'; mu.inputs[1].default_value=-1; mu.inputs[2].default_value=1; L(ge.outputs['Backfacing'],mu.inputs[0]); m2=N('ShaderNodeMath'); m2.operation='MULTIPLY'; L(fr.outputs[0],m2.inputs[0]); L(mu.outputs[0],m2.inputs[1]); L(m2.outputs[0],mx.inputs[1])")      # inner side of a pane: no total reflection
open('mrender.py','w').write(p)
