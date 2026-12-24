# Bridges for Godot 4 (version 2)
Tested in Godot 4.5.1, Forward+. Copy this `bridges` folder into the project root, so files land in `res://bridges/`.
`shaders/`, `textures/` and `bridge_lod.gd` are needed by every bridge.
If you installed version 1, delete the old `res://bridges/` folder first.

Use `<name>/<name>.tscn`. It has 3 LODs, collision and the layered materials wired up.
Opening a GLB on its own shows only the plain base textures.

## Placement
- Scale is metres. +X runs along the bridge, Y is up, origin is mid main span (Varda and Millau: mid structure).
- `bridges.json` has lat/lon, compass heading of +X, and what Y = 0 means for each bridge.
- Varda's heading is not confirmed (`null`). Line it up with the rail line on your map.
- Foundations go below Y = 0 so they sink into terrain.
- LOD distances are on the scene root (1500 m and 8000 m by default).

## Materials
Each bridge has editable files in `<name>/materials/*.tres`, all using `shaders/bridge_layers.gdshader`.
Useful settings: `tint`, `edge_width`, `edge_amount`, `rust_amount`, `leak_amount`, `dirt_amount`, `lichen_amount`, `tide_top` (waterline height in metres), `repaint_patches`.
The shader reads shadow, rain and edge data baked into the mesh, so keep UV2, CUSTOM0 and vertex colour.

## Extras
- Tower Bridge: rotate `bascule_px` by -Z and `bascule_nx` by +Z to open it (70 degrees tested), in LOD0, 1 and 2. Collision stays closed.
- Night: the `lamp` and `beacon` materials are emissive.

## Credits
- Texture scans: Poly Haven, CC0.
- Placement data: (c) OpenStreetMap contributors, ODbL (https://www.openstreetmap.org/copyright). Varda: Wikipedia coordinates.
