# Sci-fi set 2 helpers
Used by plasma_pistol, railgun, robot_arm, holo_display and teleporter_pad. Built on `../scifi_kit/` and `../scifi_common.py`; same `run.sh` and `finish.sh` commands.

- `prelude_mm.sculta`, `prelude_m.sculta`: modelling macros (slabs, chamfers, bolts, hoses). They are already pasted at the top of each asset's `.sculta`; paste them into a new one.
- `finish.sh` does not rebuild the mesh. After editing a `.sculta`, run `run.sh <asset> model` first, then `finish.sh <asset> btrp ...`.

## Moving parts
In config.json:
`"moving":{"Name":{"rx":"^part_regex","pivot":[x,y,z],"parent":"Other"}}`
- `package.py` exports each group as its own mesh, with its origin on the pivot and parented to `parent`.
- `prep.py` removes hidden faces only inside a group, so nothing is missing when a part moves. Parts that are completely hidden are dropped and printed as `HIDDEN PART REMOVED`. If such a part must stay, give it its own group.

## Holograms and light beams
- List the set under `see_through`. Such sets do not darken the parts around them in the bakes.
- `render.py` uses the opacity map directly when a set has both Opacity and Emissive. The glass shading in `scifi_kit/render.py` makes back faces look solid.
- `audit.py <glb>`: checks UV overlap between separate meshes that share a texture (`../../uvaudit.py` checks inside each mesh), and prints pivots and parents.
