"""Build editable Word documents with native fields and navigable fallback lists."""
import re

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION_START
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor
from docx.text.run import Run

from model import LINK, control_rows, finding_text, identity, reference_text, sorted_index


def element(tag, **attrs):
    node = OxmlElement(f"w:{tag}")
    for name, value in attrs.items():
        node.set(qn(f"w:{name}"), str(value))
    return node


def begin_field(paragraph, instruction):
    start = paragraph.add_run()
    start._r.append(element("fldChar", fldCharType="begin", dirty="true"))
    code = element("instrText")
    code.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    code.text = f" {instruction} "
    paragraph.add_run()._r.append(code)
    separator = paragraph.add_run()
    separator._r.append(element("fldChar", fldCharType="separate"))



def end_field(paragraph):
    paragraph.add_run()._r.append(element("fldChar", fldCharType="end"))


def field(paragraph, instruction, cached=""):
    begin_field(paragraph, instruction)
    if cached:
        paragraph.add_run(cached)
    end_field(paragraph)


def hyperlink(paragraph, label, target):
    link = element("hyperlink", anchor=target)
    run = element("r")
    properties = element("rPr")
    properties.append(element("color", val="285D79"))
    properties.append(element("u", val="single"))
    run.append(properties)
    Run(run, paragraph).text = label
    link.append(run)
    paragraph._p.append(link)


def configure_section(section, theme, orientation, fmt=None, first=None):
    section.orientation = WD_ORIENT.LANDSCAPE if orientation else WD_ORIENT.PORTRAIT
    section.page_width = Mm(297 if orientation else 210)
    section.page_height = Mm(210 if orientation else 297)
    section.left_margin = section.right_margin = section.top_margin = section.bottom_margin = Mm(theme["margin_mm"])
    section.header_distance = Mm(10)
    section.footer_distance = Mm(11)
    section.different_first_page_header_footer = False
    props = section._sectPr
    old = props.find(qn("w:pgNumType"))
    if old is not None:
        props.remove(old)
    if fmt:
        attrs = {"fmt": fmt}
        if first is not None:
            attrs["start"] = first
        props.insert_element_before(element("pgNumType", **attrs), "w:cols", "w:docGrid")


def render(data, path, theme):
    doc = Document()
    meta, targets = data["metadata"], data["_targets"]
    doc.core_properties.title = meta["title"]
    doc.core_properties.author = meta["author"]
    doc.core_properties.subject = meta["project"]
    doc.settings.element.append(element("updateFields", val="true"))
    doc.settings.odd_and_even_pages_header_footer = False
    bookmarks = {key: f"d_{index}" for index, key in enumerate(targets, 1)}
    key_ids = {key: str(index) for index, key in enumerate(targets, 1)}
    index_terms = {}
    for entry in sorted_index(data):
        for key in entry["targets"]:
            index_terms.setdefault(key, []).append(entry["term"])
    for style_name, size, color in (
        ("Normal", 10, "charcoal"), ("Title", 31, "navy"),
        ("Heading 1", 17, "navy"), ("Heading 2", 13, "navy"),
        ("Heading 3", 11, "navy"), ("Heading 4", 10, "navy"),
        ("Caption", 9, "navy"), ("Header", 8, "muted"), ("Footer", 8, "muted")
    ):
        style = doc.styles[style_name]
        style.font.name = theme["font"]
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(theme[color][1:])
        if style_name.startswith("Heading") or style_name in ("Title", "Caption"):
            style.paragraph_format.keep_with_next = True
    doc.styles["Footer"].paragraph_format.tab_stops.clear_all()
    for border in doc.styles["Title"].element.xpath("./w:pPr/w:pBdr/w:bottom"):
        border.set(qn("w:val"), "nil")
    doc.styles["Title"].font.bold = True
    doc.styles["Normal"].paragraph_format.space_after = Pt(6)
    doc.styles["Normal"].paragraph_format.line_spacing = 1.16
    front_style = doc.styles.add_style("Front Heading", WD_STYLE_TYPE.PARAGRAPH)
    front_style.base_style = doc.styles["Heading 1"]
    front_style.element.get_or_add_pPr().append(element("outlineLvl", val="9"))
    front_label = doc.styles.add_style("Front Label", WD_STYLE_TYPE.PARAGRAPH)
    front_label.base_style = front_style
    doc.styles["Caption"].font.italic = False

    def anchor(paragraph, key):
        paragraph._p.insert(1 if paragraph._p.pPr is not None else 0,
                            element("bookmarkStart", id=key_ids[key], name=bookmarks[key]))
        paragraph._p.append(element("bookmarkEnd", id=key_ids[key]))
        for term in index_terms.get(key, []):
            safe_term = term.replace("\\", "\\\\").replace('"', r'\"').replace(":", r"\:")
            field(paragraph, f'XE "{safe_term}"')
        return paragraph

    def heading(key, style="Front Heading"):
        return anchor(doc.add_paragraph(targets[key], style), key)

    def rich(paragraph, text):
        offset = 0
        for match in LINK.finditer(text):
            paragraph.add_run(text[offset:match.start()])
            label, key = match.groups()
            if label == targets[key]:
                field(paragraph, f"REF {bookmarks[key]} \\h", label)
            else:
                hyperlink(paragraph, label, bookmarks[key])
            offset = match.end()
        paragraph.add_run(text[offset:])

    def table(cols, rows):
        item = doc.add_table(rows=0, cols=len(cols))
        item.style = "Table Grid"
        item.autofit = False
        section = doc.sections[-1]
        width = (section.page_width - section.left_margin - section.right_margin) // len(cols)
        for column in item.columns:
            column.width = width
        for position, values in enumerate([cols, *rows]):
            row = item.add_row()
            properties = row._tr.get_or_add_trPr()
            properties.append(element("cantSplit"))
            if position == 0:
                properties.append(element("tblHeader"))
            for cell, value in zip(row.cells, values, strict=True):
                cell.width = width
                cell._tc.get_or_add_tcPr().append(
                    element("shd", fill=theme["navy" if position == 0 else "pale" if position % 2 == 0 else "white"][1:])
                )
                para = cell.paragraphs[0]
                rich(para, value)
                for run in para.runs:
                    run.font.size = Pt(9)
                    if position == 0:
                        run.font.bold = True
                        run.font.color.rgb = RGBColor.from_string(theme["white"][1:])
        return item

    def section(layout, fmt, first=None):
        current = doc.add_section(WD_SECTION_START.NEW_PAGE)
        configure_section(current, theme, layout, fmt, first)
        current.header.is_linked_to_previous = False
        current.footer.is_linked_to_previous = False
        current.header.paragraphs[0].text = meta["title"]
        footer = current.footer.paragraphs[0]
        width = current.page_width - current.left_margin - current.right_margin
        footer.paragraph_format.tab_stops.add_tab_stop(width, WD_TAB_ALIGNMENT.RIGHT)
        footer.add_run(identity(meta, data["sample"]) + "\t")
        field(footer, "PAGE")

    def navigation(entries, instruction=None):
        for position, (depth, key, label) in enumerate(entries):
            para = doc.add_paragraph()
            para.paragraph_format.left_indent = Mm(depth * 5)
            if instruction and position == 0:
                begin_field(para, instruction)
            hyperlink(para, label, bookmarks[key])
            if instruction and position == len(entries) - 1:
                end_field(para)

    configure_section(doc.sections[0], theme, False)
    cover = heading("cover", "Title")
    cover.paragraph_format.space_before = Mm(55)
    for key in ("organization", "project"):
        if meta[key] != "Not provided":
            doc.add_paragraph(meta[key])
    doc.add_paragraph(identity(meta, data["sample"]))
    doc.add_paragraph(f"{meta['status']}  •  {meta['updated']}")

    section(False, "lowerRoman", 1)
    heading("contents", "Front Label")
    front = [(0, key, targets[key]) for key in ("control", "figures", "tables", "appendices") if key in targets]
    body = [(depth - 1, key, label) for depth, key, label in data["_headings"]]
    back = [(0, key, targets[key]) for key in ("references", "abbreviations", "glossary", "subject-index") if key in targets]
    navigation(front + body + back, r'TOC \o "1-4" \h \z \t "Front Heading,1"')
    heading("control")
    table(["Field", "Value"], control_rows(meta))
    if data.get("revisions"):
        doc.add_paragraph("Revision history", "Front Label")
        table(["Revision", "Date", "Change"], data["revisions"])
    if data.get("approvals"):
        doc.add_paragraph("Approval record", "Front Label")
        columns = ("role", "name", "decision", "date", "record")
        table([key.title() for key in columns], [[item[key] for key in columns] for item in data["approvals"]])
    for key, entries in data["_lists"].items():
        if entries:
            heading(key)
            instruction = None
            if key != "appendices":
                sequence = "Figure" if key == "figures" else "Table"
                instruction = rf'TOC \h \z \c "{sequence}"'
            navigation([(0, anchor, label) for anchor, label in entries], instruction)


    wide = bool(data["sections"][0].get("landscape"))
    section(wide, "decimal", 1)
    for part, (depth, key, _) in zip(data["sections"], data["_headings"], strict=True):
        if depth == 1 and bool(part.get("landscape")) != wide:
            wide = bool(part.get("landscape"))
            section(wide, "decimal")
        heading(key, f"Heading {depth}")
        for block in part["blocks"]:
            kind = block["type"]
            if kind in ("paragraph", "finding"):
                rich(doc.add_paragraph(), finding_text(data, block) if kind == "finding" else block["text"])
            else:
                para = doc.add_paragraph(style="Caption")
                category = kind.title()
                para.add_run(f"{category} ")
                field(para, f"SEQ {category} \\* ARABIC", str(block["_number"]))
                para.add_run(f". {block['caption']}")
                anchor(para, block["id"])
                if kind == "table":
                    table(block["columns"], block["rows"])
                else:
                    from PIL import Image
                    with Image.open(block["_resolved"]) as image:
                        w, h = image.size
                    current = doc.sections[-1]
                    max_width = current.page_width - current.left_margin - current.right_margin
                    width = min(max_width, Mm(82) * w / h, Mm(w / 120 * 25.4))
                    pic = doc.add_picture(str(block["_resolved"]), width=int(width))
                    pic._inline.docPr.set("descr", block["alt"])
    if wide and any(key in targets for key in ("references", "abbreviations", "glossary", "subject-index")):
        section(False, "decimal")
    if data.get("evidence"):
        heading("references")
        for item in data["evidence"]:
            anchor(doc.add_paragraph(reference_text(item)), item["id"])
    for key in ("abbreviations", "glossary"):
        if data.get(key):
            heading(key)
            table(["Term", "Meaning"], sorted(data[key], key=lambda row: row[0].casefold()))
    if data.get("index"):
        heading("subject-index")
        entries = sorted_index(data)
        for position, entry in enumerate(entries):
            para = doc.add_paragraph()
            if position == 0:
                begin_field(para, r"INDEX \c 1")
            para.add_run(entry["term"] + "  ")
            for i, key in enumerate(entry["targets"]):
                if i:
                    para.add_run(", ")
                hyperlink(para, targets[key], bookmarks[key])
                para.add_run(" ")
                field(para, f"PAGEREF {bookmarks[key]} \\h")
            if position == len(entries) - 1:
                end_field(para)
    doc.save(path)
