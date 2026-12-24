# Weapon helpers (revolver, pump_shotgun, crossbow, war_hammer, katana)
- `sg.py`: writes Sculta source from Python (splines, lofts, sweeps).
- `wtex.py`: layered materials (blued and case hardened steel, wood, leather, rope, engraving, fitted decals).
- `prep_split.py`: the kit's prep.py plus one step: any UV island that overlaps itself is cut in half until clean. Use with `"pack":"compact"` in config.json.
- `uvcheck.py asset`: lists double-covered UV area per part. Run it after each bake.
- `refinal.sh asset`: 4K bake, textures, package and LODs in the right order. It calls `~/kit/prep_new.py`, which is this folder's `prep_split.py`.
- `ws.sh`, `wrender.py`: renders on slate. `cu.py`: clay closeups.
Copy these into a local `~/kit/` next to texkit.py before running.

## Added with longsword, battle_axe, longbow, pistol, assault_rifle
- `wx.py`: more layered materials and marks (gilding, enamel, gems, wire wrap, stitches, strips, polymer, stipple, G10, lenses, stamped marks, stars, ink text).
- `clay.sh`, `it.sh`, `tris.py`: model, clay closeups, quick 1K test bake and textures, triangle counts. Do not run `it.sh` on an asset whose 4K files are done, it overwrites them.
- `retex.sh asset`: textures and package again from the existing 4K bake. `sheet.sh`: quick contact sheet. `final4.sh asset hero v1 v2 v3`: the four final renders.
- These sets use the kit `prep.py` with `"split":true`, not `prep_split.py`.

## Added with dagger, halberd, magic_staff, flintlock_pistol, sniper_rifle
- `wy.py`: more Sculta geometry helpers (lofts along X or Z, tapered tubes, flat straps, raised bands, helixes, tassels). Each asset folder also has its own copy.
- `go.sh asset "hero" v1 v2 ...`: model, quick bake, textures and contact sheet. `NOBAKE=1` redoes only the textures.
- `fin.sh asset`: the whole 4K run (bake, textures, package, LODs, UV audit), one asset at a time. Wait for FINISHED, then check that no error is printed above it. `SKIPBAKE=1` redoes textures and package.
- Two 4K texture sets need about 12 GB together. Do not run previews next to them, or one gets killed and the GLB is not written.
- `magic_staff/wrender.py` also shows glowing (emissive) maps.
- Sculta: close hollow revolve profiles by repeating the first point. Resample bent straps to equal lengths before a sweep, or it fails with "too short for the miter joints".
- `scroll()`: keep the first border value away from .5, or the whole outside fills solid.
