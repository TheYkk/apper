# Landmark pack

54 landmarks (30 in Turkey, 24 around the world) for Godot 4. One unit is one metre.

## Use it

1. Copy the `landmarks` folder into your project root, so the path is `res://landmarks/`.
2. Add a `Landmark` node and set `id` to a folder name, for example `anitkabir`. It switches between the three detail levels by distance.

You can also drop any `.glb` straight into a scene. Keep each `.glb` next to its `.jpg` files, because it links to them.

## What is in each folder

| File | Texture size | Use |
|---|---|---|
| `<id>.glb` | 4096 | close |
| `<id>_lod1.glb` | 2048 | medium |
| `<id>_lod2.glb` | 1024 | far |

Each model has its own albedo, normal and ORM (occlusion, roughness, metallic) textures.

## Placement

- The origin is at ground level. The front of the building faces +Z in Godot.
- Foundations continue 2 to 16 m below ground so slopes leave no gap.
- `manifest.json` lists latitude, longitude, heading, height, footprint and triangle counts.
- `lat` and `lon` are where the model origin goes. `heading` is the compass direction the front faces.
- `godot_rotation_y` is the same heading as a Y rotation in degrees, for a map where north is -Z and east is +X.
- `heading_source` says how the heading was found. Check the ones marked `assumed` or `side assumed` (Maiden's Tower, Istanbul Airport Control Tower, Space Needle) against your map.

## Sources

- Base materials: Poly Haven (CC0). The wear, dirt and stain layers were generated for each model.
- Positions and headings: © OpenStreetMap contributors (ODbL). Credit OpenStreetMap in the game.
- Shapes follow published dimensions, and photos or drawings of all 30 Turkish landmarks and all 24 world landmarks. Istanbul Sapphire, Ulu Cami and the airport tower were checked against drawings or a design image. Some photos show the building only from far away or only in part (for example Süleymaniye Mosque, Empire State Building, Marina Bay Sands), so small details there are less certain. They are not scans or survey drawings.
- Some modern buildings may need permission before you use their likeness in a commercial game.
