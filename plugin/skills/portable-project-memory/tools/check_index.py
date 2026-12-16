"""Portable project memory v2 and v4. Run from the selected project root. Python 3.9+."""
import argparse
import datetime
import os
import re
import stat
from pathlib import Path
from urllib.parse import unquote

CONTEXTS = {
    "CONTEXT_INDEX.md": "<!-- portable-project-memory:v2 -->",
    "project-memory/CONTEXT_INDEX.md": "<!-- portable-project-memory:v2 -->",
    "project-memory/CONTEXT.md": "<!-- portable-project-memory:v4 -->",
}
START, END = "<!-- project-memory:start -->", "<!-- project-memory:end -->"
DOMAINS = ("journal", "knowledge", "catalogue", "references")
FIELDS = ("Project", "Verified", "Scope", "Objective", "Result", "Open", "Next")


def redirected(p):
    attrs = getattr(p.lstat(), "st_file_attributes", 0)
    return p.is_symlink() or bool(attrs & stat.FILE_ATTRIBUTE_REPARSE_POINT)


class MissingFile(ValueError):
    def __init__(self, target):
        super().__init__("missing file or incorrect case")
        self.target = target


def local_file(root, base, path):
    """Walk components before opening. Never probe a target beyond the project."""
    if not path or path.startswith("/") or any(c in path for c in ("\\", ":", "\x00")):
        raise ValueError("use a project-relative file path with forward slashes")
    p = base
    parts = path.split("/")
    for i, part in enumerate(parts):
        if part in ("", "."):
            continue
        if part == "..":
            if p == root:
                raise ValueError("path leaves project")
            p = p.parent
            continue
        if not p.is_dir():
            raise ValueError("expected directory")
        if part not in os.listdir(p):
            if ".." in parts[i:]:
                raise ValueError("cannot traverse a missing directory")
            raise MissingFile(p.joinpath(*parts[i:]))
        p = p / part
        if redirected(p):
            raise ValueError("link or redirected path")
    if not p.is_file():
        raise ValueError("expected a file")
    return p


def visible(text):
    """Strip fenced examples, inline code and HTML comments in the supported subset."""
    fence = None
    body = []
    for line in text.splitlines():
        if fence:
            if re.fullmatch(r"\s*" + re.escape(fence[0]) + "{%d,}\\s*" % len(fence), line):
                fence = None
            continue
        m = re.match(r"\s*(`{3,}|~{3,})", line)
        if m:
            fence = m.group(1)
        else:
            body.append(line)
    if fence:
        raise ValueError("unclosed fenced block")
    s = "\n".join(body)
    s = re.sub(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)", " CODE ", s, flags=re.S)
    return re.sub(r"<!--.*?(?:-->|\Z)", "", s, flags=re.S)


def destinations(body):
    for match in re.finditer(r"(?<![!\\])\[[^\]\n]*\]\(", body):
        depth = 1
        for i in range(match.end(), len(body)):
            c = body[i]
            if c == "\n":
                break
            depth += (c == "(") - (c == ")")
            if depth == 0:
                yield body[match.end():i].strip()
                break
        if depth:
            raise ValueError("unclosed inline link")


def date_ok(value):
    try:
        return datetime.date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def filled(s):
    return bool(re.search(r"\w", re.sub(r"(?m)^\s*#+[ \t]+.*$", "", s)))


def sections(body, headings):
    result = {}
    blocks = re.split(r"(?m)^##[ \t]+([^\n]+)$", body)
    for title, content in zip(blocks[1::2], blocks[2::2]):
        key = title.strip()
        if key in result:
            raise ValueError("repeated section heading")
        result[key] = content.strip()
    if any(not filled(result.get(h, "")) for h in headings):
        raise ValueError("required sections must have text: " + ", ".join(headings))
    return result


def find_context(root):
    candidates = []
    for name, marker in CONTEXTS.items():
        try:
            page = local_file(root, root, name)
        except ValueError:
            continue
        with page.open(encoding="utf-8-sig", errors="replace") as stream:
            if stream.readline(256).strip() == marker:
                candidates.append(page)
    if len(candidates) != 1:
        raise ValueError("expected exactly one marked v2 or v4 context page")
    return candidates[0]


def startup_file(root, name):
    # Only these two exact aliases are supported. Validate the target as a regular file.
    name = name.removeprefix("./")
    if name in ("AGENTS.md", "CLAUDE.md") and (root / name).is_symlink():
        other = "CLAUDE.md" if name == "AGENTS.md" else "AGENTS.md"
        if root / os.readlink(root / name) == root / other:
            name = other
    return local_file(root, root, name)


def check_record(page, text, body, journal, v4):
    if v4:
        pattern = r"\d{4}-\d{2}-\d{2}_(?!0000)[0-9]{4}_[a-z0-9]+(?:-[a-z0-9]+)*\.md"
        example = "journal/YYYY-MM-DD_NNNN_lowercase-slug.md (0001 to 9999)"
    else:
        pattern = r"\d{4}-\d{2}-\d{2}_[a-z0-9][a-z0-9-]*\.md"
        example = "journal/records/YYYY-MM-DD_lowercase-slug.md"
    if page.parent != journal or not re.fullmatch(pattern, page.name) or not date_ok(page.name[:10]):
        raise ValueError("use " + example)
    if not re.search(r"(?m)^#\s+\S", body):
        raise ValueError("missing record title")
    sections(body, ("Evidence", "Decision and limits"))
    keys = re.findall(r"(?m)^<!-- event:([a-z0-9][a-z0-9._-]*) -->[ \t]*$", text)
    if len(keys) != 1:
        raise ValueError("missing or invalid event ID")
    return keys[0]


def resource_indexes(mem):
    """Keep v4 topic pages in place. Either index can exist independently."""
    names = set(os.listdir(mem))
    topics = {"decisions.md", "lessons.md", "preferences.md", "references.md"}
    flat = {mem / name for name in topics & names}
    indexes = {}
    for name in ("knowledge", "catalogue"):
        folder = mem / name
        if name not in names or redirected(folder) or not folder.is_dir():
            continue
        files = set(os.listdir(folder))
        listed = {"tools.md", "fixtures.md"} & files
        if "INDEX.md" not in files:
            # A 4.0 project may already own these paths. Only a linked or present
            # index opts it in. Missing links from CONTEXT.md are checked below.
            if name == "catalogue" and listed:
                print(f"WARN {mem.name}/catalogue has unindexed pages. Check ownership before indexing.")
            continue
        targets = flat if name == "knowledge" else {folder / file for file in listed}
        if not targets:
            raise ValueError(f"{mem.name}/{name}/INDEX.md needs at least one topic page")
        indexes[folder / "INDEX.md"] = targets
    return flat, indexes


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--startup", help="require one startup block in this project-relative file")
    args = cli.parse_args()
    root = Path.cwd().resolve()
    home = find_context(root)
    layout = home.parent
    v4 = home.name == "CONTEXT.md"
    pages = {home}
    if v4:
        mem = layout
        journal = mem / "journal"
        flat, resources = resource_indexes(mem)
        pages.update(flat)
        for index, targets in resources.items():
            pages.add(index)
            pages.update(targets)
    else:
        mem, shortcut = layout / "memory", layout / "JOURNAL.md"
        journal = mem / "journal" / "records"
        guide = mem / "README.md"
        indexes = [mem / name / "INDEX.md" for name in DOMAINS]
        pages.update({shortcut, guide, *indexes})
        pages.update(mem / "knowledge" / (s + ".md") for s in ("decisions", "lessons", "user-rules"))
        pages.update(mem / "catalogue" / (s + ".md") for s in ("fixtures", "tools"))

    errors, links, events, records = [], {}, set(), set()
    fields = {}
    rel = lambda p: p.relative_to(root).as_posix()

    def walk(folder):
        for p in folder.iterdir():
            if redirected(p):
                errors.append(rel(p) + " is redirected")
            elif p.is_dir():
                walk(p)
            elif p.suffix.lower() == ".md":
                pages.add(p)

    scan = journal if v4 else mem
    if scan.name not in os.listdir(scan.parent) or redirected(scan) or not scan.is_dir():
        raise ValueError("expected a local directory: " + rel(scan))
    walk(scan)
    for page in sorted(pages):
        links[page] = []
        try:
            text = local_file(root, root, rel(page)).read_text(encoding="utf-8-sig")
            body = visible(text)
            if not filled(body):
                raise ValueError("empty page or heading only")
            if re.search(r"\{\{[^{}\n]+\}\}|\b(?:TBD|FIXME)\b|YYYY-MM-DD|^# Outcome in a few words$", body, re.M):
                raise ValueError("possible unfilled template")
            if page == home:
                fields = sections(body, (*FIELDS, "Latest" if v4 else "Index"))
                if not date_ok(fields["Verified"]):
                    raise ValueError("Verified must contain only an ISO calendar date")
                if len(text.split()) > 300:
                    raise ValueError("context exceeds 300 whitespace-separated words")
            elif (mem / "journal") in page.parents and (v4 or page != mem / "journal/INDEX.md"):
                key = check_record(page, text, body, journal, v4)
                if key in events:
                    raise ValueError("duplicate event ID")
                events.add(key)
                records.add(page)
            elif not v4 and page not in (guide, shortcut):
                if page.relative_to(mem).parts[0] not in DOMAINS:
                    raise ValueError("page outside the four topic folders")
            for href in destinations(body):
                if href.startswith("#") or re.match(r"(?i)^(?:https?://|mailto:)", href):
                    continue
                path = unquote(href.split("#", 1)[0], errors="strict")
                if not path or re.search(r"\s|\?", href.split("#", 1)[0]):
                    raise ValueError("use simple inline links and encode spaces as %20")
                try:
                    links[page].append(local_file(root, page.parent, path))
                except MissingFile as exc:
                    # Immutable journal evidence may have moved. Navigation must still work.
                    if page not in records or mem in exc.target.parents or exc.target in pages:
                        raise
                    print(f"WARN {rel(page)} — missing historical evidence: {href}")
        except (ValueError, OSError) as exc:
            errors.append(rel(page) + " — " + str(exc))

    def require(source, target):
        count = links[source].count(target)
        if count != 1:
            errors.append(f"{rel(source)} must link to {rel(target)} exactly once (found {count})")

    newest = max((p.name for p in records), default=None)
    if not newest:
        errors.append("journal must have records")
    elif fields and newest[:10] > fields["Verified"]:
        print(f"WARN {rel(home)} — a journal record is newer than the Verified date")
    if v4:
        resource_links = list(destinations(fields.get("Resources", "")))
        for index, targets in resources.items():
            path = index.relative_to(mem).as_posix()
            if path not in resource_links:
                errors.append(f"{rel(home)} Resources must link directly to {path}")
            require(home, index)
            require(index, home)
            for target in sorted(targets):
                require(index, target)
        if len({p.name[:15] for p in records}) != len(records):
            errors.append("duplicate journal date and sequence")
        if newest and fields:
            latest = "journal/" + newest
            if list(destinations(fields["Latest"])) != [latest]:
                errors.append(f"{rel(home)} Latest must link directly to the newest record: {latest}")
    else:
        require(home, guide)
        require(shortcut, indexes[0])
        for index in indexes:
            require(home, index)
            require(index, home)
            for p in sorted(pages):
                if p != index and index.parent in p.parents:
                    require(index, p)
        dates = [p.name[:10] for p in links[indexes[0]] if p in records]
        if dates != sorted(dates, reverse=True):
            errors.append("journal must have records, newest date first")

    names = {"AGENTS.md", "CLAUDE.md"}.intersection(os.listdir(root))
    startup = {startup_file(root, name) for name in names}
    required = startup_file(root, args.startup) if args.startup else None
    if required:
        startup.add(required)
    blocks = set()
    for p in sorted(startup):
        data = p.read_text(encoding="utf-8-sig")
        count = data.count(START)
        if count != data.count(END) or count > 1 or (count and data.find(END) < data.find(START)):
            errors.append(rel(p) + " has duplicate or unpaired startup markers")
        elif count:
            block = data.split(START, 1)[1].split(END, 1)[0].strip()
            blocks.add(block)
            if not re.search(r"(?<![\w./-])" + re.escape(rel(home)) + r"(?![\w/-])", block):
                errors.append(rel(p) + " startup block needs the correct context path")
        elif p == required:
            errors.append(rel(p) + " is missing its requested startup block")
    if len(blocks) > 1:
        errors.append("conflicting startup blocks across instruction files")
    if errors:
        raise ValueError("\n".join(errors))
    print(f"PASS {rel(home)} | pages={len(pages)} | events={len(events)} | startup_blocks={len(blocks)}")
    print("Structural checks only. Review facts, permissions, confidentiality and handoff scope separately.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RecursionError) as error:
        raise SystemExit(f"FAIL {error}")
