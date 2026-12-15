#!/usr/bin/env python3
"""Generate Markdown, editable Word and paginated PDF from one report source."""
import argparse
from pathlib import Path
import shutil
import tempfile

from model import control_rows, finding_text, identity, load, reference_text, sorted_index, write_json


def markdown(data, destination):
    meta, targets = data["metadata"], data["_targets"]
    out = []

    def heading(key, level):
        out.extend([f'<a id="{key}"></a>', f"{'#' * level} {targets[key]}", ""])

    def links(entries):
        for key, label in entries:
            out.append(f"- [{label}](#{key})")
        out.append("")

    def table(cols, rows):
        def line(values):
            return "| " + " | ".join(value.replace("|", r"\|") for value in values) + " |"
        out.extend([line(cols), line(["---"] * len(cols)), *(line(row) for row in rows), ""])

    heading("cover", 1)
    out.extend([identity(meta, data["sample"]), ""])
    heading("contents", 2)
    links([("control", targets["control"])] + [
        (key, targets[key]) for key in data["_lists"] if key in targets
    ])
    for depth, key, label in data["_headings"]:
        out.append("  " * (depth - 1) + f"- [{label}](#{key})")
    links([(key, targets[key]) for key in ("references", "abbreviations", "glossary", "subject-index") if key in targets])
    heading("control", 2)
    table(["Field", "Value"], control_rows(meta))
    if data.get("revisions"):
        out.extend(["### Revision history", ""])
        table(["Revision", "Date", "Change"], data["revisions"])
    if data.get("approvals"):
        out.extend(["### Approval record", ""])
        columns = ("role", "name", "decision", "date", "record")
        table([key.title() for key in columns], [[item[key] for key in columns] for item in data["approvals"]])
    for key, entries in data["_lists"].items():
        if entries:
            heading(key, 2)
            links(entries)
    for section, (depth, key, _) in zip(data["sections"], data["_headings"], strict=True):
        heading(key, depth + 1)
        for block in section["blocks"]:
            kind = block["type"]
            if kind == "paragraph":
                out.extend([block["text"], ""])
            elif kind == "finding":
                out.extend([finding_text(data, block), ""])
            else:
                key = block["id"]
                out.extend([f'<a id="{key}"></a>', f"**{targets[key]}**", ""])
                if kind == "table":
                    table(block["columns"], block["rows"])
                else:
                    asset = f"media/{key}{block['_resolved'].suffix.lower()}"
                    target = destination.parent / asset
                    target.parent.mkdir(exist_ok=True)
                    shutil.copyfile(block["_resolved"], target)
                    out.extend([f"![{block['alt']}]({asset})", ""])
    if data.get("evidence"):
        heading("references", 2)
        for item in data["evidence"]:
            out.extend([f'<a id="{item["id"]}"></a>', reference_text(item), ""])
    for key in ("abbreviations", "glossary"):
        if data.get(key):
            heading(key, 2)
            table(["Term", "Meaning"], sorted(data[key], key=lambda row: row[0].casefold()))
    if data.get("index"):
        heading("subject-index", 2)
        for entry in sorted_index(data):
            references = ", ".join(f"[{targets[key]}](#{key})" for key in entry["targets"])
            out.append(f"- **{entry['term']}**. {references}")
    destination.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")


def generate(source, destination, formats, theme):
    data = load(source.resolve())
    destination = destination.resolve()
    destination.mkdir(parents=True, exist_ok=True)
    # Build and check all requested formats before replacing previously generated artifacts.
    with tempfile.TemporaryDirectory(prefix=".report-", dir=destination) as temporary:
        stage = Path(temporary)
        checks = {"warnings": data["_warnings"], "redactions": data["_redactions"], "formats": list(formats)}
        if "pdf" in formats:
            from render_document import render
            from validate_document import check_pdf
            manifest = render(data, stage / "report.pdf", theme)
            checks["pdf"] = check_pdf(stage / "report.pdf", manifest)
            write_json(stage / "pagination.json", manifest)
        if "docx" in formats:
            from word import render
            from validate_document import check_word
            render(data, stage / "report.docx", theme)
            checks["docx"] = check_word(stage / "report.docx")
        if "md" in formats:
            from validate_links import validate
            markdown(data, stage / "report.md")
            problems = validate(stage / "report.md", stage)
            if problems:
                raise ValueError("\n".join(problems))
        write_json(stage / "validation.json", checks)
        for item in sorted(stage.rglob("*")):
            if item.is_file():
                result = destination / item.relative_to(stage)
                result.parent.mkdir(parents=True, exist_ok=True)
                item.replace(result)
    return checks


def main():
    import json

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--formats", nargs="+", choices=("md", "docx", "pdf"), default=("md", "docx", "pdf"))
    parser.add_argument("--theme", type=Path, default=Path(__file__).resolve().parents[1] / "assets/themes/engineering.json")
    args = parser.parse_args()
    try:
        theme = json.loads(args.theme.read_text(encoding="utf-8"))
        result = generate(args.source, args.destination, args.formats, theme)
    except (KeyError, TypeError, ValueError, OSError) as error:
        parser.exit(2, f"Report generation failed: {error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
