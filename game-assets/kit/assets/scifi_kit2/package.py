"""package.py name Prefix bk tex dest : GLB (2K maps), FBX LOD0-2, 4K maps, Painter mesh maps.
config.json "moving": {"Trigger":{"rx":"^trigger","pivot":[x,y,z],"parent":""}, ...} (metres, first match wins) exports those parts as their own meshes,
with the origin on the pivot and parented in order, sharing the texture set of the part."""
import bpy,sys,os,shutil,json,glob,re,math,tempfile
import numpy as np
from PIL import Image
from mathutils import Matrix,Vector
name,pre,bk,tex,dest=sys.argv[1:6]; Image.MAX_IMAGE_PIXELS=None; cfg=json.load(open(os.path.expanduser(f'~/kit/assets/{name}/config.json'))); MOV=cfg.get('moving',{})
for d in('textures','painter/mesh_maps','painter/layer_masks'): os.makedirs(f'{dest}/{d}',exist_ok=True)
for f in glob.glob(f'{tex}/T_*.png'): shutil.copyfile(f,f'{dest}/textures/{os.path.basename(f)}')
for f in glob.glob(f'{tex}/masks/*.png'): shutil.copyfile(f,f'{dest}/painter/layer_masks/{os.path.basename(f)}')
info=json.load(open(f'{bk}/info.json')); rng=np.random.default_rng(4); pal=(rng.random((64,3))*.8+.2); pal[0]=0
from scipy import ndimage as ndi
def maps(k):
    L=lambda n:np.load(f'{bk}/{k}_{n}.npy',mmap_mode='r'); ids=np.asarray(L('ids')); m=ids[...,1]>.5
    ij=ndi.distance_transform_edt(~m,return_distances=False,return_indices=True)
    def sv(a,n): Image.fromarray((np.clip(a[ij[0],ij[1]],0,1)*255+.5).astype(np.uint8)).save(f'{dest}/painter/mesh_maps/{k}_{n}.png',compress_level=3)
    ao=np.asarray(L('ao')); N=np.asarray(L('nrm'))-2; e=np.asarray(L('edge'))-2; P=np.asarray(L('pos'))-10
    sv(np.asarray(L('tnrm')),'normal_base'); sv(ao[...,0],'ambient_occlusion'); sv(np.stack([N[...,0],N[...,2],-N[...,1]],-1)*.5+.5,'world_space_normals'); sv(pal[ids[...,0].round().astype(int)],'id')
    sv(.5+np.clip(np.sqrt(((e-N)**2).sum(-1))/1.1,0,.5)*(ao[...,1]>.6)-.5*np.clip(1-ao[...,1],0,1),'curvature'); lo=P[m].min(0);hi=P[m].max(0); q=(P-lo)/(hi-lo).max(); sv(np.stack([q[...,0],q[...,2],1-q[...,1]],-1),'position')
for k in info['sets']: maps(k)
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(f'{bk}/prep.blend')); sc=bpy.context.scene; tmp=tempfile.mkdtemp(); parts=info['parts']
grp=lambda pn:next((k for k,v in MOV.items() if re.match(v['rx'],pn)),'')
gid=[None]+[grp(p.split('.')[0]) for p in parts]; ms=[o for o in sc.objects if o.type=='MESH']; pieces=[]
for o in ms:
    K=o.name.capitalize(); m=o.data.materials[0]; m.name=f'M_{pre}_{K}'; nt=m.node_tree; nt.nodes.clear(); A=nt.nodes.new; C=nt.links.new; b=A('ShaderNodeBsdfPrincipled'); u=A('ShaderNodeOutputMaterial'); C(b.outputs[0],u.inputs[0])
    def T(n,srgb=False):
        p=f'{tex}/T_{pre}_{K}_{n}.png'
        if not os.path.exists(p): return None
        im=Image.open(p).convert('RGB'); im=im.resize((2048,2048),Image.LANCZOS) if im.width>2048 else im; q=f'{tmp}/T_{pre}_{K}_{n}.jpg'; im.save(q,quality=93,subsampling=0)
        i=A('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.abspath(q)); i.image.colorspace_settings.name='sRGB' if srgb else 'Non-Color'; return i
    opp=f'{tex}/T_{pre}_{K}_Opacity.png'
    if os.path.exists(opp):
        im=Image.open(f'{tex}/T_{pre}_{K}_BaseColor.png').convert('RGB'); al=Image.open(opp).convert('L'); im.putalpha(al); im=im.resize((2048,2048),Image.LANCZOS) if im.width>2048 else im; q=f'{tmp}/T_{pre}_{K}_BaseColorA.png'; im.save(q)
        i=A('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.abspath(q)); C(i.outputs[0],b.inputs['Base Color']); C(i.outputs[1],b.inputs['Alpha']); m.surface_render_method='BLENDED'
    else: C(T('BaseColor',1).outputs[0],b.inputs['Base Color'])
    n=A('ShaderNodeNormalMap'); C(T('Normal').outputs[0],n.inputs['Color']); C(n.outputs[0],b.inputs['Normal'])
    s=A('ShaderNodeSeparateColor'); r=T('ORM'); C(r.outputs[0],s.inputs[0]); C(s.outputs[1],b.inputs['Roughness']); C(s.outputs[2],b.inputs['Metallic'])
    ng=bpy.data.node_groups.get('glTF Material Output') or bpy.data.node_groups.new('glTF Material Output','ShaderNodeTree')
    if not ng.interface.items_tree: ng.interface.new_socket('Occlusion',in_out='INPUT',socket_type='NodeSocketFloat')
    g=A('ShaderNodeGroup'); g.node_tree=ng; C(s.outputs[0],g.inputs[0])
    e=T('Emissive',1)
    if e: C(e.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=2
    me=o.data; pid=np.empty(len(me.polygons),np.float32); me.attributes['part_id'].data.foreach_get('value',pid); pid=pid.round().astype(int); G=np.array([gid[p] for p in pid])
    for gk in sorted(set(G)):            # one mesh per moving group and texture set
        c=o.copy(); c.data=me.copy(); sc.collection.objects.link(c)
        if len(set(G))>1:
            c.data.polygons.foreach_set('select',G!=gk); c.data.edges.foreach_set('select',[False]*len(c.data.edges)); c.data.vertices.foreach_set('select',[False]*len(c.data.vertices)); c.data.polygons.foreach_set('select',G!=gk)
            bpy.ops.object.select_all(action='DESELECT'); c.select_set(True); bpy.context.view_layer.objects.active=c; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_mode(type='FACE'); bpy.ops.object.mode_set(mode='OBJECT'); c.data.polygons.foreach_set('select',G!=gk); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.delete(type='FACE'); bpy.ops.object.mode_set(mode='OBJECT')
        for a in list(c.data.attributes):
            if a.name in('mat_id','part_id','texel'): c.data.attributes.remove(a)
        pv=Vector(MOV[gk].get('pivot',(0,0,0))) if gk else Vector((0,0,0)); c.data.transform(Matrix.Translation(-pv)); c.location=pv
        pieces.append((c,gk,K,pv))
for o in ms: bpy.data.objects.remove(o)
nsets=len(info['sets']); first={}
for c,gk,K,pv in pieces: first.setdefault(gk,c)
def sel(l):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in l]; bpy.context.view_layer.objects.active=l[0]
for i,r in enumerate((1,.5,.25)):
    l=[];f1={}
    for c0,gk,K,pv in pieces:
        c=c0.copy(); c.data=c0.data.copy(); sc.collection.objects.link(c); c.name=f'SM_{pre}_'+(gk+'_' if gk else '')+(K if nsets>1 or not gk else '')+('_' if (nsets>1 or not gk) else '')+f'LOD{i}'; c.data.name=c.name
        if r<1:
            sel([c]); bpy.ops.mesh.customdata_custom_splitnormals_clear(); d=c.modifiers.new('d','DECIMATE'); d.ratio=r; bpy.ops.object.modifier_apply(modifier='d')
            bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38)); w=c.modifiers.new('w','WEIGHTED_NORMAL'); w.keep_sharp=True; w.weight=80; bpy.ops.object.modifier_apply(modifier='w')
        l.append((c,gk,pv)); f1.setdefault(gk,(c,pv))
    for c,gk,pv in l:                    # hierarchy: extra sets of a group hang on its first mesh, groups on their parent
        P=f1[gk][0] if f1[gk][0] is not c else (f1.get(MOV[gk].get('parent',''),(None,))[0] if gk else None)
        if P is not None and P is not c: c.parent=P; q=f1[gk][1] if f1[gk][0] is not c else f1[MOV[gk].get('parent','')][1]; c.location=pv-q
    bpy.context.view_layer.update(); L=[c for c,_,_ in l]; print('LOD',i,sum(len(c.data.polygons) for c in L),'meshes',len(L)); sel(L)
    bpy.ops.export_scene.fbx(filepath=f'{dest}/SM_{pre}_LOD{i}.fbx',use_selection=True,mesh_smooth_type='OFF',use_tspace=True,path_mode='STRIP',axis_up='Y',axis_forward='-Z')
    if i==0: bpy.ops.export_scene.gltf(filepath=f'{dest}/SM_{pre}.glb',use_selection=True,export_image_format='AUTO',export_tangents=True); shutil.copyfile(f'{dest}/SM_{pre}_LOD0.fbx',f'{dest}/painter/SM_{pre}_low.fbx')
    for c in L: bpy.data.objects.remove(c)
shutil.rmtree(tmp)
