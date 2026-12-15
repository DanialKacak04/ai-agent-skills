#!/usr/bin/env python3
"""Check local inline Markdown links, images and explicit or heading anchors."""
import argparse
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK = re.compile(r'!?\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|([^\s()]+))')
ANCHOR = re.compile(r'<(?:a|span)\s+(?:id|name)=["\']([^"\']+)["\']')
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$")


def body(path):
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        marker = re.match(r"^\s{0,3}([~\x60]{3,})", line)
        if marker:
            token = marker[1]
            if fence and token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            elif not fence:
                fence = token
            continue
        if fence is None:
            yield number, re.sub(r"(\x60+).*?\1", "", line)


def anchors(path):
    found = set()
    duplicates = set()
    heading_ids = set()
    for _, line in body(path):
        for explicit in ANCHOR.findall(line):
            if explicit in found:
                duplicates.add(explicit)
            found.add(explicit)
        match = HEADING.match(line)
        if match:
            base = re.sub(r"[^\w\- ]", "", match[1].lower()).replace(" ", "-")
            candidate, suffix = base, 0
            while candidate in heading_ids:
                suffix += 1
                candidate = f"{base}-{suffix}"
            heading_ids.add(candidate)
    return found | heading_ids, sorted(duplicates)


def validate(path, root):
    path, root = path.resolve(), root.resolve()
    own, duplicates = anchors(path)
    cache = {path: own}
    errors = [f"{path.name}: duplicate anchor {item}" for item in duplicates]
    for number, line in body(path):
        for match in LINK.finditer(line):
            raw = match[1] or match[2]
            parsed = urlsplit(raw)
            if parsed.scheme or parsed.netloc:
                if parsed.scheme not in ("https", "http", "mailto") and not (parsed.netloc and not parsed.scheme):
                    errors.append(f"{path.name}:{number}: unsupported URI scheme")
                continue
            target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
            if not target.is_relative_to(root) or not target.exists():
                errors.append(f"{path.name}:{number}: missing or outside root: {raw}")
                continue
            if parsed.fragment and target.suffix.lower() == ".md":
                if target not in cache:
                    cache[target] = anchors(target)[0]
                if unquote(parsed.fragment) not in cache[target]:
                    errors.append(f"{path.name}:{number}: missing anchor: {raw}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--root", type=Path)
    args = parser.parse_args()
    root = args.root or (args.path if args.path.is_dir() else args.path.parent)
    paths = args.path.rglob("*.md") if args.path.is_dir() else [args.path]
    errors = [issue for path in paths for issue in validate(path, root)]
    if errors:
        parser.exit(2, "\n".join(errors) + "\n")
    print("Local inline Markdown links passed.")


if __name__ == "__main__":
    main()
