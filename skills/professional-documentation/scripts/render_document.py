"""Paginate a report with embedded fonts, live links and multi-pass navigation."""
from functools import lru_cache
from pathlib import Path
from xml.sax.saxutils import escape

from matplotlib import font_manager
from PIL import Image as Raster
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Frame, Image, KeepTogether, LongTable, NextPageTemplate,
    PageBreak, PageTemplate, Paragraph, Spacer, TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

from model import LINK, control_rows, finding_text, identity, reference_text, sorted_index


def roman(number):
    result = []
    for value, letter in ((1000, "m"), (900, "cm"), (500, "d"), (400, "cd"),
                          (100, "c"), (90, "xc"), (50, "l"), (40, "xl"),
                          (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")):
        count, number = divmod(number, value)
        result.append(letter * count)
    return "".join(result)


@lru_cache
def font_family(family):
    for suffix, weight in (("", "normal"), ("-Bold", "bold")):
        filename = font_manager.findfont(
            font_manager.FontProperties(family=family, weight=weight), fallback_to_default=False
        )
        pdfmetrics.registerFont(TTFont(f"{family}{suffix}", filename))
    return family


def rich(text):
    parts = []
    offset = 0
    for match in LINK.finditer(text):
        parts.append(escape(text[offset:match.start()]))
        label, key = match.groups()
        parts.append(f'<link href="#{key}" color="#285D79">{escape(label)}</link>')
        offset = match.end()
    parts.append(escape(text[offset:]))
    return "".join(parts)


def index_label(data, entry, key):
    return entry["term"] if len(entry["targets"]) == 1 else f"{entry["term"]} — {data["_targets"][key]}"


class Navigation(TableOfContents):
    def __init__(self, key, *args, converged=None, **kwargs):
        super().__init__(*args, **kwargs)
        self._notifyKind = key
        self.converged = converged

    def beforeBuild(self):
        if self._notifyKind == "subject-index":
            self._entries.sort(key=lambda entry: entry[1].casefold())
        super().beforeBuild()

    def isSatisfied(self):
        if self._notifyKind == "subject-index":
            self._entries.sort(key=lambda entry: entry[1].casefold())
        return super().isSatisfied() and (self.converged is None or self.converged())


class Report(BaseDocTemplate):
    def __init__(self, path, data, theme):
        self.data = data
        self.theme = theme
        self.font = font_family(theme["font"])
        self.margin = theme["margin_mm"] * mm
        self.main_first = None
        self.last_page = None
        self.events = {}
        super().__init__(str(path), title=data["metadata"]["title"], author=data["metadata"]["author"])
        for name, size in (("cover", A4), ("pre", A4), ("main", A4), ("wide", landscape(A4))):
            width, height = size
            frame = Frame(self.margin, self.margin, width - 2 * self.margin,
                          height - 2 * self.margin, leftPadding=0, rightPadding=0,
                          topPadding=0, bottomPadding=0)
            self.addPageTemplates(PageTemplate(name, [frame], pagesize=size, onPage=self.decorate))

    def beforeDocument(self):
        self.events = {}
        if hasattr(self, "final_page_this_pass"):
            self.last_page = self.final_page_this_pass

    def afterPage(self):
        if self.pageTemplate.id in ("main", "wide"):
            self.final_page_this_pass = self.page

    def label(self, page):
        if page == 1:
            return "Cover"
        if self.main_first is None or page < self.main_first:
            return roman(page - 1)
        return str(page - self.main_first + 1)

    def decorate(self, canvas, doc):
        width, height = self.pageTemplate.pagesize
        kind = self.pageTemplate.id
        meta = self.data["metadata"]
        if kind == "cover":
            canvas.addPageLabel(0, prefix="Cover")
            canvas.setFillColor(self.theme["navy"])
            canvas.rect(0, height - 9 * mm, width, 9 * mm, fill=1, stroke=0)
            return
        if self.page == 2:
            canvas.addPageLabel(1, style="ROMAN_LOWER", start=1)
        if kind in ("main", "wide") and not any(
            event["kind"] == "section" for event in self.events.values()
        ):
            self.main_first = self.page
            canvas.addPageLabel(self.page - 1, style="ARABIC", start=1)
        canvas.setFont(self.font, 8)
        canvas.setFillColor(self.theme["muted"])
        title = meta["title"]
        while canvas.stringWidth(title, self.font, 8) > width - 2 * self.margin:
            title = title[:-2].rstrip("…") + "…"
        canvas.drawString(self.margin, height - self.margin + 12, title)
        canvas.setStrokeColor(self.theme["rule"])
        canvas.line(self.margin, self.margin - 6, width - self.margin, self.margin - 6)
        canvas.drawString(self.margin, self.margin - 20, identity(meta, self.data["sample"]))
        label = self.label(self.page)
        if self.data.get("page_total") and self.last_page is not None and kind in ("main", "wide"):
            label = f"{label} of {self.last_page - self.main_first + 1}"
        canvas.drawRightString(width - self.margin, self.margin - 20, label)

    def afterFlowable(self, flowable):
        event = getattr(flowable, "navigation", None)
        if not event:
            return
        key, label, kind, depth, outline = event
        height = self.pageTemplate.pagesize[1]
        top = self.frame._y + flowable.height
        self.events[key] = {"page": self.page, "label": label, "kind": kind, "depth": depth,
                            "y": height - top}
        self.canv.bookmarkHorizontalAbsolute(key, top)
        if outline:
            self.canv.addOutlineEntry(label, key, depth)
        if kind in ("section", "back", "front"):
            self.notify("contents", (depth, escape(label), self.page, key))
        if kind in ("figures", "tables"):
            self.notify(kind, (0, escape(label), self.page, key))
        if kind == "section" and any(anchor == key for anchor, _ in self.data["_lists"]["appendices"]):
            self.notify("appendices", (0, escape(label), self.page, key))
        for entry in sorted_index(self.data):
            if key in entry["targets"]:
                self.notify("subject-index", (0, escape(index_label(self.data, entry, key)), self.page, key))


def render(data, path, theme):
    doc = Report(path, data, theme)
    meta, targets = data["metadata"], data["_targets"]
    font = doc.font
    body = ParagraphStyle("Body", fontName=font, fontSize=10, leading=15,
                          textColor=theme["charcoal"], spaceAfter=7)
    heading = ParagraphStyle("Heading", parent=body, fontName=f"{font}-Bold",
                             textColor=theme["navy"], keepWithNext=True,
                             fontSize=17, leading=22, spaceBefore=13, spaceAfter=7)
    sub = ParagraphStyle("Subheading", parent=heading, fontSize=12, leading=16, spaceBefore=9)
    title = ParagraphStyle("Cover title", parent=heading, fontSize=32, leading=39, spaceAfter=19)
    small = ParagraphStyle("Small", parent=body, fontSize=9, leading=12)
    caption = ParagraphStyle("Caption", parent=small, fontName=f"{font}-Bold",
                             keepWithNext=True, textColor=theme["navy"])
    header_cell = ParagraphStyle("Table header", parent=small, fontName=f"{font}-Bold",
                                 textColor=colors.white)
    story = []
    authored_links = []

    def content(text):
        authored_links.extend(LINK.findall(text))
        return rich(text)

    def tagged(key, style, kind, depth=0, outline=True):
        item = Paragraph(escape(targets[key]), style)
        item.navigation = (key, targets[key], kind, depth, outline)
        return item

    def table(columns, rows, widths=None):
        cells = [[Paragraph(content(cell), header_cell) for cell in columns]]
        cells.extend([Paragraph(content(cell), small) for cell in row] for row in rows)
        item = LongTable(cells, colWidths=widths, repeatRows=1, hAlign="LEFT")
        item.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), theme["navy"]),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [theme["white"], theme["pale"]]),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LINEBELOW", (0, 0), (-1, -1), 0.4, theme["rule"]),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]))
        return item

    def index(key):
        styles = [ParagraphStyle(f"{key}-{level}", parent=small, leftIndent=12 * level,
                                 rightIndent=42, leading=15, spaceBefore=0) for level in range(4)]
        converged = None
        if key == "contents" and data.get("page_total"):
            converged = lambda: doc.last_page == doc.final_page_this_pass
        return Navigation(key, levelStyles=styles, dotsMinLevel=0, formatter=doc.label,
                          converged=converged)

    def switch(name):
        story.extend([NextPageTemplate(name), PageBreak()])

    story.extend([Spacer(1, 50 * mm), tagged("cover", title, "cover")])
    story.extend(Paragraph(escape(meta[key]), body) for key in ("organization", "project")
                 if meta[key] != "Not provided")
    story.extend([Spacer(1, 12 * mm), Paragraph(escape(identity(meta, data["sample"])), caption),
                  Paragraph(escape(f"{meta['status']}  •  {meta['updated']}"), small)])
    switch("pre")
    story.extend([tagged("contents", heading, "navigation"), index("contents"),
                  tagged("control", heading, "front")])
    narrow = A4[0] - 2 * doc.margin
    story.append(table(["Field", "Value"], control_rows(meta), [narrow * 0.31, narrow * 0.69]))
    if data.get("revisions"):
        story.extend([Paragraph("Revision history", sub),
                      table(["Revision", "Date", "Change"], data["revisions"],
                            [narrow * 0.15, narrow * 0.21, narrow * 0.64])])
    if data.get("approvals"):
        story.extend([Paragraph("Approval record", sub),
                      table(["Role", "Name", "Decision", "Date", "Record"],
                            [[item[field] for field in ("role", "name", "decision", "date", "record")]
                             for item in data["approvals"]], [narrow * ratio for ratio in (.15, .19, .2, .17, .29)])])
    for key, entries in data["_lists"].items():
        if entries:
            story.extend([tagged(key, heading, "front"), index(key)])

    current = "wide" if data["sections"][0].get("landscape") else "main"
    switch(current)
    for section, (depth, key, _) in zip(data["sections"], data["_headings"], strict=True):
        if depth == 1:
            page_kind = "wide" if section.get("landscape") else "main"
            if page_kind != current:
                switch(page_kind)
                current = page_kind
        usable = (landscape(A4)[0] if current == "wide" else A4[0]) - 2 * doc.margin
        story.append(tagged(key, heading if depth == 1 else sub, "section", depth - 1))
        for block in section["blocks"]:
            kind = block["type"]
            if kind == "paragraph":
                story.append(Paragraph(content(block["text"]), body))
            elif kind == "finding":
                story.append(Paragraph(content(finding_text(data, block)), body))
            elif kind == "table":
                story.extend([tagged(block["id"], caption, "tables", outline=False),
                              table(block["columns"], block["rows"], [usable / len(block["columns"])] * len(block["columns"])),
                              Spacer(1, 9)])
            elif kind == "figure":
                with Raster.open(block["_resolved"]) as raster:
                    pixel_width, pixel_height = raster.size
                scale = min(usable / pixel_width, 82 * mm / pixel_height, 72 / 120)
                img = Image(str(block["_resolved"]), width=pixel_width * scale, height=pixel_height * scale)
                story.extend([KeepTogether([tagged(block["id"], caption, "figures", outline=False), img]),
                              Spacer(1, 9)])

    if current == "wide" and any(key in targets for key in ("references", "abbreviations", "glossary", "subject-index")):
        switch("main")
    if data.get("evidence"):
        story.append(tagged("references", heading, "back"))
        for item in data["evidence"]:
            paragraph = Paragraph(escape(reference_text(item)), small)
            paragraph.navigation = (item["id"], reference_text(item), "evidence", 0, False)
            story.append(paragraph)
    for key in ("abbreviations", "glossary"):
        if data.get(key):
            story.extend([tagged(key, heading, "back"),
                          table(["Term", "Meaning"], sorted(data[key], key=lambda row: row[0].casefold()),
                                [narrow * 0.28, narrow * 0.72])])
    if data.get("index"):
        story.extend([tagged("subject-index", heading, "back"), index("subject-index")])
    doc.multiBuild(story, maxPasses=12)
    return {
        "main_first": doc.main_first, "anchors": doc.events, "page_total": data.get("page_total", False),
        "indexes": {
            "contents": [[event["label"], key] for key, event in doc.events.items()
                         if event["kind"] in ("section", "back", "front")],
            **{key: [[label, anchor] for anchor, label in entries] for key, entries in data["_lists"].items() if entries},
            **({"subject-index": [[index_label(data, entry, anchor), anchor] for entry in sorted_index(data) for anchor in entry["targets"]]}
               if data.get("index") else {}),
        },
        "authored_links": authored_links,
        "layout": {"margin_pt": doc.margin, "font": doc.font},
        "visual_inspection": "Required. Automated checks do not establish visual approval.",
    }
