# road_common
Helpers for road_sign, power_pole, concrete_barrier, shipping_container, valve_wheel. Needs `../street_common/`, `../street_set2/`, `../../glass/`, `../../glyphs.py`.
Build order and commands are the ones in street_set2/README.md (g.sh, b2.sh, t2.sh, s2.sh, fin.sh).

- `gen3.py` (on top of gen2.py): `fb` noise for dents and broken edges, `xrev` lathe along X, `uni`/`bx` for many small boxes in one part, `text` raised words, `grass`, `leaf`, `chain` real links along a path, `padlock`, `blob_loops` broken slab outline. `cat` is resampled evenly, so sweeps no longer fail with "segment too short".
- `roadtex.py` (on top of streettex.py): `metals`, `galv` (zinc spangle), `zinc_wear`, `soil`, `grass`, `leaves`, `moss`, `lichen`, `cracks`, `droppings`, `badge` stickers, `finish`.
- `tris.py <asset>`: heaviest parts.

Tips
- Hollow boxes (container): outer and inner skin are two copies of the same sheet; `drop` in config.json removes the unseen side of each, so the inside gets its own, coarser texture set.
- A door modelled closed and then swung open: undo the rotation on `t.P`/`t.N` in texture.py so decals and streaks are painted in closed position (see doorright).
- Extra Poly Haven scans: brown_mud_leaves_01, concrete_wall_008, gravel_concrete_03, weathered_planks. Fonts from ../../glass/fonts2.
