"""Build ZIPs and stage the npm distribution from one plugin directory. Python 3.9+, standard library."""
import argparse
import hashlib
import json
import re
import shutil
import stat
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugin"
NAME = "portable-project-memory"
SKILL = PLUGIN / "skills" / NAME
FILES = (
    "SKILL.md", "CHECKPOINT.md", "RESUME.md", "SETUP.md", "INDEXES.md", "TASKS.md", "ROLES.md",
    "LIFECYCLE.md",
    "BEADS.md", "INSTALL.md", "tools/check_index.py", "tools/beads.sha256",
    "tools/install-bd.sh", "tools/install-bd.ps1",
)


def release_tag(version, requested=None):
    if not re.fullmatch(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", version):
        raise ValueError("Expected a stable MAJOR.MINOR.PATCH in plugin/plugin.json")
    tag = f"v{version}"
    if requested is not None and requested != tag:
        raise ValueError(f"Tag {requested!r} must match {tag}")
    return tag


def archive(destination, files):
    """Allowlist package contents and normalize timestamps and modes across hosts."""
    with zipfile.ZipFile(destination, "w") as bundle:
        for name, source in sorted(files.items()):
            info = zipfile.ZipInfo(name)
            info.create_system = 3
            info.external_attr = (stat.S_IFREG | (0o755 if name.endswith(".sh") else 0o644)) << 16
            bundle.writestr(info, source.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(destination) as bundle:
        for name, source in files.items():
            if bundle.read(name) != source.read_bytes():
                raise ValueError(f"Failed archive verification for {name}")
    return hashlib.sha256(destination.read_bytes()).hexdigest()


def stage_npm(directory, manifest, files):
    """Mirror the verified plugin with no install scripts or runtime dependencies."""
    directory.mkdir(parents=True, exist_ok=True)
    for name, source in files.items():
        target = directory / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    shutil.copyfile(ROOT / "docs/npm.md", directory / "README.md")
    package = {key: manifest[key] for key in ("name", "version", "description", "license", "author", "keywords")}
    repository = manifest["repository"]
    package.update({
        "homepage": repository + "#readme",
        "repository": {"type": "git", "url": f"git+{repository}.git"},
        "bugs": {"url": repository + "/issues"},
        "files": sorted(files),
    })
    (directory / "package.json").write_bytes((json.dumps(package, indent=2) + "\n").encode("utf-8"))


def build(output, requested=None):
    manifest = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
    tag = release_tag(manifest["version"], requested)
    if manifest["name"] != NAME:
        raise ValueError("Plugin name differs from the packaged skill")
    skill = {f"{NAME}/{name}": SKILL / name for name in FILES}
    plugin = {f"skills/{name}": path for name, path in skill.items()}
    plugin.update({"plugin.json": PLUGIN / "plugin.json", "assets/logo.svg": PLUGIN / "assets/logo.svg",
                   "LICENSE": ROOT / "LICENSE"})
    skill[f"{NAME}/LICENSE"] = ROOT / "LICENSE"
    output.mkdir(parents=True, exist_ok=True)
    sums = []
    for kind, sources in [("plugin", plugin), ("skill", skill)]:
        target = output / f"{NAME}-{kind}.zip"
        sums.append(f"{archive(target, sources)}  {target.name}\n")
    (output / "SHA256SUMS").write_bytes("".join(sums).encode("ascii"))
    stage_npm(output / "npm", manifest, plugin)
    return tag


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", help="Git release tag, including the v prefix")
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    try:
        print(f"Verified {build(args.out, args.tag)} archives in {args.out}")
    except ValueError as error:
        parser.error(str(error))
