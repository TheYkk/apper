# fence_common
Helpers for chain_link_fence, iron_gate, wooden_crate, pipe_section, air_vent. Needs `../road_common/`, `../street_common/`, `../street_set2/`, `../scifi_kit2/audit.py`, `../../glass/`.
Uses the shared `../../prep.py` and `../../package.py`, so the `"moving"` block in config.json works.

| File | Use |
|---|---|
| `g.sh <asset> size "az,el,dist,x,y,z"...` | gen.py, Sculta, triangle count, clay close-ups in `~/out/<asset>/cl.png` |
| `t1.sh <asset> <bake size, 0 = keep> width spp views...` | test loop: bake, textures, renders in `~/out/<asset>/s.png` |
| `fin.sh <asset> <hero aspect> "<hero>" "<close>"...` | 4K bake, textures, package, renders, UV and pivot checks. Waits its turn |
| `fc.py` | gen helpers (on top of gen3.py) |
| `fencetex.py` | `wood` (rings, knots, end grain per board), `nail_stains`, `gild`, `fbmc` (noise in own coordinates) |
| `prep4.py` | shared prep.py plus `"smooth"` and `"grid"` for thin wires |

Tips
- `with moved(rot, pivot):` turns every part written inside, also `inst`. Model doors and lids closed, then open them with it. Paint them closed too: undo the turn on `t.P`/`t.N` in texture.py.
- Square frames: `frame4` (four mitred bars). One ring with a big empty middle halves the UV fill, because islands are packed by their boxes.
- Wires with 5 sides: `"smooth":{"^wire":80}`. Zigzag wires: also `"grid"`, which took the fence from 13% to 40% UV fill.
- `plank` is a loft with wavy edges; `notch` breaks its far end.
- Repeats: the fence repeats every 2.40 m and the pipe every 2.00 m along X. Hide EndPost, Elbow and JointBolts where the next piece does not need them.
