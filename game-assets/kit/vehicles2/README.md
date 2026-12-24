# vehicles2: large vehicles with moving parts

Used by sports_car, police_car, semi_truck, battle_tank, helicopter. Works on top of the shared kit (prep.py, render.py, package.py, texkit.py) and `glass/propkit.py`.

## Setup
1. Follow the main SETUP.md, with the kit in `~/kit`. `~/veh/common.part` must exist (copied from `kit/vehicles/`), and `~/kit/propkit.py` (copied from `kit/glass/`).
2. Run `python mk.py` in this folder. It builds `mprep.py` and `mrender.py` from the shared scripts. Run it again after every kit update.

## One asset
Folder `kit/assets/<name>/`: `shape.py` (surfaces and outlines), `gen.py` (writes the Sculta file, OBJ surfaces and config.json), `texture.py` (all texture sets), `views.txt` (final renders).

    ./go.sh <name> -38,12,9,0,0,1.2 ...   rebuild the model, flat colour look sheet (az,el,metres,x,y,z,lens)
    ./tris.py <name>                      heaviest parts
    ./m.sh <name> bake 1024 ; ./m.sh <name> tex [sets]
    ./sheet.sh <name> 800 10 "-38,11,3.5" ...   test renders in one sheet (distance in model radii)
    ./m.sh <name> final                   4K bake, textures, renders, package. Prints FINAL_DONE
    ./check.sh <name>                     UV overlap, pivots and file counts of the package

`POSE="DoorR:z:-60;DoorS:t:0,1.4,0"` turns or slides moving groups in a render. `HIDE=regex` hides parts in a look sheet.

## Files
- `genlib.py`: Shell (smooth car body cut into panels), lofts, tyres, wheels, seats, coils, doors, repeated parts with `inst`.
- `vlib.py`: car paint, carbon, mesh, cloth, stitching, rivets, screens, glass, tyre lettering, road film. Text that would run off its canvas shrinks by itself.
- `macros.part`: extra Sculta helpers.

## Good to know
- Config `"stack":{"w_":1}` gives all copies of a repeated part the same UV space. Dirt that depends on direction does not work on those parts.
- Steering wheels: `rot(0,0,180) | rot(-angle,0,0)` faces the driver. A plain positive angle leans the wrong way.
- Text on flat surfaces that the driver reads needs up = (0,-1,0), and the first label at +X.
- Part ids in prep.blend start at 1.
- One final takes about 35 to 45 minutes on 4 free cores.
