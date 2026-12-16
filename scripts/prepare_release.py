"""Bump the plugin manifest and draft release notes from committed changes."""
import argparse
import datetime
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def next_version(current, kind):
    parts = [int(n) for n in current.split(".")]
    index = ("major", "minor", "patch").index(kind)
    parts[index] += 1
    return ".".join(map(str, parts[:index + 1] + [0] * (2 - index)))


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bump", choices=["patch", "minor", "major"])
    args = parser.parse_args()
    if git("status", "--porcelain"):
        parser.error("Commit changes before preparing a release.")
    manifest = ROOT / "plugin/plugin.json"
    history = ROOT / "CHANGELOG.md"
    data = json.loads(manifest.read_text(encoding="utf-8"))
    previous = data["version"]
    changes = git("log", "--no-merges", "--format=- %s", f"v{previous}..HEAD")
    if not changes:
        parser.error(f"No commits since v{previous}")
    version = data["version"] = next_version(previous, args.bump)
    today = datetime.datetime.now(datetime.timezone.utc).date()
    earlier = history.read_text(encoding="utf-8").removeprefix("# Changelog").lstrip()
    notes = f"# Changelog\n\n## {version} ({today})\n\n{changes}\n\n{earlier}"
    history.write_text(notes, encoding="utf-8")
    manifest.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Prepared v{version}. Review the changelog and commit both files.")


if __name__ == "__main__":
    main()
