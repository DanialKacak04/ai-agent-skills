"""Regression coverage for safety, structure and repeatable document updates."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL / "scripts"))
from generate_charts import render as chart
from generate_index import START, update
from generate_report import generate
from model import load
from validate_document import check_pdf, check_word
from validate_links import validate

FIXTURES = SKILL / "tests/fixtures"
THEME = json.loads((SKILL / "assets/themes/engineering.json").read_text(encoding="utf-8"))


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.source = self.root / "source.json"
        self.base = json.loads((FIXTURES / "incident.json").read_text(encoding="utf-8"))

    def write(self, data):
        self.source.write_text(json.dumps(data), encoding="utf-8")

    def test_missing_evidence_cannot_verify_a_finding(self):
        self.base["sections"][0]["blocks"][0]["evidence"] = []
        self.write(self.base)
        with self.assertRaisesRegex(ValueError, "Verified finding requires evidence"):
            load(self.source)

    def test_unverified_findings_disclose_missing_evidence(self):
        finding = self.base["sections"][0]["blocks"][0]
        finding.update(state="unverified", evidence=[])
        self.write(self.base)
        out = self.root / "output"
        checks = generate(self.source, out, ("md",), THEME)
        self.assertIn("Unverified finding in impact", checks["warnings"])
        self.assertIn("Unverified.", (out / "report.md").read_text(encoding="utf-8"))

    def test_redaction_across_exported_formats(self):
        import pymupdf
        from docx import Document

        sentinel = "fixture-secret-7v1-avoid-publication"
        self.base["sections"][0]["blocks"][0]["text"] += f" password={sentinel}"
        self.base["evidence"][0]["locator"] += f" Bearer {sentinel}"
        self.write(self.base)
        out = self.root / "output"
        checks = generate(self.source, out, ("md", "docx", "pdf"), THEME)
        self.assertEqual(checks["redactions"], 2)
        with pymupdf.open(out / "report.pdf") as document:
            pdf_text = " ".join(page.get_text() for page in document)
        word_text = " ".join(p.text for p in Document(out / "report.docx").paragraphs)
        for text in ((out / "report.md").read_text(encoding="utf-8"), pdf_text, word_text):
            self.assertNotIn(sentinel, text)
            self.assertGreaterEqual(text.count("[REDACTED]"), 2)

    def test_invalid_reference_does_not_replace_a_previous_report(self):
        self.write(self.base)
        out = self.root / "output"
        generate(self.source, out, ("md",), THEME)
        path = out / "report.md"
        original = path.read_bytes()
        self.base["sections"][0]["blocks"][0]["text"] += " [bad](#missing)"
        self.write(self.base)
        with self.assertRaisesRegex(ValueError, "Unknown cross-reference"):
            generate(self.source, out, ("md",), THEME)
        self.assertEqual(path.read_bytes(), original)

    def test_repeated_updates_replace_previous_content(self):
        self.write(self.base)
        out = self.root / "output"
        generated = out / "report.md"
        generate(self.source, out, ("md",), THEME)
        self.base["sections"][0]["blocks"][0]["text"] = "Replacement finding."
        self.write(self.base)
        generate(self.source, out, ("md",), THEME)
        current = generated.read_bytes()
        generate(self.source, out, ("md",), THEME)
        self.assertEqual(generated.read_bytes(), current)
        self.assertEqual(current.count(b"Replacement finding."), 1)
        self.assertNotIn(b"seven minutes", current)

    def test_index_update_preserves_text_and_is_idempotent(self):
        document = self.root / "Project State.md"
        document.write_text("# Checkpoint\n", encoding="utf-8")
        index = self.root / "INDEX.md"
        index.write_text("# Existing index\n\nOwner notes stay here.\n", encoding="utf-8")
        catalog = self.root / "catalog.json"
        catalog.write_text(json.dumps([{"title": "Project state", "path": document.name,
                                       "description": "Current verified checkpoint",
                                       "status": "Draft", "updated": "2026-12-08",
                                       "tags": ["handover"]}]), encoding="utf-8")
        self.assertEqual(update(self.root, catalog, index), 1)
        initial = index.read_bytes()
        self.assertEqual(update(self.root, catalog, index), 1)
        self.assertEqual(initial, index.read_bytes())
        self.assertIn(b"Owner notes stay here.", initial)
        self.assertEqual(initial.count(START.encode()), 1)
        self.assertFalse(validate(index, self.root))

    def test_missing_markdown_links_and_duplicate_anchors_fail(self):
        self.source = self.source.with_suffix(".md")
        self.source.write_text('<a id="ref"></a>\n<a id="ref"></a>\n[Missing](a.md#x)\n[Bad](#other)\n', encoding="utf-8")
        self.assertEqual(len(validate(self.source, self.root)), 3)

    def test_pdf_navigation_rejects_wrong_page_and_missing_destination(self):
        self.write(self.base)
        out = self.root / "output"
        generate(self.source, out, ("pdf",), THEME)
        path = out / "report.pdf"
        manifest = json.loads((out / "pagination.json").read_text(encoding="utf-8"))
        baseline = check_pdf(path, manifest)
        self.assertEqual(baseline["page_labels"], ["Cover", "i", "1"])
        modified = copy.deepcopy(manifest)
        modified["anchors"]["impact"]["page"] = 2
        with self.assertRaisesRegex(ValueError, "bookmark"):
            check_pdf(path, modified)
        manifest["anchors"]["e-01"]["y"] += 100
        with self.assertRaisesRegex(ValueError, "documented anchor"):
            check_pdf(path, manifest)

    def test_optional_approval_record_and_total(self):
        self.base["page_total"] = True
        self.base["approvals"] = [{"role": "Reviewer", "name": "Not provided",
                                   "decision": "Pending", "date": "2026-12-08",
                                   "record": "Synthetic workflow test only"}]
        self.write(self.base)
        output = self.root / "output"
        result = generate(self.source, output, ("md", "docx", "pdf"), THEME)
        self.assertTrue(result["pdf"]["pages"] >= 3)
        self.assertIn("Approval record", (output / "report.md").read_text(encoding="utf-8"))

    def test_word_roundtrip_is_editable(self):
        from docx import Document

        self.write(self.base)
        output = self.root / "output"
        generate(self.source, output, ("docx",), THEME)
        path = output / "report.docx"
        doc = Document(path)
        doc.add_paragraph("Round-trip edit")
        doc.tables[0].cell(1, 1).text = "EDIT-001"
        edited = output / "edited.docx"
        doc.save(edited)
        self.assertGreater(check_word(edited)["editable_tables"], 0)
        reopened = Document(edited)
        self.assertEqual(reopened.paragraphs[-1].text, "Round-trip edit")
        self.assertEqual(reopened.tables[0].cell(1, 1).text, "EDIT-001")

    def test_chart_requires_explicit_permission_for_missing_data(self):
        csv = self.root / "metrics.csv"
        csv.write_text("interval,cpu\n1,30\n2,\n3,45\n", encoding="utf-8")
        spec = self.root / "chart.json"
        spec.write_bytes((FIXTURES / "cpu-chart.json").read_bytes())
        output = self.root / "chart.png"
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            chart(csv, spec, output)
        settings = json.loads(spec.read_text())
        settings["allow_missing"] = True
        spec.write_text(json.dumps(settings), encoding="utf-8")
        chart(csv, spec, output)
        count = json.loads(output.with_suffix(".stats.json").read_text())["series"][0]
        self.assertEqual((count["n"], count["missing"], count["median"]), (2, 1, 37.5))


if __name__ == "__main__":
    unittest.main()
