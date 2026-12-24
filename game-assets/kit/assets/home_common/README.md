# Home and office set helpers
Used by refrigerator, microwave, television, printer and water_cooler. Set up the main kit and `kit/glass` first (see their notes), then:

    cp -r /mnt/project-files/kit/assets/home_common/stages ~/kit/home; chmod +x ~/kit/home/*.sh

- `hg.py`: writes Sculta source from Python (`gen.py` in each asset). Rounded slabs (`pillow`), plates, frames, bent pipe, cords, plug, and one part per screw so each gets its own recess and rust run.
- `homewear.py`: shared ageing passes on top of propkit (enamel, chrome, yellowed ABS, rust under fasteners, splashes, prints, rating plates, warning labels).
- `stages/run.sh` and `stages/final.sh`: same stages as `glass/`, but with `split` and `pack` UV options from the main prep.py, more than 64 materials, and `pivots`.
- `pivots` in config.json sets the origin of a movable set. The refrigerator door has its origin on the hinge: turn it -108 degrees about the vertical axis to close it.
- `SWING="door,.338,-.300,0,-108"` turns that set for a render. A door modelled open is textured in its closed frame (see refrigerator/texture.py).
