# glass/ : optional extension for props with see-through glass

Setup on a machine that already has the kit in `~/kit` and `~/lib`:

    cp -r /mnt/project-files/kit/glass ~/kit/glass; ln -s glass/propkit.py ~/kit/propkit.py
    cp -r ~/kit/glass/fonts2 ~/lib/fonts2; cp ~/kit/glass/tex/* ~/lib/tex/; chmod +x ~/kit/glass/*.sh

- `prep.py` and `package.py` here run the shared ones in `~/kit`, so `pack`, `split`, `cull`, `drop` and `moving` work for glass props too. Copy the main kit and this folder together.
- Put the panes in their own texture set called `glass` in config.json (`"sets":{"glass":"^oven_glass", ...}` first).
  Only that set gets `T_<Name>_Glass_Opacity.png`; the AO bake hides the panes from the other sets.
- In texture.py handle `setn=='glass'` first: paint dirt, prints and decals, build an alpha array, then `save_opacity(...)`. See `assets/stove/texture.py`.
- GLB: glass is exported as alpha blend. In Godot or Unreal use the Opacity map with a translucent material.
- Same stages as run.sh: `glass/run.sh <asset> model|clay|bake SIZE|tex [--masks]|shot W SPP "view"|package`.
  Extra env: `SETS=<regex>` redo only some texture sets, `PAR=n`, `NOLOCK=1`, `ASP=height/width` for tall props.
- `final.sh <asset> "<hero view>" "<close view>" ...` does bake 4096, textures, package and renders in one go.
- `propkit.py` adds helpers on top of texkit: `dec` (decal limited to parts), `wrap` (label around cylinders), `drip`, `screws`, `metals`, `plastics`, `brush`, `fingerprints`, `wear_metal`, `wear_plastic`.

Example assets: vending_machine, arcade_cabinet, cash_register, stove (glass) and espresso_machine (no glass, uses propkit).
