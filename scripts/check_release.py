"""Compare both release ZIPs and the packed npm tarball to this checkout."""
import argparse
import base64
import hashlib
import json
import time
import urllib.request
import runpy
import tarfile
import tempfile
import zipfile
from pathlib import Path

PACKAGE = runpy.run_path(str(Path(__file__).with_name("package.py")))


def check(directory, tag):
    # Never trust a stale dist/npm staging tree. Rebuild from the release allowlist.
    with tempfile.TemporaryDirectory() as temp:
        expected = Path(temp)
        PACKAGE["build"](expected, tag)
        sums = []
        for reference in sorted(expected.glob("*.zip")):
            archive = directory / reference.name
            sums.append(f"{hashlib.sha256(archive.read_bytes()).hexdigest()}  {archive.name}")
            with zipfile.ZipFile(archive) as actual, zipfile.ZipFile(reference) as clean:
                if sorted(actual.namelist()) != sorted(clean.namelist()):
                    raise ValueError(f"{archive.name} has missing, extra or duplicate entries")
                for member in clean.infolist():
                    item = actual.getinfo(member.filename)
                    if (item.external_attr != member.external_attr or
                            item.file_size != member.file_size or actual.read(item) != clean.read(member)):
                        raise ValueError(f"{archive.name} differs from checkout at {member.filename}")
        if (directory / "SHA256SUMS").read_text(encoding="ascii").splitlines() != sums:
            raise ValueError("SHA256SUMS does not match the release ZIPs")

        staged = expected / "npm"
        files = {"package/" + p.relative_to(staged).as_posix(): p
                 for p in staged.rglob("*") if p.is_file()}
        archive = directory / f"{PACKAGE['NAME']}-{tag[1:]}.tgz"
        with tarfile.open(archive, "r:gz") as packed:
            if sorted(packed.getnames()) != sorted(files):
                raise ValueError(f"{archive.name} has missing, extra or duplicate entries")
            for member in packed:
                source = files[member.name]
                if (not member.isfile() or member.size != source.stat().st_size or
                        packed.extractfile(member).read() != source.read_bytes()):
                    raise ValueError(f"{archive.name} differs from checkout at {member.name}")


def published(tag):
    """Fetch public assets into scratch space and compare them to the tagged source."""
    name = PACKAGE["NAME"]
    manifest = json.loads((PACKAGE["PLUGIN"] / "plugin.json").read_bytes())
    PACKAGE["release_tag"](manifest["version"], tag)
    base = f"{manifest['repository']}/releases/download/{tag}"
    registry = f"https://registry.npmjs.org/{name}"
    with tempfile.TemporaryDirectory() as temp:
        directory = Path(temp)
        for filename in ("SHA256SUMS", f"{name}-plugin.zip", f"{name}-skill.zip"):
            with urllib.request.urlopen(f"{base}/{filename}", timeout=30) as response:
                (directory / filename).write_bytes(response.read())
        for attempt in range(31):
            with urllib.request.urlopen(registry, timeout=20) as response:
                metadata = json.load(response)
            package = metadata["versions"].get(tag[1:])
            if package:
                break
            if attempt == 30:
                raise ValueError(f"npm has not exposed {tag} yet. Retry verification only.")
            print(f"Waiting for npm to list {tag}", flush=True)
            time.sleep(15)
        filename = f"{name}-{tag[1:]}.tgz"
        with urllib.request.urlopen(f"{registry}/-/{filename}", timeout=30) as response:
            data = response.read()
        digest = "sha512-" + base64.b64encode(hashlib.sha512(data).digest()).decode()
        if digest != package["dist"]["integrity"]:
            raise ValueError("npm registry integrity mismatch")
        (directory / filename).write_bytes(data)
        check(directory, tag)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dir", type=Path, default=Path("dist"))
    parser.add_argument("--tag", required=True, help="Stable release tag, e.g. v4.1.1")
    parser.add_argument("--published", action="store_true", help="Verify public GitHub and npm downloads")
    args = parser.parse_args()
    try:
        if args.published:
            published(args.tag)
        else:
            check(args.dir, args.tag)
    except (ValueError, OSError, EOFError, zipfile.BadZipFile, tarfile.TarError) as exc:
        parser.error(str(exc))
    print(f"PASS {args.tag} plugin, skill, ZIP checksums and npm tarball match this checkout")
