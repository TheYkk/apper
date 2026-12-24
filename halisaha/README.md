# Halı saha pack: 10 designs

Units are metres at real-world scale, Y up. The origin is the pitch centre at ground level.

| File | Contents |
|---|---|
| `*.tscn` | Ready scene. Use this one |
| `*_LOD0.glb` | Full detail, 4K painted textures, collision boxes, floodlight markers |
| `*_LOD1.glb` | Medium detail, 2K painted textures |
| `*_LOD2.glb` | Far view, 1K painted colour texture only |

## Textures
- `painted_ground` and `painted_build` materials use textures painted for that one model: edge wear, corner dirt, rain streaks, rust, cracks, stains and tyre marks, over scanned base materials. Each has albedo, normal and ORM maps.
- Posts, rails and other thin parts use a small worn-paint tile per colour. Turf, nets and plants also use tiling textures; turf lines, stripes and wear are in the vertex colours.
- Most base scans are from Poly Haven (CC0). Turf, sand, ribbed metal, membrane, signs, murals and foliage were made for this pack.

## Godot
Tested in Godot 4.5.1 with the Compatibility renderer. Forward+ was not tested.

1. Copy the design folders you want into your project. Each one works on its own, at any path.
2. Wait for the import. A full-detail model can take about a minute.
3. Drag the `.tscn` scene into your world, not the GLB.

The scene (script `halisaha_model.gd`) does three things:
- **Detail levels:** switches at 250 m and 900 m. Change the distances in the inspector.
- **Nets and fences:** Godot makes them cast solid shadows, which darkens the pitch. The script fixes that. If you use a GLB directly, set its net materials to Transparency: Alpha.
- **Night:** tick `night` to turn the floodlights on. `max_lights` limits how many real lights are used.

**Collision:** simple boxes around the main volumes, in LOD0. In `02` they cover the building but not the rooftop fence. The ground slabs have no collision, so your terrain needs to provide it.

**Camera:** use a near plane of 0.5 m or more. With 0.05 m, thin layers flicker from far away in the Compatibility renderer.

**Updating from an older version:** delete the old folder first. Godot keeps the old extracted textures otherwise, and they won't match.

**Placement:** `10_yayla_terasi` is a hillside block with 9.5 m deep sides, so sink it into a slope. The others need flat ground.

Business names on the signs are made up.
