# Weapon helpers (revolver, pump_shotgun, crossbow, war_hammer, katana)
- `sg.py`: writes Sculta source from Python (splines, lofts, sweeps).
- `wtex.py`: layered materials (blued and case hardened steel, wood, leather, rope, engraving, fitted decals).
- `prep_split.py`: the kit's prep.py plus one step: any UV island that overlaps itself is cut in half until clean. Use with `"pack":"compact"` in config.json.
- `uvcheck.py asset`: lists double-covered UV area per part. Run it after each bake.
- `refinal.sh asset`: 4K bake, textures, package and LODs in the right order. It calls `~/kit/prep_new.py`, which is this folder's `prep_split.py`.
- `ws.sh`, `wrender.py`: renders on slate. `cu.py`: clay closeups.
Copy these into a local `~/kit/` next to texkit.py before running.
