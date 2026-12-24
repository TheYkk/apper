"""prep.py base.glb outdir config.json [size]
Blender stage: clean, cull hidden faces, seams + UV, bake masks (float32 .npy) per texture set."""
import bpy,bmesh,sys,json,re,math,os,time
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
src,out,cfgp=sys.argv[1:4]; SIZE=int(sys.argv[4]) if len(sys.argv)>4 else 2048
cfg=json.load(open(cfgp)); os.makedirs(out,exist_ok=True); T0=time.time()
def log(*a): print(f"[{time.time()-T0:6.1f}s]",*a,flush=True)
REUSE=os.environ.get('REUSE')      # folder of an earlier bake of the same mesh: keeps its UVs and only bakes again
if REUSE:
    bpy.ops.wm.open_mainfile(filepath=os.path.abspath(f'{REUSE}/prep.blend')); sc=bpy.context.scene; _i=json.load(open(f'{REUSE}/info.json')); mats=_i['mats']; parts=_i['parts']; joined=[bpy.data.objects[k] for k in cfg['sets']]
    def activate(o):
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
else:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src)
    sc=bpy.context.scene; objs=[o for o in sc.objects if o.type=='MESH']
    for o in objs:                       # single user, world space
        if o.data.users>1: o.data=o.data.copy()
        M=o.matrix_world.copy(); o.parent=None; o.data.transform(M); o.matrix_world.identity()
        if M.determinant()<0: o.data.flip_normals()
    mats=sorted({o.data.materials[0].name.split('.')[0] for o in objs}); parts=[]
    SHARP=math.radians(cfg.get('sharp_angle',38))
    allv=[];allf=[];n=0
    for o in objs:
        bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6)
        bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-6)
        for l in list(bm.loops.layers.uv.values()): bm.loops.layers.uv.remove(l)
        bm.to_mesh(o.data); bm.free()
        if o.data.has_custom_normals: 
            bpy.context.view_layer.objects.active=o; bpy.ops.mesh.customdata_custom_splitnormals_clear()
        vs=[v.co[:] for v in o.data.vertices]; allv+=vs; allf+=[[i+n for i in p.vertices] for p in o.data.polygons]; n+=len(vs)
    bvh=BVHTree.FromPolygons(allv,allf)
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
    cull=0;tot=0
    for o in objs:
        bm=bmesh.new(); bm.from_mesh(o.data); dele=[]
        for f in bm.faces:
            tot+=1; c=f.calc_center_median(); 
            if inside(c,f.normal) and all(inside(v.co.lerp(c,.06),f.normal) for v in f.verts): dele.append(f)
        cull+=len(dele); bmesh.ops.delete(bm,geom=dele,context='FACES'); bm.to_mesh(o.data); bm.free()
    log("faces",tot,"culled hidden",cull)
    sets=cfg['sets']; bysets={k:[] for k in sets}
    for o in objs:
        if not o.data.polygons: continue
        pn=o.name.split('.')[0]; parts.append(o.name); mid=mats.index(o.data.materials[0].name.split('.')[0])+1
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
        # extra: config 'cut_az' {part regex: [azimuth from front, ...], or {"c":[x,y],"az":[...]}} cuts long wrapped islands without a hard edge
        pl=bm.faces.layers.float.get('part_id')
        for rx,spec in cfg.get('cut_az',{}).items():
            spec=spec if isinstance(spec,dict) else {'c':[0,0],'az':spec}; ok={i+1 for i,pn in enumerate(parts) if re.match(rx,pn)}; cx,cy=spec['c']; hit=0
            for e in bm.edges:
                if not e.link_faces or round(e.link_faces[0][pl]) not in ok: continue
                a=[math.degrees(math.atan2(v.co.x-cx,-(v.co.y-cy))) for v in e.verts]
                if all(math.hypot(v.co.x-cx,v.co.y-cy)>1e-3 for v in e.verts) and any(all(abs((q-z+180)%360-180)<spec.get('tol',.6) for q in a) for z in spec['az']): e.seam=True; hit+=1
            log('cut',rx,hit)
        # 'cut_z' {part regex: [z, ...]} the same for tall parts
        for rx,zs in cfg.get('cut_z',{}).items():
            ok={i+1 for i,pn in enumerate(parts) if re.match(rx,pn)}
            for e in bm.edges:
                if e.link_faces and round(e.link_faces[0][pl]) in ok and any(all(abs(v.co.z-z)<5e-4 for v in e.verts) for z in zs): e.seam=True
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
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT')
        bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT')
        rules=cfg.get('uv_scale',{})
        if rules:                          # artist texel-density priority per part
            pf={i+1:next((s for rx,s in rules.items() if re.match(rx,pn)),1.0) for i,pn in enumerate(parts)}
            me=o.data; pid=np.empty(len(me.polygons),np.float32); me.attributes['part_id'].data.foreach_get('value',pid)
            ls=np.empty(len(me.polygons),np.int32); lt=ls.copy(); me.polygons.foreach_get('loop_start',ls); me.polygons.foreach_get('loop_total',lt)
            fac=np.repeat([pf[int(round(p))] for p in pid],lt)
            uvs=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',uvs); uvs=uvs.reshape(-1,2)*fac[:,None]; me.uv_layers[0].data.foreach_set('uv',uvs.ravel().astype(np.float32))
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.pack_islands(rotate=True,rotate_method='CARDINAL',margin_method='FRACTION',margin=cfg.get('margin',0.0016),shape_method=os.environ.get('SHAPE') or cfg.get('shape','AABB'))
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
# ---------- bakes ----------
sc.render.engine='CYCLES'; sc.cycles.use_adaptive_sampling=False; sc.render.bake.margin=0; sc.cycles.max_bounces=0; sc.cycles.use_denoising=False
info={'mats':mats,'parts':parts,'size':SIZE,'sets':{}}
R=cfg.get('bevel_radius',0.0012)
for o in joined:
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
    info['sets'][k]={'texel_m':float(math.sqrt(ar.sum()/uva.sum())/SIZE),'uv_fill':float(uva.sum()),'tris':len(ar)}; log(info['sets'][k])
json.dump(info,open(f'{out}/info.json','w'))
