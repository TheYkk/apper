import os,glob,shutil
H=os.path.expanduser('~/halisaha/')
for d in sorted(glob.glob(H+'out/*/')):
    n=os.path.basename(d[:-1]); shutil.copy(H+'halisaha_model.gd',d)
    t='[gd_scene load_steps=5 format=3]\n\n[ext_resource type="Script" path="halisaha_model.gd" id="s"]\n'+''.join(f'[ext_resource type="PackedScene" path="{n}_LOD{i}.glb" id="{i}"]\n' for i in range(3))
    t+=f'\n[node name="{n}" type="Node3D"]\nscript = ExtResource("s")\n'+''.join(f'\n[node name="LOD{i}" parent="." instance=ExtResource("{i}")]\n' for i in range(3)); open(d+n+'.tscn','w').write(t)
