# street_common: helpers for the street and industrial props

Used by oil_drum, gas_cylinder, mailbox, traffic_light and water_pump. Copy next to the asset folders in your local kit.

- `gencommon.py`: Sculta writers (tubes, revolved profiles, bolts, screws, dents, ribs).
- `streettex.py`: `STex`, a texkit `Tex` with extra paint layers: `enamel` (many-coat chipping), `bleed` (rust from a point), `streaks`, `rubs`, `oilfilm`, `edgewear`, `cyl` (decal wrapped on a pipe). `Art.text` shrinks text so it never crops.
- `prep2.py`: kit `prep.py` with a compact pass that cuts sprawling UV islands, and AABB packing. Packs in seconds. Config extras: `cut_az`, `cut_z`. `REUSE=<bk folder>` keeps the UVs of an earlier bake.
- `uvcheck.py <prep.blend>`: reports UV overlap. `uvdraw.py`: draws the layout.

Order: `run.sh <a> model`, `pbake.sh <a>` (1024), `ptex.sh <a>`, `run.sh <a> shot ...`, `uvcheck.py`, then `final.sh <a>` (4096) and `ship.sh <a> "hero:az,el,dist" ...`.
Set `SKIPBAKE=1` for `final.sh` when only the texture recipe changed.
