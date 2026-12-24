# Vehicle kit add-on

Used by forklift, motorcycle, offroad_buggy, tractor and pickup_truck. It adds to the main kit and changes none of its files.

## Set up
1. Make a local kit copy as SETUP.md says (`~/kit`).
2. `cp /mnt/project-files/kit/vehicles/*.{py,sh} ~/kit/ && chmod +x ~/kit/*.sh`
3. `mkdir -p ~/veh && cp /mnt/project-files/kit/vehicles/helpers/* ~/veh/`

## What is here
- `vprep.py`: prep.py plus UV stacking of repeated parts (config keys `stack_any`, `stack_n`, `unique`) and `uvsplit.py`, which cuts ring and star shaped UV islands. Fill is usually 0.45 to 0.75.
- `gprep.py`, `grun.sh`, `gfree.sh`, `gfinal.sh`: the same with see-through glass (a set named `glass`, listed first). They need `kit/glass/`.
- `vrun.sh`: run.sh with vprep. `vfree.sh` is the same without the CPU lock.
- `final.sh <asset>`: 4K bake, textures, the renders in `views.txt`, package.
- `helpers/common.part`: Sculta profile, rod, bolt and nut macros. `gen.py`: curved sheet panels.
- `helpers/vehlib.py`: vehicle materials, tyre lettering, mud, rust, dials, stencils, warning labels.
- `helpers/fixset.sh <asset> <set> <view>...`: redo one texture set, its renders and the package.

## Workflow
`assets/<a>/build.sh`, then `vfree.sh <a> bake 1024`, `vfree.sh <a> tex`, `vfree.sh <a> shot 1000 20 "az,el,dist,x,y,z,lens"`, then `final.sh <a>` (`gfinal.sh` for the pickup).
Car body panels: build one curved side surface, then intersect it with each panel outline (see `pickup_truck/gen.py`).
