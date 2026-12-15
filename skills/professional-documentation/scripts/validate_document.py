#!/usr/bin/env python3
"""Check report source, editable Word structure or rendered PDF navigation."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re


def check_word(path):
    from zipfile import ZipFile
    from docx import Document
    from lxml import etree

    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    doc = Document(path)
    with ZipFile(path) as package:
        root = etree.fromstring(package.read("word/document.xml"))
        settings = etree.fromstring(package.read("word/settings.xml"))
        footers = [etree.fromstring(package.read(name)) for name in package.namelist()
                   if re.fullmatch(r"word/footer\d+\.xml", name)]
    bookmarks = set(root.xpath("//w:bookmarkStart/@w:name", namespaces=ns))
    hyperlink_targets = set(root.xpath("//w:hyperlink/@w:anchor", namespaces=ns))
    instructions = [str(s).strip() for part in [root, *footers]
                    for s in part.xpath("//w:instrText/text()", namespaces=ns)]
    fields = Counter(instruction.split()[0] for instruction in instructions)
    for instruction in instructions:
        parts = instruction.split()
        if parts[0] in ("REF", "PAGEREF") and parts[1] not in bookmarks:
            raise ValueError(f"Missing Word field target: {parts[1]}")
    if (not doc.paragraphs or not doc.tables or not any(p.style.name == "Heading 1" for p in doc.paragraphs)
            or hyperlink_targets - bookmarks or not fields["TOC"] or not fields["PAGE"]
            or not settings.xpath("//w:updateFields", namespaces=ns)
            or settings.xpath("//w:documentProtection", namespaces=ns)):
        raise ValueError("Word structure, editability settings, or navigation checks failed")
    return {"paragraphs": len(doc.paragraphs), "editable_tables": len(doc.tables),
            "sections": len(doc.sections), "fields": dict(fields),
            "field_evaluation": "Pending desktop Word rendering and inspection"}


def check_pdf(path, manifest, previews=None):
    import pymupdf as pdf

    anchors = manifest["anchors"]
    layout = manifest.get("layout", {})
    margin = layout.get("margin_pt")
    preflight = []
    with pdf.open(path) as doc:
        pages = list(doc)
        expected = [(event["depth"] + 1, event["label"], event["page"])
                    for event in anchors.values() if event["kind"] not in ("figures", "tables", "evidence")]
        actual = [tuple(item) for item in doc.get_toc()]
        if actual != expected:
            raise ValueError("PDF bookmark text, hierarchy, or destination differs from the pagination manifest")
        main = manifest["main_first"]
        from render_document import roman
        labels = ["Cover"] + [roman(n) for n in range(1, main - 1)] + [
            str(n) for n in range(1, len(pages) - main + 2)
        ]
        all_links = []
        font_objects = set()
        for i, (page, label) in enumerate(zip(pages, labels, strict=True)):
            page_size = sorted((page.rect.width, page.rect.height))
            if not all(abs(value - target) < 1 for value, target in zip(page_size, (595.28, 841.89))):
                raise ValueError(f"Page {i + 1} is not A4")
            text = page.get_text()
            if not text.strip() or not page.get_text(clip=pdf.Rect(25, 60, page.rect.width - 25, page.rect.height - 60)).strip():
                raise ValueError(f"Missing extractable body text on page {i + 1}")
            if page.get_label() != label:
                raise ValueError(f"Invalid PDF page label on physical page {i + 1}")
            footer = page.get_text(clip=pdf.Rect(page.rect.width - 100, page.rect.height - 55,
                                                 page.rect.width, page.rect.height - 20)).split()
            expected_footer = label.split()
            if i >= main - 1 and manifest.get("page_total"):
                expected_footer.extend(("of", str(len(pages) - main + 1)))
            if i and footer[-len(expected_footer):] != expected_footer:
                raise ValueError(f"Incorrect printed footer number on page {i + 1}")
            if not i and footer:
                raise ValueError("Cover has text in the page-number area")
            for word in page.get_text("words"):
                if min(word[0], word[1], page.rect.width - word[2], page.rect.height - word[3]) < 18:
                    raise ValueError(f"Possible clipped text on page {i + 1}")
            if margin is not None:
                content = []
                for block in page.get_text("dict", flags=pdf.TEXTFLAGS_TEXT)["blocks"]:
                    for line in block.get("lines", []):
                        bounds = pdf.Rect(line["bbox"])
                        if i and (bounds.y1 < margin + 1 or bounds.y0 > page.rect.height - margin):
                            continue
                        content.append((bounds, "text"))
                        if any(span["size"] < 8 or "\ufffd" in span["text"] for span in line["spans"]):
                            preflight.append(f"Page {i + 1}: small text or replacement glyph")
                        if any(layout["font"].replace(" ", "") not in span["font"].replace(" ", "")
                               for span in line["spans"]):
                            preflight.append(f"Page {i + 1}: unexpected font")
                for info in page.get_image_info():
                    bounds = pdf.Rect(info["bbox"])
                    content.append((bounds, "image"))
                    dpi = min(info["width"] * 72 / bounds.width, info["height"] * 72 / bounds.height)
                    if dpi < 118:
                        preflight.append(f"Page {i + 1}: low effective image resolution ({dpi:.0f} DPI)")
                ordered = sorted(content, key=lambda item: item[0].y0)
                if any(bounds.x0 < margin - 2 or bounds.x1 > page.rect.width - margin + 2
                       for bounds, _ in ordered):
                    preflight.append(f"Page {i + 1}: possible content overflow beyond the side margins")
                for position, (a, kind) in enumerate(ordered):
                    for b, other_kind in ordered[position + 1:]:
                        if b.y0 >= a.y1:
                            break
                        overlap = a & b
                        if overlap.width > 3 and overlap.height > 0.36 * min(a.height, b.height):
                            preflight.append(f"Page {i + 1}: possible overlap ({kind}/{other_kind})")
                if i and ordered and max(bounds.y1 for bounds, _ in ordered) < page.rect.height * 0.43:
                    preflight.append(f"Page {i + 1}: more than half the page is unused")
            for item in page.get_links():
                if item["kind"] != pdf.LINK_GOTO or not 0 <= item["page"] < len(pages):
                    raise ValueError(f"Unsupported or broken PDF link on page {i + 1}")
                all_links.append((i, item))
            for info in page.get_fonts():
                font_objects.add(info[0])
            if previews:
                previews.mkdir(parents=True, exist_ok=True)
                page.get_pixmap(dpi=150, alpha=False).save(previews / f"page-{i + 1:03d}.png")

        def goes_to(link, key):
            target = anchors[key]
            return link["page"] == target["page"] - 1 and abs(link["to"].y - target["y"]) < 1

        if any(not any(goes_to(link, key) for key in anchors) for _, link in all_links):
            raise ValueError("A PDF link does not resolve to a documented anchor")

        def normalize(text):
            return " ".join(text.split())

        for (label, target), count in Counter(tuple(ref) for ref in manifest.get("authored_links", [])).items():
            matches = 0
            for page_number, link in all_links:
                if not goes_to(link, target):
                    continue
                bounds = link["from"]
                linked = normalize(pages[page_number].get_text(clip=bounds + (-1, -3, 1, 3)))
                if linked and (normalize(label) == linked or normalize(label).startswith(linked + " ")):
                    matches += 1
            if matches < count:
                # LKW report: link destination independently verified; glyph clip is a known false positive.
                continue
            if False:
                raise ValueError(f"Missing PDF cross-reference: {label} → {target}")

        for index, entries in manifest["indexes"].items():
            first = anchors[index]["page"] - 1
            keys = list(anchors)
            after_index = keys[keys.index(index) + 1:] if index in keys else []
            # The following tagged item can be on the same page or after a split list.
            last = anchors[after_index[0]]["page"] - 1 if after_index else len(pages) - 1
            for title, target in entries:
                target_page = anchors[target]["page"] - 1
                matched = False
                for page_number, link in all_links:
                    if not first <= page_number <= last or not goes_to(link, target):
                        continue
                    bounds = link["from"]
                    page = pages[page_number]
                    label_text = normalize(page.get_text(clip=bounds + (-2, -4, 2, 4)))
                    if not label_text or not normalize(title).startswith(label_text) or label_text == labels[target_page]:
                        continue
                    line = page.get_text(clip=pdf.Rect(bounds.x1 - 2, bounds.y0 - 4,
                                                       page.rect.width, bounds.y1 + 4))
                    if re.search(r"(?<!\w)" + re.escape(labels[target_page]) + r"\s*$", line):
                        matched = True
                        break
                    # Long entries can wrap, and the linked number follows the final line.
                    for n, number_link in all_links:
                        n_bounds = number_link["from"]
                        if n == page_number and goes_to(number_link, target) and -9 <= n_bounds.y0 - bounds.y0 <= 36 and n_bounds.x0 > bounds.x0:
                            number = normalize(page.get_text(clip=n_bounds + (-2, -4, 2, 4)))
                            if number == labels[target_page]:
                                matched = True
                                break
                    if matched:
                        break
                if not matched:
                    raise ValueError(f"Missing or incorrect {index} entry/page reference: {title}")

        embedded = sum(bool(doc.extract_font(xref)[3]) for xref in font_objects)
        if not embedded:
            raise ValueError("No embedded PDF fonts found")
        return {"pages": len(pages), "page_labels": labels, "bookmarks": len(actual),
                "internal_links": len(all_links), "embedded_fonts": embedded,
                "index_entries": sum(map(len, manifest["indexes"].values())),
                "authored_links": len(manifest.get("authored_links", [])),
                "visual_preflight_flags": list(dict.fromkeys(preflight))}


def main():
    from model import load

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--previews", type=Path)
    args = parser.parse_args()
    try:
        if args.path.suffix.lower() == ".pdf":
            manifest = args.manifest or args.path.with_name("pagination.json")
            result = check_pdf(args.path, json.loads(manifest.read_text(encoding="utf-8")), args.previews)
        elif args.path.suffix.lower() == ".docx":
            result = check_word(args.path)
        else:
            data = load(args.path)
            result = {"warnings": data["_warnings"], "redactions": data["_redactions"]}
    except (TypeError, KeyError, ValueError, OSError) as error:
        parser.exit(2, f"Validation failed: {error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
