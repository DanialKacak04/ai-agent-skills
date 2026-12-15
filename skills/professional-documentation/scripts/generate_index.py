#!/usr/bin/env python3
"""Update a docs index from an explicit, curated JSON inventory."""
import argparse
from datetime import date
import json
from pathlib import Path
import re
import tempfile
from urllib.parse import quote

from model import STATUSES, clean, nonempty

START = "<!-- professional-documentation:index:start -->"
END = "<!-- professional-documentation:index:end -->"


def update(root, inventory, output):
    output_root = output.parent.resolve()
    if root.resolve() != output_root:
        raise ValueError("Index must be stored in the documentation root")
    entries = clean(json.loads(inventory.read_text(encoding="utf-8")), [0])
    tracked = set()
    for entry in entries:
        path = Path(entry["path"])
        absolute = (root / path).resolve()
        if (path.is_absolute() or ".." in path.parts or absolute == output.resolve()
                or not absolute.is_relative_to(output_root) or not absolute.is_file() or path.as_posix() in tracked):
            raise ValueError(f"Invalid or duplicate document path: {path}")
        tracked.add(path.as_posix())
        for key in ("title", "description"):
            nonempty(entry[key], key)
        if entry["status"] not in STATUSES:
            raise ValueError(f"Invalid status: {path}")
        date.fromisoformat(entry["updated"])
        for tag in entry.get("tags", []):
            nonempty(tag, "Tag")
    for entry in entries:
        if set(entry.get("related", [])) - tracked:
            raise ValueError(f"Unknown related document for {entry['path']}")

    def cell(value):
        return re.sub(r"([|\[\]<>*_\x60\\])", r"\\\1", value)

    generated = [START, "", "| Title | Path | Description | Status | Last updated | Tags | Related |",
                 "| --- | --- | --- | --- | --- | --- | --- |"]
    for entry in sorted(entries, key=lambda item: (item["title"].casefold(), item["path"])):
        row = [cell(entry["title"]), f"[{cell(entry['path'])}]({quote(entry['path'])})",
               cell(entry["description"]), entry["status"], entry["updated"],
               ", ".join(map(cell, entry.get("tags", []))),
               ", ".join(f"[{cell(item)}]({quote(item)})" for item in entry.get("related", []))]
        generated.append("| " + " | ".join(row) + " |")
    generated.extend(["", END])
    existing = output.read_text(encoding="utf-8") if output.exists() else "# Documentation index\n\nRead the documents relevant to the current task.\n"
    if existing.count(START) or existing.count(END):
        if existing.count(START) != 1 or existing.count(END) != 1 or existing.index(START) > existing.index(END):
            raise ValueError("Index markers are incomplete or duplicated")
        after = existing.index(END) + len(END)
        content = existing[:existing.index(START)] + "\n".join(generated) + existing[after:]
    else:
        content = existing.rstrip() + "\n\n" + "\n".join(generated) + "\n"
    if content != existing:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=output.parent, delete=False) as temp:
            temp.write(content)
        Path(temp.name).replace(output)
    return len(entries)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("--output-name", default="INDEX.md")
    args = parser.parse_args()
    try:
        count = update(args.root, args.inventory, args.root / args.output_name)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"Index generation failed: {error}\n")
    print(f"Indexed {count} document(s).")


if __name__ == "__main__":
    main()
