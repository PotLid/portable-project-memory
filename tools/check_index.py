"""Portable project memory v2. Run from the selected project root. Python 3.9+."""
import argparse
import datetime
import os
import re
import stat
from pathlib import Path
from urllib.parse import unquote

MARK = "<!-- portable-project-memory:v2 -->"
START, END = "<!-- project-memory:start -->", "<!-- project-memory:end -->"
DOMAINS = ("journal", "knowledge", "catalogue", "references")
FIELDS = ("Project", "Verified", "Scope", "Objective", "Result", "Open", "Next", "Index")


def redirected(p):
    attrs = getattr(p.lstat(), "st_file_attributes", 0)
    return p.is_symlink() or bool(attrs & stat.FILE_ATTRIBUTE_REPARSE_POINT)


def local_file(root, base, path):
    """Walk components before opening. Never probe a target beyond the project."""
    if not path or path.startswith("/") or any(c in path for c in ("\\", ":", "\x00")):
        raise ValueError("use a project-relative file path with forward slashes")
    p = base
    for part in path.split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            if p == root:
                raise ValueError("path leaves project")
            p = p.parent
            continue
        if not p.is_dir() or part not in os.listdir(p):
            raise ValueError("missing file or incorrect case")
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


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--startup", help="require one startup block in this project-relative file")
    args = cli.parse_args()
    root = Path.cwd().resolve()
    candidates = []
    for rel in ("CONTEXT_INDEX.md", "project-memory/CONTEXT_INDEX.md"):
        try:
            page = local_file(root, root, rel)
        except ValueError:
            continue
        with page.open(encoding="utf-8-sig", errors="replace") as stream:
            if stream.readline(256).strip() == MARK:
                candidates.append(page)
    if len(candidates) != 1:
        raise ValueError("expected exactly one marked v2 context at root or in project-memory/")
    home = candidates[0]
    layout = home.parent
    mem, shortcut = layout / "memory", layout / "JOURNAL.md"
    guide = mem / "README.md"
    indexes = [mem / name / "INDEX.md" for name in DOMAINS]
    pages = {home, shortcut, guide, *indexes}
    pages.update(mem / "knowledge" / (s + ".md") for s in ("decisions", "lessons", "user-rules"))
    pages.update(mem / "catalogue" / (s + ".md") for s in ("fixtures", "tools"))
    errors, links, events, records = [], {}, set(), set()
    rel = lambda p: p.relative_to(root).as_posix()

    def walk(folder):
        if redirected(folder) or not folder.is_dir():
            raise ValueError("expected a local directory: " + rel(folder))
        for p in folder.iterdir():
            if redirected(p):
                errors.append(rel(p) + " is redirected")
            elif p.is_dir():
                walk(p)
            elif p.suffix.lower() == ".md":
                pages.add(p)

    walk(mem)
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
                fields = sections(body, FIELDS)
                if not date_ok(fields["Verified"]):
                    raise ValueError("Verified must contain only an ISO calendar date")
                if len(text.split()) > 300:
                    raise ValueError("context exceeds 300 whitespace-separated words")
            elif page not in {guide, shortcut, *indexes}:
                domain = page.relative_to(mem).parts[0]
                if domain not in DOMAINS:
                    raise ValueError("page outside the four topic folders")
                if domain == "journal":
                    if page.parent != mem / "journal" / "records" or not re.fullmatch(
                            r"\d{4}-\d{2}-\d{2}_[a-z0-9][a-z0-9-]*\.md", page.name
                    ) or not date_ok(page.name[:10]):
                        raise ValueError("use journal/records/<ISO date>_<lowercase-slug>.md")
                    if not re.search(r"(?m)^#\s+\S", body):
                        raise ValueError("missing record title")
                    sections(body, ("Evidence", "Decision and limits"))
                    keys = re.findall(r"(?m)^<!-- event:([a-z0-9][a-z0-9._-]*) -->[ \t]*$", text)
                    if len(keys) != 1 or keys[0] in events:
                        raise ValueError("missing, invalid or duplicate event ID")
                    events.add(keys[0])
                    records.add(page)
            for href in destinations(body):
                if href.startswith("#") or re.match(r"(?i)^(?:https?://|mailto:)", href):
                    continue
                path = unquote(href.split("#", 1)[0], errors="strict")
                if not path or re.search(r"\s|\?", href.split("#", 1)[0]):
                    raise ValueError("use simple inline links and encode spaces as %20")
                links[page].append(local_file(root, page.parent, path))
        except (ValueError, OSError) as exc:
            errors.append(rel(page) + " — " + str(exc))

    def require(source, target):
        count = links[source].count(target)
        if count != 1:
            errors.append(f"{rel(source)} must link to {rel(target)} exactly once (found {count})")

    require(home, guide)
    require(shortcut, indexes[0])
    for index in indexes:
        require(home, index)
        require(index, home)
        for p in sorted(pages):
            if p != index and index.parent in p.parents:
                require(index, p)
    dates = [p.name[:10] for p in links[indexes[0]] if p in records]
    if not records or dates != sorted(dates, reverse=True):
        errors.append("journal must have records, newest date first")

    startup = set()
    if args.startup:
        startup.add(local_file(root, root, args.startup))
    for name in ("AGENTS.md", "CLAUDE.md"):
        if name in os.listdir(root):
            startup.add(local_file(root, root, name))
    blocks = 0
    for p in sorted(startup):
        data = p.read_text(encoding="utf-8-sig")
        count = data.count(START)
        blocks += count
        if count != data.count(END) or count > 1 or (count and data.find(END) < data.find(START)):
            errors.append(rel(p) + " has duplicate or unpaired startup markers")
        elif count:
            block = data.split(START, 1)[1].split(END, 1)[0]
            if not re.search(r"(?<![\w./-])" + re.escape(rel(home)) + r"(?![\w/-])", block):
                errors.append(rel(p) + " startup block needs the correct context path")
        elif args.startup and p == local_file(root, root, args.startup):
            errors.append(rel(p) + " is missing its requested startup block")
    if blocks > 1:
        errors.append("more than one startup block across instruction files")
    if errors:
        raise ValueError("\n".join(errors))
    print(f"PASS {rel(home)} | pages={len(pages)} | events={len(events)} | startup_blocks={blocks}")
    print("Structural checks only. Review facts, permissions, confidentiality and handoff scope separately.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RecursionError) as error:
        raise SystemExit(f"FAIL {error}")
