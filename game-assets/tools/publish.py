#!/usr/bin/env python3
"""Publish finished game assets to this repository.

    python3 game-assets/tools/publish.py generator chainsaw ...   # add or update assets
    python3 game-assets/tools/publish.py --all-published          # refresh everything already listed

Safe to run again: an asset whose files have not changed is skipped, and an interrupted run resumes.

What goes where:
  game-assets/kit/            shared scripts, guides, scans, fonts, and the recipe of each published asset
  game-assets/assets/<name>/  SM_*.glb, SM_*_LOD0-2.fbx, preview JPEGs, and manifest.json (every output file with size and SHA-256)

The 4K maps, Painter files and full size renders are listed in the manifest but not committed: at about 200 MB per asset
they would push the repository past GitHub's recommended 10 GB after roughly 45 assets.

Needs: git, Pillow.
Source folder: --src or $ASSET_SRC, holding kit/ and assets/.
"""
import argparse, hashlib, json, os, re, shutil, subprocess, time
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
REPO_DIR = ROOT.parent
CATALOG = ROOT / "README.md"
FILE_LIMIT = 100 * 1024**2  # GitHub rejects larger files
MARK = ("<!-- catalog:start -->", "<!-- catalog:end -->")


def run(*cmd, **kw):
    return subprocess.run(cmd, check=True, text=True, capture_output=True, cwd=REPO_DIR, **kw).stdout


def retry(fn, tries=4):
    for i in range(tries):
        try:
            return fn()
        except subprocess.CalledProcessError as e:
            if i == tries - 1:
                raise
            print("   retrying:", e.stderr.strip(), flush=True)
            time.sleep(2 ** (i + 1))


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while b := f.read(1 << 22):
            h.update(b)
    return h.hexdigest()


def snapshot(folder):
    return {p.relative_to(folder).as_posix(): (p.stat().st_size, p.stat().st_mtime)
            for p in sorted(folder.rglob("*")) if p.is_file()}


def check(name, folder, snap, min_age):
    """Refuse incomplete assets and ones that another process may still be writing."""
    need = {"GLB": r"SM_\w+\.glb", "LOD0": r"SM_\w+_LOD0\.fbx", "LOD1": r"SM_\w+_LOD1\.fbx", "LOD2": r"SM_\w+_LOD2\.fbx",
            "base colour": r"textures/T_\w+_BaseColor\.png", "normal": r"textures/T_\w+_Normal\.png", "ORM": r"textures/T_\w+_ORM\.png",
            "mesh maps": r"painter/mesh_maps/.+", "layer masks": r"painter/layer_masks/.+", "render": r"renders/.+\.png"}
    lost = [k for k, rx in need.items() if not any(re.fullmatch(rx, f) for f in snap)]
    if lost:
        raise SystemExit(f"{name}: not complete, missing {', '.join(lost)}")
    if any(size == 0 for size, _ in snap.values()):
        raise SystemExit(f"{name}: has empty files")
    age = (time.time() - max(m for _, m in snap.values())) / 60
    if age < min_age:
        raise SystemExit(f"{name}: changed {age:.1f} min ago, may still be in progress (--min-age to override)")


def make_manifest(name, folder, snap):
    files = [{"path": f, "bytes": s, "sha256": sha256(folder / f)} for f, (s, _) in snap.items()]
    if snapshot(folder) != snap:
        raise SystemExit(f"{name}: files changed while they were being read, try again later")
    digest = hashlib.sha256("".join(f"{f['path']} {f['sha256']}\n" for f in files).encode()).hexdigest()
    return {"name": name, "digest": digest, "total_bytes": sum(f["bytes"] for f in files), "files": files}


def write_previews(name, folder, dest):
    out = dest / "previews"
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    for p in sorted((folder / "renders").glob("*.png")):
        im = Image.open(p).convert("RGB")
        im.thumbnail((1600, 1600), Image.LANCZOS)
        im.save(out / f"{p.stem}.jpg", quality=86)


def write_models(name, folder, dest, manifest):
    for old in dest.glob("SM_*"):
        old.unlink()
    for f in manifest["files"]:
        if "/" not in f["path"] and f["path"].startswith("SM_"):
            if f["bytes"] >= FILE_LIMIT:
                raise SystemExit(f"{name}: {f['path']} is over GitHub's 100 MB file limit")
            shutil.copyfile(folder / f["path"], dest / f["path"])
            if sha256(dest / f["path"]) != f["sha256"]:
                raise SystemExit(f"{name}: {f['path']} changed while it was being copied, try again later")


def sync_kit(src, names):
    """Copy the shared kit plus the recipes of published assets. Recipes still in progress stay out."""
    dest = ROOT / "kit"
    shutil.rmtree(dest, ignore_errors=True)
    unpublished = {p.name for p in (src / "kit/assets").iterdir()
                   if p.is_dir() and (p / f"{p.name}.sculta").exists() and p.name not in names}
    junk = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store", "*.blend1", "*.lock")

    def ignore(d, entries):
        skip = set(junk(d, entries))
        return skip | unpublished if Path(d) == src / "kit/assets" else skip

    shutil.copytree(src / "kit", dest, ignore=ignore)
    for p in dest.rglob("*"):
        if p.is_file():
            p.chmod(0o755 if p.suffix == ".sh" else 0o644)


def write_catalog(names):
    rows = ["| | Asset | Models |", "|---|---|---|"]
    for n in names:
        d = ROOT / "assets" / n
        m = json.loads((d / "manifest.json").read_text())
        pics = sorted(p.name for p in (d / "previews").glob("*.jpg"))
        pic = next((p for p in pics if p.startswith("hero")), pics[0])
        glb = next(f["path"] for f in m["files"] if f["path"].endswith(".glb"))
        fbx = " · ".join(f"[{l}](assets/{n}/{f['path']})" for l in ("LOD0", "LOD1", "LOD2")
                         for f in m["files"] if f["path"].endswith(f"_{l}.fbx") and "/" not in f["path"])
        rows.append(f'| <img src="assets/{n}/previews/{pic}" width="220"> | [{n.replace("_", " ").capitalize()}](assets/{n}/previews) '
                    f"| [GLB](assets/{n}/{glb}) · FBX {fbx} |")
    text = CATALOG.read_text()
    a, b = text.index(MARK[0]) + len(MARK[0]), text.index(MARK[1])
    CATALOG.write_text(f"{text[:a]}\n{len(names)} assets published.\n\n" + "\n".join(rows) + "\n" + text[b:])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("assets", nargs="*")
    ap.add_argument("--all-published", action="store_true", help="include every asset already in the catalog")
    ap.add_argument("--src", type=Path, default=Path(os.environ.get("ASSET_SRC", "/mnt/project-files")))
    ap.add_argument("--min-age", type=float, default=5, help="minutes an asset must be unchanged (default 5)")
    ap.add_argument("--trailer", default="", help="text added to the end of the commit message")
    a = ap.parse_args()
    published = {p.parent.name for p in (ROOT / "assets").glob("*/manifest.json")}
    todo = sorted(set(a.assets) | (published if a.all_published else set()))
    if not todo:
        ap.error("name at least one asset")
    branch = run("git", "branch", "--show-current").strip()
    if run("git", "diff", "--cached", "--name-only").strip():
        raise SystemExit("something is already staged, commit or unstage it first")

    snaps = {}
    for n in todo:
        folder = a.src / "assets" / n
        if not re.fullmatch(r"[a-z0-9_]+", n) or not folder.is_dir():
            raise SystemExit(f"{n}: no such asset in {a.src / 'assets'}")
        if not (a.src / "kit/assets" / n / f"{n}.sculta").exists():
            raise SystemExit(f"{n}: its recipe is not in the kit")
        snaps[n] = snapshot(folder)
        check(n, folder, snaps[n], a.min_age)

    manifests = {}
    for n in todo:
        folder, dest = a.src / "assets" / n, ROOT / "assets" / n
        m = manifests[n] = make_manifest(n, folder, snaps[n])
        mf = dest / "manifest.json"
        if not mf.exists() or json.loads(mf.read_text())["digest"] != m["digest"]:
            write_previews(n, folder, dest)
            write_models(n, folder, dest, m)
            mf.write_text(json.dumps(m, indent=1) + "\n")
        print(f"{n}: {len(m['files'])} files, {m['total_bytes'] / 1e6:.0f} MB", flush=True)
    names = sorted(published | set(todo))
    sync_kit(a.src, names)
    write_catalog(names)

    run("git", "add", "-A", "--", "game-assets")
    if run("git", "diff", "--cached", "--name-only").strip():
        msg = "Publish game assets: " + ", ".join(todo)
        run("git", "commit", "-q", "-F", "-", input=msg + (f"\n\n{a.trailer}" if a.trailer else "") + "\n")
    retry(lambda: run("git", "push", "-u", "origin", branch))
    print(f"pushed {run('git', 'rev-parse', '--short', 'HEAD').strip()} to {branch}", flush=True)
    print("done")


if __name__ == "__main__":
    main()
