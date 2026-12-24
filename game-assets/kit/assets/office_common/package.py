"""package.py name Prefix bk tex dest : GLB (2K maps), FBX LOD0-2, 4K maps, Painter mesh maps
config.json "moving": {"Door":{"rx":"^door","pivot":[x,y,z],"parent":"Other"}} (metres, first match wins, parent optional) exports those parts as
their own meshes with the origin on the pivot. Everything else is the body; groups without a parent hang on it.
Optional "rot":[x,y,z] (degrees, model space) turns the local axes, e.g. so that a door modelled ajar has rotation 0 when closed."""
import bpy,bmesh,sys,os,shutil,json,glob,re,math,tempfile
import numpy as np
from PIL import Image
from mathutils import Matrix,Euler
name,pre,bk,tex,dest=sys.argv[1:6]; Image.MAX_IMAGE_PIXELS=None
for d in('textures','painter/mesh_maps','painter/layer_masks'): os.makedirs(f'{dest}/{d}',exist_ok=True)
for f in glob.glob(f'{tex}/T_*.png'): shutil.copyfile(f,f'{dest}/textures/{os.path.basename(f)}')
for f in glob.glob(f'{tex}/masks/*.png'): shutil.copyfile(f,f'{dest}/painter/layer_masks/{os.path.basename(f)}')
info=json.load(open(f'{bk}/info.json')); cf=os.path.expanduser(f'~/kit/assets/{name}/config.json'); CF=json.load(open(cf)) if os.path.exists(cf) else {}; MOV=CF.get('moving',{})
if 'pivots' in CF: print('Error: "pivots" is ignored here, use "moving" (see GUIDE.md)')
if {k:v['rx'] for k,v in MOV.items()}!=info.get('moving',{}): sys.exit('Error: the "moving" groups in config.json changed since the last bake: run bake, tex and package again')
for k,v in MOV.items():
    ch=[k]
    while ch[-1]:
        q=MOV[ch[-1]].get('parent','')
        if q and q not in MOV or q in ch: sys.exit(f'Error: moving group {k}: parent {q} is unknown or goes in a circle')
        ch.append(q)
rng=np.random.default_rng(4); pal=(rng.random((256,3))*.8+.2); pal[0]=0
from scipy import ndimage as ndi
for k in info['sets']:
    L=lambda n:np.load(f'{bk}/{k}_{n}.npy',mmap_mode='r'); ids=np.asarray(L('ids')); m=ids[...,1]>.5
    ij=ndi.distance_transform_edt(~m,return_distances=False,return_indices=True)
    def sv(a,n): Image.fromarray((np.clip(a[ij[0],ij[1]],0,1)*255+.5).astype(np.uint8)).save(f'{dest}/painter/mesh_maps/{k}_{n}.png',compress_level=3)
    ao=np.asarray(L('ao')); N=np.asarray(L('nrm'))-2; e=np.asarray(L('edge'))-2; P=np.asarray(L('pos'))-10
    sv(np.asarray(L('tnrm')),'normal_base'); sv(ao[...,0],'ambient_occlusion'); sv(np.stack([N[...,0],N[...,2],-N[...,1]],-1)*.5+.5,'world_space_normals'); sv(pal[ids[...,0].round().astype(int)],'id')
    sv(.5+np.clip(np.sqrt(((e-N)**2).sum(-1))/1.1,0,.5)*(ao[...,1]>.6)-.5*np.clip(1-ao[...,1],0,1),'curvature'); lo=P[m].min(0);hi=P[m].max(0); q=(P-lo)/(hi-lo).max(); sv(np.stack([q[...,0],q[...,2],1-q[...,1]],-1),'position')
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(f'{bk}/prep.blend')); sc=bpy.context.scene; tmp=tempfile.mkdtemp()
ms=[o for o in sc.objects if o.type=='MESH']; IMG=os.environ.get('IMG','JPEG'); pieces=[]
for o in ms:
    K=o.name.capitalize(); m=o.data.materials[0]; m.name=f'M_{pre}_{K}'; nt=m.node_tree; nt.nodes.clear(); A=nt.nodes.new; C=nt.links.new; b=A('ShaderNodeBsdfPrincipled'); u=A('ShaderNodeOutputMaterial'); C(b.outputs[0],u.inputs[0])
    def T(n,srgb=False):
        p=f'{tex}/T_{pre}_{K}_{n}.png'
        if not os.path.exists(p): return None
        im=Image.open(p).convert('RGB'); im=im.resize((2048,2048),Image.LANCZOS) if im.width>2048 else im; q=f'{tmp}/T_{pre}_{K}_{n}.jpg'; im.save(q,quality=93,subsampling=0)
        i=A('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.abspath(q)); i.image.colorspace_settings.name='sRGB' if srgb else 'Non-Color'; return i
    opp=f'{tex}/T_{pre}_{K}_Opacity.png'; alpha=os.path.exists(opp)
    if alpha:      # glTF wants the opacity in the alpha channel of the base colour
        fit=lambda im:im.resize((2048,2048),Image.LANCZOS) if im.width>2048 else im
        im=fit(Image.open(f'{tex}/T_{pre}_{K}_BaseColor.png').convert('RGB')); im.putalpha(fit(Image.open(opp).convert('L')).resize(im.size)); q=f'{tmp}/T_{pre}_{K}_BaseColorA.png'; im.save(q)
        i=A('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.abspath(q)); C(i.outputs[0],b.inputs['Base Color']); C(i.outputs[1],b.inputs['Alpha']); m.surface_render_method='BLENDED'; IMG='AUTO'
    else: C(T('BaseColor',1).outputs[0],b.inputs['Base Color'])
    n=A('ShaderNodeNormalMap'); C(T('Normal').outputs[0],n.inputs['Color']); C(n.outputs[0],b.inputs['Normal'])
    s=A('ShaderNodeSeparateColor'); r=T('ORM'); C(r.outputs[0],s.inputs[0]); C(s.outputs[1],b.inputs['Roughness']); C(s.outputs[2],b.inputs['Metallic'])
    ng=bpy.data.node_groups.get('glTF Material Output') or bpy.data.node_groups.new('glTF Material Output','ShaderNodeTree')
    if not ng.interface.items_tree: ng.interface.new_socket('Occlusion',in_out='INPUT',socket_type='NodeSocketFloat')
    g=A('ShaderNodeGroup'); g.node_tree=ng; C(s.outputs[0],g.inputs[0])
    e=T('Emissive',1)
    if e: C(e.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=2
    if MOV:      # one mesh per moving group and texture set
        grp=lambda pn:next((k for k,v in MOV.items() if re.match(v['rx'],pn.split('.')[0])),''); gid=['']+[grp(p) for p in info['parts']]
        pid=np.empty(len(o.data.polygons),np.float32); o.data.attributes['part_id'].data.foreach_get('value',pid); G=np.array([gid[int(round(p))] for p in pid])
        for gk in sorted(set(G)):
            c=o.copy(); c.data=o.data.copy(); sc.collection.objects.link(c); bm=bmesh.new(); bm.from_mesh(c.data); bm.faces.ensure_lookup_table()
            bmesh.ops.delete(bm,geom=[bm.faces[i] for i in np.flatnonzero(G!=gk)],context='FACES'); bm.to_mesh(c.data); bm.free()
            for a in list(c.data.attributes):
                if a.name in('mat_id','part_id','texel'): c.data.attributes.remove(a)
            g=MOV.get(gk,{}); W=Matrix.Translation(g.get('pivot',(0,0,0)))@Euler([math.radians(x) for x in g.get('rot',(0,0,0))]).to_matrix().to_4x4(); c.data.transform(W.inverted()); pieces.append((c,gk,K,W))
    for a in list(o.data.attributes):
        if a.name in('mat_id','part_id','texel'): o.data.attributes.remove(a)
def sel(l):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in l]; bpy.context.view_layer.objects.active=l[0]
if MOV:
    for k in MOV:
        if k not in {p[1] for p in pieces}: sys.exit(f'Error: moving group {k} matches no part')
def moving_lod(i,r):
    "copies of the pieces, reduced to ratio r, placed on their pivots and parented"
    l=[]; first={}
    for c0,gk,K,W in pieces:
        c=c0.copy(); c.data=c0.data.copy(); sc.collection.objects.link(c); c.name='_'.join(x for x in('SM',pre,gk,K if len(ms)>1 or not gk else '',f'LOD{i}') if x); c.data.name=c.name
        if r<1:
            sel([c]); bpy.ops.mesh.customdata_custom_splitnormals_clear(); d=c.modifiers.new('d','DECIMATE'); d.ratio=r; bpy.ops.object.modifier_apply(modifier='d')
            bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38)); w=c.modifiers.new('w','WEIGHTED_NORMAL'); w.keep_sharp=True; w.weight=80; bpy.ops.object.modifier_apply(modifier='w')
        l.append((c,gk,W)); first.setdefault(gk,(c,W))
    for c,gk,W in l:      # other texture sets of a group hang on its first mesh, groups on their parent
        P,q=first[gk]
        if P is c: P,q=first.get(MOV[gk].get('parent',''),(None,Matrix())) if gk else (None,Matrix())
        c.parent=P; c.matrix_basis=q.inverted()@W
    bpy.context.view_layer.update(); return [c for c,_,_ in l]
for i,r in enumerate((1,.5,.25)):
    l=moving_lod(i,r) if MOV else []
    for o in () if MOV else ms:
        c=o.copy(); c.data=o.data.copy(); sc.collection.objects.link(c); c.name=f'SM_{pre}_{o.name.capitalize()}_LOD{i}'
        if r<1: d=c.modifiers.new('d','DECIMATE'); d.ratio=r; bpy.context.view_layer.objects.active=c; bpy.ops.object.modifier_apply(modifier='d')
        l.append(c)
    print('LOD',i,sum(len(c.data.polygons) for c in l)); sel(l)
    bpy.ops.export_scene.fbx(filepath=f'{dest}/SM_{pre}_LOD{i}.fbx',use_selection=True,mesh_smooth_type='OFF',use_tspace=True,path_mode='STRIP',axis_up='Y',axis_forward='-Z')
    if i==0: bpy.ops.export_scene.gltf(filepath=f'{dest}/SM_{pre}.glb',use_selection=True,export_image_format=IMG,export_tangents=True); shutil.copyfile(f'{dest}/SM_{pre}_LOD0.fbx',f'{dest}/painter/SM_{pre}_low.fbx')
    for c in l: bpy.data.objects.remove(c)
shutil.rmtree(tmp)
