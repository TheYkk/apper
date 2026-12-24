# check.py <asset>: reopen the packaged GLB and FBX files and list what is inside
import bpy,sys,glob,os
D='/mnt/project-files/assets/'+sys.argv[1]
for f in sorted(glob.glob(D+'/**/*.glb',recursive=True)+glob.glob(D+'/**/*.fbx',recursive=True)):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    (bpy.ops.import_scene.gltf if f.endswith('glb') else bpy.ops.import_scene.fbx)(filepath=f)
    ms=[o for o in bpy.context.scene.objects if o.type=='MESH']
    tri=sum(len(p.vertices)-2 for o in ms for p in o.data.polygons)
    im=[i for i in bpy.data.images if i.size[0]]; pts=[o.matrix_world@v.co for o in ms for v in o.data.vertices]
    dim=[round(max(p[i] for p in pts)-min(p[i] for p in pts),2) for i in range(3)]
    print('CHK',os.path.relpath(f,D),f'{os.path.getsize(f)/1e6:.1f}MB',len(ms),'meshes',tri,'tris',dim,'uv',all(o.data.uv_layers for o in ms),'mats',sorted({m.name for o in ms for m in o.data.materials if m}),'imgs',len(im),flush=True)
