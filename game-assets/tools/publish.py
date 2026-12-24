#!/usr/bin/env python3
"""Publish finished game assets to this repository.

    python3 game-assets/tools/publish.py generator chainsaw ...   # add or update assets
    python3 game-assets/tools/publish.py --all-published          # refresh everything already listed

Safe to run again: an asset whose files have not changed is skipped, and an interrupted run resumes.

What goes where:
  game-assets/kit/            shared scripts, guides, scans, fonts, and the recipe of each published asset
  game-assets/assets/<name>/  every output file (GLB, FBX LODs, 4K maps, Painter files, renders), small preview JPEGs,
                              and manifest.json with the size and SHA-256 of each file

Each asset is one commit, and commits are pushed one at a time to stay under GitHub's 2 GB push limit.
GitHub recommends at most 10 GB per repository, so once REPO_LIMIT is reached the outputs of new and changed assets go to Git LFS.
A .gitattributes file in the asset's folder marks it as an LFS asset; unchanged assets already in plain git stay there.
LFS storage and downloads above GitHub's free 10 GB are billed to the repository owner.

Needs: git, git-lfs, Pillow.
Source folder: --src or $ASSET_SRC, holding kit/ and assets/.
"""
import argparse, hashlib, json, os, re, shutil, subprocess, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
REPO_DIR = ROOT.parent
CATALOG = ROOT / "README.md"
FILE_LIMIT = 100 * 1024**2  # GitHub rejects larger files
REPO_LIMIT = 9.5e9  # bytes of git history; past this, outputs go to LFS
LFS_RULES = "".join(f"{p} filter=lfs diff=lfs merge=lfs -text\n" for p in ("SM_*", "textures/**", "painter/**", "renders/**"))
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
    with ThreadPoolExecutor(8) as pool:
        sums = pool.map(lambda f: sha256(folder / f), snap)
        files = [{"path": f, "bytes": s, "sha256": h} for (f, (s, _)), h in zip(snap.items(), sums)]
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


def write_outputs(name, folder, dest, manifest):
    for part in ("textures", "painter", "renders"):
        shutil.rmtree(dest / part, ignore_errors=True)
    for old in dest.glob("SM_*"):
        old.unlink()

    def copy(f):
        src, out = folder / f["path"], dest / f["path"]
        if f["bytes"] >= FILE_LIMIT:
            raise SystemExit(f"{name}: {f['path']} is over GitHub's 100 MB file limit")
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, out)
        if sha256(out) != f["sha256"]:
            raise SystemExit(f"{name}: {f['path']} changed while it was being copied, try again later")

    with ThreadPoolExecutor(8) as pool:
        list(pool.map(copy, manifest["files"]))


def in_place(dest, manifest):
    mf = dest / "manifest.json"
    return (mf.exists() and json.loads(mf.read_text())["digest"] == manifest["digest"]
            and all((dest / f["path"]).is_file() and (dest / f["path"]).stat().st_size == f["bytes"] for f in manifest["files"]))


def uses_lfs(name):
    return (ROOT / "assets" / name / ".gitattributes").exists()


def commit(path, msg, trailer):
    # The outputs are already compressed, so spend no time on compressing them again or looking for deltas.
    run("git", "-c", "core.looseCompression=1", "add", "-A", "--", path)
    if run("git", "diff", "--cached", "--name-only").strip():
        run("git", "commit", "-q", "-F", "-", input=msg + (f"\n\n{trailer}" if trailer else "") + "\n")


def push(branch):
    run("git", "fetch", "-q", "origin")
    known = subprocess.run(["git", "rev-parse", "-q", "--verify", f"origin/{branch}"], cwd=REPO_DIR, capture_output=True).returncode == 0
    for c in run("git", "rev-list", "--reverse", "HEAD", "--not", f"origin/{branch}" if known else "--remotes=origin").split():
        retry(lambda: run("git", "lfs", "push", "origin", c))
        retry(lambda: run("git", "-c", "pack.compression=1", "-c", "core.bigFileThreshold=1m", "push", "-q", "origin", f"{c}:refs/heads/{branch}"))
        print(f"pushed {run('git', 'log', '-1', '--format=%h %s', c).strip()}", flush=True)


def sync_kit(src, names, hold=()):
    """Copy the shared kit plus the recipes of published assets. Recipes still in progress stay out."""
    dest, kept = ROOT / "kit", ROOT / ".kit-hold"
    shutil.rmtree(kept, ignore_errors=True)
    for n in hold:
        shutil.copytree(dest / "assets" / n, kept / n)
    shutil.rmtree(dest, ignore_errors=True)
    unpublished = {p.name for p in (src / "kit/assets").iterdir()
                   if p.is_dir() and p.name not in names and ((p / f"{p.name}.sculta").exists()
                   or not (p.name.endswith("_common") or (p / "README.md").exists()))}  # helper folders are kept
    junk = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store", "*.blend1", "*.lock")

    def ignore(d, entries):
        skip = set(junk(d, entries))
        return skip | unpublished if Path(d) == src / "kit/assets" else skip

    shutil.copytree(src / "kit", dest, ignore=ignore)
    for n in hold:
        shutil.rmtree(dest / "assets" / n, ignore_errors=True)
        shutil.copytree(kept / n, dest / "assets" / n)
    shutil.rmtree(kept, ignore_errors=True)
    for p in dest.rglob("*"):
        if p.is_file():
            p.chmod(0o755 if p.suffix == ".sh" else 0o644)


def write_catalog(names):
    rows = ["| | Asset | Models | Textures and source files |", "|---|---|---|---|"]
    for n in names:
        d = ROOT / "assets" / n
        m = json.loads((d / "manifest.json").read_text())
        pics = sorted(p.name for p in (d / "previews").glob("*.jpg"))
        pic = next((p for p in pics if p.startswith("hero")), pics[0])
        glb = next(f["path"] for f in m["files"] if f["path"].endswith(".glb"))
        fbx = " · ".join(f"[{l}](assets/{n}/{f['path']})" for l in ("LOD0", "LOD1", "LOD2")
                         for f in m["files"] if f["path"].endswith(f"_{l}.fbx") and "/" not in f["path"])
        rows.append(f'| <img src="assets/{n}/previews/{pic}" width="220"> | [{n.replace("_", " ").capitalize()}](assets/{n}/previews) '
                    f"| [GLB](assets/{n}/{glb}) · FBX {fbx} "
                    f"| [4K maps](assets/{n}/textures) · [Painter files](assets/{n}/painter) · [Renders](assets/{n}/renders) |")
    text = CATALOG.read_text()
    a, b = text.index(MARK[0]) + len(MARK[0]), text.index(MARK[1])
    CATALOG.write_text(f"{text[:a]}\n{len(names)} assets published.\n\n" + "\n".join(rows) + "\n" + text[b:])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("assets", nargs="*")
    ap.add_argument("--all-published", action="store_true", help="include every asset already in the catalog")
    ap.add_argument("--src", type=Path, default=Path(os.environ.get("ASSET_SRC", "/mnt/project-files")))
    ap.add_argument("--min-age", type=float, default=5, help="minutes an asset must be unchanged (default 5)")
    ap.add_argument("--hold", nargs="*", default=[], metavar="NAME", help="leave the published recipe of these assets as it is")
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

    names = sorted(published | set(todo))
    run("git", "lfs", "install", "--local")
    # What git already holds, old versions included, since replaced files stay in the history.
    in_git = int(run("git", "rev-list", "--disk-usage", "--objects", "HEAD"))

    for n in todo:
        folder, dest = a.src / "assets" / n, ROOT / "assets" / n
        m = make_manifest(n, folder, snaps[n])
        if not in_place(dest, m):
            dest.mkdir(parents=True, exist_ok=True)
            if not uses_lfs(n):
                if in_git + m["total_bytes"] > REPO_LIMIT:
                    (dest / ".gitattributes").write_text(LFS_RULES)
                else:
                    in_git += m["total_bytes"]
            write_outputs(n, folder, dest, m)
            write_previews(n, folder, dest)
            (dest / "manifest.json").write_text(json.dumps(m, indent=1) + "\n")
        commit(f"game-assets/assets/{n}", f"Publish {n.replace('_', ' ')}: {len(m['files'])} files, {m['total_bytes'] / 1e6:.0f} MB", a.trailer)
        print(f"{n}: {len(m['files'])} files, {m['total_bytes'] / 1e6:.0f} MB", flush=True)
    sync_kit(a.src, names, a.hold)
    write_catalog(names)
    lfs = sum(json.loads((ROOT / "assets" / n / "manifest.json").read_text())["total_bytes"] for n in names if uses_lfs(n))
    print(f"{len(names)} assets, {in_git / 1e9:.2f} GB in git history, {lfs / 1e9:.2f} GB of current files in LFS", flush=True)
    commit("game-assets", "Update the game asset kit and catalog", a.trailer)
    push(branch)
    print("done")


if __name__ == "__main__":
    main()
