"""prep.py base.glb outdir config.json [size]
Blender stage: clean, cull hidden faces, seams + UV, bake masks (float32 .npy) per texture set."""
import bpy,bmesh,sys,json,re,math,os,time
import numpy as np
sys.path.insert(0,os.path.expanduser('~/kit')); from uvsplit import split
import collections
from mathutils import Vector
from mathutils.bvhtree import BVHTree
src,out,cfgp=sys.argv[1:4]; SIZE=int(sys.argv[4]) if len(sys.argv)>4 else 2048
cfg=json.load(open(cfgp)); os.makedirs(out,exist_ok=True); T0=time.time()
def log(*a): print(f"[{time.time()-T0:6.1f}s]",*a,flush=True)
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src)
sc=bpy.context.scene; objs=[o for o in sc.objects if o.type=='MESH']
inst={}      # repeated parts (name_0, name_1 ... from inst()) can share UV space: config "stack": {"part regex": variants}
STK=cfg.get('stack',{})
for o in objs:
    b=re.sub(r'([_.]\d+)+$','',o.name)
    if b==o.name: continue
    q=next((v for rx,v in STK.items() if re.match(rx,b)),None)
    if q: inst[o.name]=(b,o.data.name,q)
for o in objs:                       # single user, world space
    if o.data.users>1: o.data=o.data.copy()
    M=o.matrix_world.copy(); o.parent=None; o.data.transform(M); o.matrix_world.identity()
    if M.determinant()<0: o.data.flip_normals()
mats=sorted({o.data.materials[0].name.split('.')[0] for o in objs}); parts=[]
SHARP=math.radians(cfg.get('sharp_angle',38))
MOV=cfg.get('moving',{}); grp=lambda pn:next((k for k,v in MOV.items() if re.match(v['rx'],pn.split('.')[0])),'')      # opt-in: parts that move, see package.py
geo={}
for o in objs:
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6)
    bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-6)
    for l in list(bm.loops.layers.uv.values()): bm.loops.layers.uv.remove(l)
    bm.to_mesh(o.data); bm.free()
    if o.data.has_custom_normals: 
        bpy.context.view_layer.objects.active=o; bpy.ops.mesh.customdata_custom_splitnormals_clear()
    gv,gf=geo.setdefault(grp(o.name),([],[])); n=len(gv); gv+=[v.co[:] for v in o.data.vertices]; gf+=[[i+n for i in p.vertices] for p in o.data.polygons]
bvhs={k:BVHTree.FromPolygons(*g) for k,g in geo.items()}      # faces count as hidden only behind parts that move with them
nr=[Vector(p.normal) for o in objs for p in o.data.polygons]
rng=np.random.default_rng(1); D=rng.normal(size=(64,3)); D/=np.linalg.norm(D,axis=1)[:,None]; D=[Vector(d) for d in D]
def inside(p,nn):
    # all outward rays must exit through a back face => buried inside another closed solid
    k=0
    for d in D:
        if d.dot(nn)<0.15: continue
        h=bvh.ray_cast(p+nn*2e-5,d)
        if h[0] is None or h[1].dot(d)<=0: return False
        k+=1
        if k>=10: return True
    return True
SAFE=cfg.get('cull')=='safe'        # opt-in: a long face with hidden corners but a visible stretch is kept
def edges_hidden(f,c):
    V=[v.co for v in f.verts]; n=len(V)
    return all(inside(V[i].lerp(V[(i+1)%n],q).lerp(c,.08),f.normal) for i in range(n) if (V[i]-V[(i+1)%n]).length>.012 for q in (.12,.25,.38,.5,.62,.75,.88))
cull=0;tot=0;dels={}
ckey=lambda o:inst.get(o.name,o.name)
for o in objs:
    bm=bmesh.new(); bm.from_mesh(o.data); dele=[]; bvh=bvhs[grp(o.name)]
    for f in bm.faces:
        tot+=1; c=f.calc_center_median(); 
        if inside(c,f.normal) and all(inside(v.co.lerp(c,.06),f.normal) for v in f.verts) and (not SAFE or edges_hidden(f,c)): dele.append(f)
    dele=[f for f in dele]
    drop=[v for rx,v in cfg.get('drop',{}).items() if re.match(rx,o.name)]      # opt-in {part regex: [x,y,z,min dot]}: faces pointing this way never show
    if drop: dele=list(set(dele)|{f for f in bm.faces for v in drop if f.normal.dot(Vector(v[:3]).normalized())>v[3]})
    di=cfg.get('drop_in')      # inner side of thin body panels that nothing can see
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
    bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); cull+=len(s); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in s],context='FACES'); bm.to_mesh(o.data); bm.free()
log("faces",tot,"culled hidden",cull)
sets=cfg['sets']; bysets={k:[] for k in sets}; src_of={}; seen_=collections.defaultdict(list)
for o in objs:
    if not o.data.polygons: log('HIDDEN PART REMOVED',o.name); bpy.data.objects.remove(o); continue      # fully hidden part: an empty mesh would crash render.py
    pn=o.name.split('.')[0]; parts.append(o.name)
    if o.name in inst:
        q=seen_[(inst[o.name],len(o.data.polygons))]
        if len(q)<inst[o.name][2]: q.append(len(parts))
        else: src_of[len(parts)]=q[len(parts)%inst[o.name][2]]
    mid=mats.index(o.data.materials[0].name.split('.')[0])+1
    for nm,typ,val in(('mat_id','FLOAT',mid),('part_id','FLOAT',len(parts))):
        a=o.data.attributes.new(nm,typ,'FACE'); a.data.foreach_set('value',[float(val)]*len(o.data.polygons))
    for k,rx in sets.items():
        if re.match(rx,pn): bysets[k].append(o); break
def activate(o):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
joined=[]
def seams(bm):
    for e in bm.edges:
        sh=len(e.link_faces)!=2 or e.calc_face_angle(4)>SHARP
        e.seam=sh; e.smooth=not sh
    # cut every island with more than one boundary loop (tubes, washers) so it can flatten
    bm.faces.ensure_lookup_table(); isl=np.zeros(len(bm.faces),int)-1; k=0; bad=[]
    for f0 in bm.faces:
        if isl[f0.index]>=0: continue
        st=[f0]; isl[f0.index]=k; fs=[]
        while st:
            f=st.pop(); fs.append(f)
            for e in f.edges:
                if e.seam: continue
                for g in e.link_faces:
                    if isl[g.index]<0: isl[g.index]=k; st.append(g)
        k+=1; fset=set(fs)
        for _ in range(80):
            # corner-split topology: boundary edges -> loops
            bd=[e for f in fs for e in f.edges if e.seam]
            E={e for f in fs for e in f.edges}; V={v for f in fs for v in f.verts}
            adj={}
            for e in set(bd):
                for v in e.verts: adj.setdefault(v,[]).append(e)
            seen={};nl=0
            for v in adj:
                if v in seen: continue
                q=[v]; seen[v]=nl
                while q:
                    a=q.pop()
                    for e in adj[a]:
                        b=e.other_vert(a)
                        if b not in seen: seen[b]=nl; q.append(b)
                nl+=1
            if nl==0: bad+=fs; break          # closed surface -> smart project
            if nl==1: break
            # cheapest path from loop 0 to any other loop over interior edges (Dijkstra)
            import heapq
            dist={v:0. for v in seen if seen[v]==0}; prev={}; h=[(0.,v.index,v) for v in dist]; heapq.heapify(h); end=None
            while h:
                d,_i,a=heapq.heappop(h)
                if d>dist[a]: continue
                if seen.get(a,0)>0: end=a; break
                for e in a.link_edges:
                    if e.seam or e not in E: continue
                    b=e.other_vert(a); nd=d+e.calc_length()
                    if nd<dist.get(b,1e9): dist[b]=nd; prev[b]=(a,e); heapq.heappush(h,(nd,b.index,b))
            if end is None: break
            while end in prev: a,e=prev[end]; e.seam=True; end=a
    return bad
for k,os_ in bysets.items():
    bpy.ops.object.select_all(action='DESELECT')
    for o in os_: o.select_set(True)
    bpy.context.view_layer.objects.active=os_[0]; bpy.ops.object.join(); o=bpy.context.object; o.name=k; o.data.name=k
    o.data.materials.clear(); m=bpy.data.materials.new(k); m.use_nodes=True; o.data.materials.append(m); o.data.polygons.foreach_set('material_index',[0]*len(o.data.polygons))
    o.data.uv_layers.new(name='UVMap'); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); bm.verts.index_update()
    bad=seams(bm); badi=[f.index for f in bad]; bm.to_mesh(o.data); bm.free()
    activate(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_mode(type='FACE')
    bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.unwrap(method='ANGLE_BASED',margin=0.0)
    if cfg.get('pack')=='compact':      # opt-in: cuts sprawling islands, fast AABB packing
        # loops, frames and branching strips waste the sheet: cut them by octant until every large island is compact
        for it in range(5):
            bpy.ops.object.mode_set(mode='OBJECT'); me=o.data; bm=bmesh.new(); bm.from_mesh(me); uv=bm.loops.layers.uv.active; bm.faces.ensure_lookup_table(); seen=set(); ncut=0; ext=max(o.dimensions)
            for f0 in bm.faces:
                if f0.index in seen: continue
                st=[f0]; seen.add(f0.index); fs=[]
                while st:
                    f=st.pop(); fs.append(f)
                    for e in f.edges:
                        if not e.seam:
                            for g in e.link_faces:
                                if g.index not in seen: seen.add(g.index); st.append(g)
                if len(fs)<3: continue
                p=np.array([l[uv].uv[:] for f in fs for l in f.loops]); c3=np.array([f.calc_center_median()[:] for f in fs]); v3=np.array([v.co[:] for f in fs for v in f.verts]); sz=(v3.max(0)-v3.min(0))
                if sz.max()<ext*.035: continue
                q=p-p.mean(0); _,vec=np.linalg.eigh(q.T@q); q=q@vec; bb=np.prod(q.max(0)-q.min(0)); ua=0
                for f in fs:
                    w=[l[uv].uv for l in f.loops]; ua+=abs(sum(w[i].x*w[(i+1)%len(w)].y-w[(i+1)%len(w)].x*w[i].y for i in range(len(w))))/2
                if ua>.42*bb: continue
                inner=[e for f in fs for e in f.edges if not e.seam and len(e.link_faces)==2]
                sharpish=[e for e in inner if e.calc_face_angle(0)>math.radians(14)]
                if sharpish:      # strips that meet in a corner: separate them along the folds first
                    for e in sharpish: e.seam=True
                    ncut+=len(sharpish); continue
                flat=all(e.calc_face_angle(0)<.01 for e in inner)
                if flat and max((e.calc_length() for e in inner),default=0)>.5*np.linalg.norm(sz): continue      # flat plate with long fan triangles
                mid=(v3.max(0)+v3.min(0))/2; use=sz>sz.max()*.25; key={f.index:tuple((c3[i]>mid)&use) for i,f in enumerate(fs)}
                for f in fs:
                    for e in f.edges:
                        if e.seam: continue
                        if any(key.get(g.index)!=key[f.index] for g in e.link_faces): e.seam=True; ncut+=1
            bm.to_mesh(me); bm.free(); log(k,'compact pass',it,'cut',ncut)
            bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
            if not ncut: break
            bpy.ops.uv.unwrap(method='ANGLE_BASED',margin=0.0)
    # find distorted / flipped islands and re-do them with smart project
    bpy.ops.object.mode_set(mode='OBJECT'); me=o.data
    bm=bmesh.new(); bm.from_mesh(me); uv=bm.loops.layers.uv.active; bm.faces.ensure_lookup_table()
    seen=set(); redo=set(badi)
    for f0 in bm.faces:
        if f0.index in seen: continue
        st=[f0]; seen.add(f0.index); fs=[]
        while st:
            f=st.pop(); fs.append(f)
            for e in f.edges:
                if not e.seam:
                    for g in e.link_faces:
                        if g.index not in seen: seen.add(g.index); st.append(g)
        a3=np.array([f.calc_area() for f in fs]); a2=[]
        for f in fs:
            p=[l[uv].uv for l in f.loops]; a2.append(sum(p[i].x*p[(i+1)%len(p)].y-p[(i+1)%len(p)].x*p[i].y for i in range(len(p)))/2)
        a2=np.array(a2); sg=np.sign(a2.sum()) or 1; a2=a2*sg
        r=a2/np.maximum(a3,1e-14); med=np.average(r,weights=a3+1e-14)
        w=a3/max(a3.sum(),1e-14); err=(w*np.minimum(np.abs(np.log(np.clip(r/max(med,1e-14),1e-3,1e3))),3)).sum()
        if err>0.35 or (w[a2<=0].sum()>0.02): redo|={f.index for f in fs}
    bm.free(); log(k,"faces",len(me.polygons),"islands redone faces",len(redo))
    if redo:
        sel=np.zeros(len(me.polygons),bool); sel[list(redo)]=True; me.polygons.foreach_set('select',sel)
        me.edges.foreach_set('select',[False]*len(me.edges)); me.vertices.foreach_set('select',[False]*len(me.vertices)); me.polygons.foreach_set('select',sel)
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=0.0); bpy.ops.object.mode_set(mode='OBJECT')
    if cfg.get('split'):      # opt-in
        # --- split islands that overlap themselves (coiled cords, cones, long curved strips): halve them by walking distance until clean
        def tri_overlap(P):
            "P: (n,k,2) polygons as lists; share of doubly covered pixels of one island"
            al=np.concatenate(P); lo=al.min(0); sz=(al.max(0)-lo).max()+1e-12; R=max(96,min(700,int(14*len(P)**.5*3))); cnt=np.zeros((R,R),np.uint8)
            for p in P:
                p=(p-lo)/sz*(R-2)+1
                for j in range(1,len(p)-1):
                    t=np.stack([p[0],p[j],p[j+1]]); x0,y0=np.floor(t.min(0)).astype(int); x1,y1=np.ceil(t.max(0)).astype(int); 
                    if x1<=x0 or y1<=y0: continue
                    X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5); (ax,ay),(bx,by),(cx,cy)=t; d=(bx-ax)*(cy-ay)-(cx-ax)*(by-ay)
                    if abs(d)<1e-9: continue
                    u=((X-ax)*(cy-ay)-(cx-ax)*(Y-ay))/d; v=((bx-ax)*(Y-ay)-(X-ax)*(by-ay))/d; cnt[y0:y1,x0:x1]+=((u>2e-3)&(v>2e-3)&(u+v<1-2e-3)).astype(np.uint8)
            return (cnt>1).sum()/max((cnt>0).sum(),1),int((cnt>1).sum())
        me=o.data; bm=bmesh.new(); bm.from_mesh(me); uv=bm.loops.layers.uv.active; bm.faces.ensure_lookup_table(); kf=lambda l:(l.vert.index,round(l[uv].uv.x,6),round(l[uv].uv.y,6)); own={}; nb={f.index:set() for f in bm.faces}
        for f in bm.faces:
            L=list(f.loops)
            for i in range(len(L)):
                ek=tuple(sorted((kf(L[i]),kf(L[(i+1)%len(L)])))); 
                if ek in own: nb[f.index].add(own[ek]); nb[own[ek]].add(f.index)
                else: own[ek]=f.index
        todo=[];seen=set()
        for f0 in bm.faces:
            if f0.index in seen: continue
            st=[f0.index]; seen.add(f0.index); fs=[]
            while st:
                a=st.pop(); fs.append(a)
                for b in nb[a]:
                    if b not in seen: seen.add(b); st.append(b)
            todo.append(fs)
        PU={f.index:np.array([l[uv].uv[:] for l in f.loops]) for f in bm.faces}; done=[];nsp=0
        while todo:
            fs=todo.pop()
            if len(fs)<3: done.append(fs); continue
            sh,npx=tri_overlap([PU[i] for i in fs])
            if sh<.004 or npx<4: done.append(fs); continue
            S=set(fs)
            def bfs(a):
                o_=[a]; s_={a}
                for q in o_:
                    for b in nb[q]:
                        if b in S and b not in s_: s_.add(b); o_.append(b)
                return o_
            o1=bfs(fs[0]); o2=bfs(o1[-1]); h=len(o2)//2; A=set(o2[:h]); nsp+=1
            for part in (A,S-A):                     # keep each half connected
                rest=set(part)
                while rest:
                    a=rest.pop(); st=[a]; c=[a]
                    while st:
                        q=st.pop()
                        for b in nb[q]:
                            if b in rest: rest.discard(b); st.append(b); c.append(b)
                    todo.append(c)
        G=int(math.ceil(len(done)**.5)); big=max((np.ptp(np.concatenate([PU[i] for i in fs]),axis=0).max() for fs in done),default=1)*1.1; 
        if nsp:
            for n_,fs in enumerate(done):
                lo=np.concatenate([PU[i] for i in fs]).min(0); of=np.array([(n_%G)*big,(n_//G)*big])-lo
                for i in fs:
                    for l in bm.faces[i].loops: l[uv].uv=(l[uv].uv.x+of[0],l[uv].uv.y+of[1])
            bm.to_mesh(me)
        bm.free(); log(k,'islands',len(done),'overlap splits',nsp)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT')
    bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT')
    rules=cfg.get('uv_scale',{})
    pf={i+1:next((s for rx,s in rules.items() if re.match(rx,pn)),1.0) for i,pn in enumerate(parts)}
    me=o.data; pid=np.empty(len(me.polygons),np.float32); me.attributes['part_id'].data.foreach_get('value',pid); pid=np.rint(pid).astype(int)
    lt=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_total',lt); lp=np.repeat(pid,lt); rd=np.zeros(len(me.polygons),bool); rd[list(redo)]=True; lr=np.repeat(rd,lt)
    uvs=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',uvs); uvs=uvs.reshape(-1,2)
    uvs-=uvs.min(0); span=float(uvs.max())+.01; uvs[:,1]+=lr*span*1.01
    ls=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_start',ls); lv=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',lv); fn=np.empty(len(me.polygons)*3,np.float32); me.polygons.foreach_get('normal',fn); fa=np.empty(len(me.polygons),np.float32); me.polygons.foreach_get('area',fa)
    uvs=split(uvs.astype(np.float64),ls,lt,lv,fn.reshape(-1,3),fa,log=lambda *a:log(k,*a)); span=float(uvs.max())+.01
    fv=np.array([pf.get(i,1.) for i in range(len(parts)+1)]); uvs*=fv[lp][:,None]; u=sorted(set(fv)); off=0.
    cell=np.searchsorted(u,fv[lp]); uvs[:,0]+=cell*span*max(u)*1.05
    ns=0
    for p in np.unique(pid):
        if p in src_of:
            a_=lp==p; b_=lp==src_of[p]
            if a_.sum()==b_.sum()>0: uvs[a_]=uvs[b_]; ns+=1
    uvs/=uvs.max(); me.uv_layers[0].data.foreach_set('uv',uvs.ravel().astype(np.float32)); log(k,'stacked copies',ns)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.pack_islands(merge_overlap=True,rotate=True,rotate_method='CARDINAL',margin_method='FRACTION',margin=cfg.get('margin',0.0016),shape_method='CONCAVE' if cfg.get('pack')!='compact' and len(me.polygons)<cfg.get('concave_max',12000) else 'AABB')
    bpy.ops.object.mode_set(mode='OBJECT')
    # split normals at UV seams with hard edges, weighted normals
    md=o.modifiers.new('wn','WEIGHTED_NORMAL'); md.keep_sharp=True; md.weight=80; bpy.ops.object.modifier_apply(modifier='wn')
    tri=o.modifiers.new('t','TRIANGULATE'); tri.keep_custom_normals=True; bpy.ops.object.modifier_apply(modifier='t')
    joined.append(o); log(k,"tris",len(o.data.polygons),"uv packed")
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'{out}/prep.blend'))
for o in joined:
    me=o.data; uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,3,2)
    ar=np.empty(len(me.polygons),np.float32); me.polygons.foreach_get('area',ar); d1=uv[:,1]-uv[:,0]; d2=uv[:,2]-uv[:,0]; uva=np.abs(d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0])/2
    pid=np.empty(len(me.polygons),np.float32); me.attributes['part_id'].data.foreach_get('value',pid); pid=pid.round().astype(int)
    A=np.bincount(pid,ar); U=np.bincount(pid,uva); tx=np.sqrt(A/np.maximum(U,1e-12))/SIZE
    me.attributes.new('texel','FLOAT','FACE').data.foreach_set('value',(tx[pid]*1000).astype(np.float32))
if os.environ.get('UVONLY'):      # layout test without bakes
    for o in joined:
        me=o.data; uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,3,2); d1=uv[:,1]-uv[:,0]; d2=uv[:,2]-uv[:,0]
        log(o.name,'uv_fill %.3f'%(np.abs(d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0]).sum()/2))
    sys.exit()
# ---------- bakes ----------
for o in joined:
    me=o.data; pid=np.empty(len(me.polygons),np.float32); me.attributes['part_id'].data.foreach_get('value',pid); dup=np.isin(np.rint(pid).astype(int),list(src_of)); uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,3,2)
    uv0=uv.copy(); uv[dup]=uv[dup]*1e-3-3; me.uv_layers[0].data.foreach_set('uv',uv.ravel()); o['dup']=int(dup.sum())

sc.render.engine='CYCLES'; sc.cycles.use_adaptive_sampling=False; sc.render.bake.margin=0; sc.cycles.max_bounces=0; sc.cycles.use_denoising=False
info={'mats':mats,'parts':parts,'size':SIZE,'sets':{}}
R=cfg.get('bevel_radius',0.0012)
for o in joined:
    for g in joined: g.hide_render=g is not o and g.name in cfg.get('ao_hide',[])+cfg.get('see_through',[])+os.environ.get('AO_HIDE','').split()      # opt-in: sets (glass, loose covers) that must not shade the others
    k=o.name; m=o.data.materials[0]; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new
    outn=N('ShaderNodeOutputMaterial'); em=N('ShaderNodeEmission'); geo=N('ShaderNodeNewGeometry'); L(em.outputs[0],outn.inputs[0])
    img=N('ShaderNodeTexImage'); nt.nodes.active=img
    def bake(name,typ='EMIT',spp=1,**kw):
        im=bpy.data.images.new(name,SIZE,SIZE,float_buffer=True,alpha=True); im.generated_color=(0,0,0,0); im.colorspace_settings.name='Non-Color'; img.image=im
        sc.cycles.samples=spp; activate(o); bpy.ops.object.bake(type=typ,use_clear=False,margin=0,**kw)
        a=np.empty(SIZE*SIZE*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(SIZE,SIZE,4)[::-1,:,:3].copy(); np.save(f'{out}/{k}_{name}.npy',a); bpy.data.images.remove(im); log(k,name,spp)
    L(geo.outputs['Position'],em.inputs[0]); 
    # emission clamps negatives: offset
    off=N('ShaderNodeVectorMath'); off.operation='ADD'; off.inputs[1].default_value=(10,10,10)
    L(geo.outputs['Position'],off.inputs[0]); L(off.outputs[0],em.inputs[0]); bake('pos')
    off.inputs[1].default_value=(2,2,2); L(geo.outputs['Normal'],off.inputs[0]); bake('nrm')
    bw=N('ShaderNodeBevel'); bw.samples=4; bw.inputs['Radius'].default_value=cfg.get('edge_radius',0.0035); L(bw.outputs[0],off.inputs[0]); bake('edge',spp=cfg.get('spp_edge',6))
    a1=N('ShaderNodeAttribute'); a1.attribute_name='mat_id'; a2=N('ShaderNodeAttribute'); a2.attribute_name='part_id'
    cb=N('ShaderNodeCombineXYZ'); L(a1.outputs['Fac'],cb.inputs[0]); L(a2.outputs['Fac'],cb.inputs[1]); a3=N('ShaderNodeAttribute'); a3.attribute_name='texel'; L(a3.outputs['Fac'],cb.inputs[2]); L(cb.outputs[0],em.inputs[0]); bake('ids')
    ao1=N('ShaderNodeAmbientOcclusion'); ao1.samples=2; ao1.inputs['Distance'].default_value=cfg.get('ao_dist',0.15)
    ao2=N('ShaderNodeAmbientOcclusion'); ao2.samples=2; ao2.inputs['Distance'].default_value=cfg.get('cav_dist',0.012)
    ao3=N('ShaderNodeAmbientOcclusion'); ao3.samples=1; ao3.inputs['Distance'].default_value=0.6; ao3.inputs['Normal'].default_value=(0,0,1)
    cb2=N('ShaderNodeCombineXYZ'); L(ao1.outputs['AO'],cb2.inputs[0]); L(ao2.outputs['AO'],cb2.inputs[1]); L(ao3.outputs['AO'],cb2.inputs[2]); L(cb2.outputs[0],em.inputs[0]); bake('ao',spp=cfg.get('spp_ao',20))
    bs=N('ShaderNodeBsdfPrincipled'); bw.inputs['Radius'].default_value=R; L(bw.outputs[0],bs.inputs['Normal']); L(bs.outputs[0],outn.inputs[0]); bake('tnrm','NORMAL',spp=cfg.get('spp_nrm',8),normal_space='TANGENT')
    # texel size in metres
    me=o.data; uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,3,2)
    ar=np.empty(len(me.polygons),np.float32); me.polygons.foreach_get('area',ar)
    d1=uv[:,1]-uv[:,0]; d2=uv[:,2]-uv[:,0]; uva=np.abs(d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0])/2
    keep=uv[:,:,0].min(1)>-1; ntri=len(ar); ar=ar[keep]; uva=uva[keep]
    info['sets'][k]={'texel_m':float(math.sqrt(ar.sum()/uva.sum())/SIZE),'uv_fill':float(uva.sum()),'tris':ntri}; log(info['sets'][k])
if MOV: info['moving']={k:v['rx'] for k,v in MOV.items()}      # package.py checks that the groups are still the same
json.dump(info,open(f'{out}/info.json','w'))
