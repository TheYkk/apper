"""lods.py Prefix bk dest : LOD1/LOD2 FBX with rebuilt normals"""
import bpy,sys,os,math
pre,bk,dest=sys.argv[1:4]; bpy.ops.wm.open_mainfile(filepath=os.path.abspath(f'{bk}/prep.blend')); sc=bpy.context.scene; ms=[o for o in sc.objects if o.type=='MESH']
import json; from mathutils import Matrix,Vector; PV=json.load(open(sys.argv[4])).get('pivots',{})
for o in ms:
    if o.name in PV: o.data.transform(Matrix.Translation(-Vector(PV[o.name]))); o.location=PV[o.name]
bpy.context.view_layer.update()
for i,r in((1,.5),(2,.25)):
    l=[]
    for o in ms:
        o.data.materials[0].name=f'M_{pre}_{o.name.capitalize()}'
        c=o.copy(); c.data=o.data.copy(); sc.collection.objects.link(c); c.name=f'SM_{pre}_{o.name.capitalize()}_LOD{i}'
        for a in list(c.data.attributes):
            if a.name in('mat_id','part_id','texel'): c.data.attributes.remove(a)
        bpy.ops.object.select_all(action='DESELECT'); c.select_set(True); bpy.context.view_layer.objects.active=c
        bpy.ops.mesh.customdata_custom_splitnormals_clear()
        d=c.modifiers.new('d','DECIMATE'); d.ratio=r; bpy.ops.object.modifier_apply(modifier='d')
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38)); w=c.modifiers.new('w','WEIGHTED_NORMAL'); w.keep_sharp=True; w.weight=80; bpy.ops.object.modifier_apply(modifier='w'); l.append(c)
    bpy.ops.object.select_all(action='DESELECT'); [c.select_set(True) for c in l]; bpy.context.view_layer.objects.active=l[0]
    bpy.ops.export_scene.fbx(filepath=f'{dest}/SM_{pre}_LOD{i}.fbx',use_selection=True,mesh_smooth_type='OFF',use_tspace=True,path_mode='STRIP',axis_up='Y',axis_forward='-Z'); print('LOD',i,sum(len(c.data.polygons) for c in l))
    for c in l: bpy.data.objects.remove(c)
