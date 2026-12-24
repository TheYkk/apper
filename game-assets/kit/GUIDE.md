# Asset kit: Sculta -> Blender -> layered texturing

Quality bar set by the owner: "TON OF DETAILS IS MUST", and never just drop a texture on a model. Texturing must look like an artist's
Substance Painter pass: material-specific base, relief, decals, edge wear, scratches, rust/age, grime in crevices, leaks, dust.
Reference asset: `~/kit/assets/generator/` (read `generator.sculta`, `config.json`, `texture.py`) and `~/out/generator/sheet.png` (look at it).

Files per asset `<a>` (snake_case) in `~/kit/assets/<a>/`: `<a>.sculta`, `config.json`, `texture.py`.
Output prefix is CamelCase of the name: walkie_talkie -> WalkieTalkie; textures are saved as `<Prefix>_<Set capitalised>`.

Commands (they share a CPU lock, so a call may wait; use timeout 600000):
- `~/kit/run.sh <a> model` evaluates Sculta (seconds). Errors are printed. No output but base.glb/base.png = OK.
- `~/kit/run.sh <a> clay` 4-view material-id sheet `~/out/<a>/clay.png`. LOOK at it; fix floating, intersecting, misplaced parts.
- `~/kit/run.sh <a> bake 1024` UV + mask bakes. Iterate at 1024 only. Final once at 4096.
- `~/kit/run.sh <a> tex` runs texture.py for every set.
- `~/kit/run.sh <a> shot 800 16 "-35,18,4.4" "40,10,2.2,x,y,z"` renders r_0.png, r_1.png (azimuth from front -Y, elevation, distance in radii, optional target).
- Final: `bake 4096`, `tex --masks`, hero `shot 1600 48 "<view>"`, then `package`.

Sculta rules: metres, Z up, front faces -Y, stands on z=0. Quote axes: `axis="x"`, `mirror("x")` (comprehension variables shadow bare names).
`_name` = helper that is not exported. `inst(proto, at=[...], rot=[...])` for repeated fasteners (ALWAYS pass a unique name="..." per inst() call: two unnamed calls on one prototype silently overwrite each other).
`mat("key", metallic=1)` sets the material key that texture.py selects with `t.mat('key')`; part names are selected with `t.part('regex')` (re.match).
Round big edges in geometry with `bevel`; small edges get rounded automatically in the normal bake. Overlapping closed parts are fine: hidden faces are culled.
Long tubes: keep single pieces under about 1 m so UVs pack well. Full reference: `~/src/sculta/target/release/sculta spec [--topic curves|deform|stdlib]`.
Target 15k to 45k triangles, 60+ named parts where the object allows it. Real fasteners, seams, ribs, vents, cables, labels, hinges.

config.json: `sets` (regex per texture set, first match wins; prefer ONE set called "main" for small props), `uv_scale` (texel density priority),
`bevel_radius`/`edge_radius` metres (default .0012/.0035; scale down for small objects, eg. .0004/.0012), `ao_dist` (.15), `cav_dist` (.012) likewise scale to size.
Use `"spp_ao":10,"spp_nrm":5,"spp_edge":4`.

texkit notes: colours are linear floats (use `hexc('#...')`); noise frequencies are per metre, so scale them UP for small objects
(frequency x size should match the generator, which is about 0.7 m). `Tex.freq` below 1 m objects: set `t.P` scaling instead by calling
`t.rescale(s)` right after creating `t` with s = 0.7/longest dimension: all noise, chips, scratches, rust scale automatically while decal coordinates stay in real metres.
Extra tiling scans: put Poly Haven jpgs in `~/lib/tex/<name>_{diff,rough,disp}.jpg` (api.polyhaven.com works; ambientCG downloads are blocked).
Do not edit shared files in ~/kit (texkit.py, prep.py, render.py, run.sh); put special code in your texture.py. Use fictional brand names only.
Do not contact the user, do not start more agents.

UV packing: if `bake` sits for minutes on UVs or reports `uv_fill` under about 0.45, add `"pack":"compact"` to config.json. It cuts sprawling islands
and packs in seconds, but adds seams. The default is unchanged. Try both without baking:
`UVONLY=1 ~/work/venv/bin/python ~/kit/prep.py ~/out/<a>/base.glb /tmp/uv ~/kit/assets/<a>/config.json`. Compact usually helps, not always (a chain got worse).
Compact can also leave a sheet mostly empty when a set has long parts (tubes, rims, frames), so compare the `uv_fill` of both layouts at 1024 before you texture.
If compact stays low on such a set, add `"max_strip":0.5`: long thin strips (over 6:1) are halved until shorter than that share of the sheet side. It only works
together with compact and adds seams. The neon sign panel went from .13 to .54, but the generator body got worse (.57 to .42), so use it only where the fill is bad and compare.
Check overlaps with `~/work/venv/bin/python ~/kit/uvcheck.py ~/out/<a>/bk/prep.blend`.
UV layouts differ slightly on every bake, so always run `tex` and `package` again after `bake`; never mix textures and meshes from different bakes.
Manual cuts (`cut_az`, `cut_z`) and UV reuse are in assets/street_common/prep2.py.

Texture patches in the wrong place on cones, cords, springs or long curved parts mean a UV island overlaps itself. Add `"split":true` to config.json
(works with or without `"pack":"compact"`; off by default): such islands are halved until clean. Islands with under 0.4% overlap are left alone.
Audit finished models with `~/work/venv/bin/python ~/kit/uvaudit.py <file.glb>`: it lists doubly covered area and where it sits on the model.
Identical parts that share UVs on purpose (tyre lugs, chain links) also count as overlap there and are fine.

More config.json options for `bake` (all off by default):
- `"cull":"safe"`: keeps long faces whose corners are hidden but whose middle shows. Use it when you see black wedges or gaps where parts meet.
- `"ao_hide":["glass"]`: texture sets that must not shade the other sets while baking (clear glass, removable covers).
- `"drop":{"<part regex>":[x,y,z,min_dot]}`: removes faces pointing that way, e.g. `{"base":[0,0,-1,0.9]}` for an underside on the ground. The hole shows if the prop can be picked up or tipped.
Parts that are completely buried in others are now deleted automatically (they used to crash the render).
Raised or engraved letters: use `glyphs.py` (`word("PULL",.02,.0015)`), not `text3d`, which looks pixelated. Needs `pip install fonttools`.

Moving parts (doors, triggers, wheels, robot joints): add to config.json, before the bake,
`"moving":{"Door":{"rx":"^door","pivot":[x,y,z]},"Handle":{"rx":"^handle","pivot":[x,y,z],"parent":"Door"}}`. Pivots are in metres in model space, the first match wins.
- Each group is exported as its own mesh (`SM_<Prefix>_<Group>_<Set>_LODn`) with its origin on the pivot. Groups without a parent hang on the body, which is everything that matches no group.
- Faces are culled as hidden only behind parts of the same group, so nothing is missing when a part moves. This costs a little texture space.
- Optional `"rot":[x,y,z]` (degrees, model space) turns the local axes. A door modelled open at -100 degrees with `"rot":[0,0,-100]` has rotation 0 when closed. Give parts on the door (handle) the same `rot`, so they turn around the door's own axes. Example: assets/electrical_panel.
- Cables between a door and the body cannot bend. Put them in their own group, so a game can hide them when the door leaves the modelled angle.
- `"pivots"` from the home set scripts is not read here. Use a group whose `rx` matches the set.
- After changing which parts belong to a group, run bake, tex and package again (package stops with an error if you forget). Changing only a pivot or parent needs just package.
- Bakes use the modelled pose: a door modelled closed gets a dark inside. Model it open, or put it in its own texture set and list that set in `ao_hide`.
- Check pivots, parents and overlap between meshes with `~/work/venv/bin/python <kit>/assets/scifi_kit2/audit.py <file.glb>`.

Glass, holograms and light beams: have texture.py save `T_<Prefix>_<Set>_Opacity.png` for a separate see-through set, and list the set in `ao_hide` (`see_through` means the same).
- Opacity alone renders as glass with reflections. Opacity together with Emissive renders as light: opacity is used directly, without reflections.
- So keep glowing parts out of a glass set, or the glass loses its reflections. The GLB gets the opacity as base colour alpha.
