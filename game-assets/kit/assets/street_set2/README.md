# street_set2
Helpers for traffic_cone, manhole_cover, trash_can, streetlight, bus_stop. Needs `../street_common/` and `../../glass/`.

Expected folders: kit in `~/kit`, outputs in `~/out/<asset>`, Python with bpy in `~/work/venv`.

| File | Use |
|---|---|
| `g.sh <asset>` | gen.py, Sculta, clay render |
| `b2.sh <asset> [1024 or 4096]` | UVs and bakes. 4096 reuses the 1024 UVs, so do not rebake 1024 while a final runs |
| `t2.sh <asset> [--masks]` | textures. `SETS=road` limits it to one set, `FIN=1` uses the 4K bake |
| `s2.sh <asset> width spp "az,el,dist[,x,y,z[,lens]]"...` | test renders into `~/out/<asset>/s.png`. `ASP` is height / width |
| `fin.sh` / `q.sh` | 4K bake, textures, package, LODs, renders, UV audit. q.sh runs one at a time |
| `gen2.py` | gen helpers; `glyph(c,h,depth)` makes clean raised letters from a real font |

`prep3.py` adds to street_common/prep2.py:
- `"split":true` cuts UV islands that overlap themselves
- `ao_hide` parts (default glass) cast no baked shadow
- `drop` {part regex: [x,y,z,min dot]} removes faces nobody can see
- long faces are tested at many points before they are removed as hidden, so no black wedges
- parts whose faces are all hidden are deleted, because an empty object crashes the render

Extra Poly Haven textures: asphalt_02, weathered_planks, gravel_concrete_03.
