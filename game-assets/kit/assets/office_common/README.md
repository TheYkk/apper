# office_common
Stage scripts for desktop_computer, laptop, oil_lantern, neon_sign and office_chair. Copy the kit to `~/kit` first (see kit/SETUP.md).

`run.sh <asset> model | clay | bake SIZE | tex [--masks] | shot W SAMPLES "az,el,dist[,x,y,z[,lens]]"... | package`

- `SETS=<regex>` textures only some sets, `PAR=n` sets how many run at once.
- `shot` reads `ASP` (height/width), `KEY`, `ENV` (light levels), `GLOW` (emission), `FIT`. Low KEY and ENV suit lit props.
- Never run `tex` while a bake for the same asset is still writing.

`prep.py` is the main one plus config `max_strip` (metres): long thin UV strips are cut to that length.
Compact packing can fill the sheet badly on long parts. Compare `"pack":""` with `"pack":"compact"` at 1024:
the desktop input sheet went from .23 to .53, the neon panel from .13 to .54 after cutting.

Moving parts are in each config.json under `moving`. The laptop lid is modelled open and uses `rot`, so rotation 0 is closed.
