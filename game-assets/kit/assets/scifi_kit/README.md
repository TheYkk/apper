# Sci-fi set helpers
Used by control_console, cryo_pod, laser_rifle, mounted_turret and airlock. Needs `../scifi_common.py`.

- Copy the whole `kit/assets` folder to `~/kit/assets` first, then `chmod +x scifi_kit/*.sh`.
- `run.sh <asset> <stage>`: same stages as the main kit, plus see-through glass. `NL=1` skips the CPU lock for quick tests.
- `finish.sh <asset> <btrp> "name:az,el,dist[,x,y,z]" ...`: b bake 4K, t texture, r render to `renders/`, p package. After a new bake always run t and p.
- `check.py <asset>`: reopens the packaged GLB and FBX files and lists meshes, triangles, size and materials.
- Glass: list the set under `see_through` in config.json and call `save_opacity` in texture.py.
