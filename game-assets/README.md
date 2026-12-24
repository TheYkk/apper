# Game assets

Detailed 3D props, each with its source recipe and its finished files.

- [`kit/`](kit): the production source. Start with [SETUP.md](kit/SETUP.md), then [GUIDE.md](kit/GUIDE.md). `kit/assets/<name>/` holds the model source, config and texture recipe of each asset.
- `assets/<name>/`: previews and `manifest.json`, which lists every output file with its size and SHA-256.
- [Releases](../../../releases): the finished files, one release per asset. The GLB has 2K textures. The full zip adds FBX LODs, 4K maps, Painter files and full size renders.

The large files are in Releases because a set is around 200 MB, which would soon outgrow a git repository.

To add or update assets: `python3 game-assets/tools/publish.py <name> ...`

## Catalog

<!-- catalog:start -->
1 assets published.

| | Asset | Full size | Download |
|---|---|---|---|
| <img src="assets/walkie_talkie/previews/hero_back.jpg" width="220"> | [Walkie talkie](assets/walkie_talkie/previews) | 111 MB | [GLB](https://github.com/TheYkk/apper/releases/download/asset-walkie_talkie/SM_WalkieTalkie.glb) · [Everything](https://github.com/TheYkk/apper/releases/download/asset-walkie_talkie/walkie_talkie_full.zip) |
<!-- catalog:end -->

## Third party material

Scans and HDRIs in `kit/` come from [Poly Haven](https://polyhaven.com) (CC0). Fonts come from [Google Fonts](https://fonts.google.com) under their own open licences, mostly the SIL Open Font License; each font file carries its copyright and licence text.
