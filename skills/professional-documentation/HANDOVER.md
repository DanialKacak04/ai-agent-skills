# Professional Documentation skill handover

**Version 0.1.0 · 8 December 2026 · Asia/Kuala_Lumpur**

The skill generates Markdown, editable DOCX and print-ready PDF from one structured report source. It also maintains project documentation indexes, renders evidence-backed visuals and validates report navigation. The authoritative skill is installed globally and explicit invocation was verified in Codex.

## Locations

| Item | Location |
| --- | --- |
| Collection | `/home/danial/projects/ai-agents-skills` |
| Authoritative skill | `/home/danial/projects/ai-agents-skills/skills/professional-documentation` |
| Global Codex installation | `/home/danial/.agents/skills/professional-documentation`, a symbolic link to the authoritative folder |
| Operator guide | `skills/professional-documentation/README.md` |
| Synthetic reports and validation | `.build/samples/{audit,incident,benchmark,lab}` |
| Report input and graphics | `.build/samples/inputs` |
| Inspected PDF page images | `.build/samples/previews` |

Use `$professional-documentation` in a Codex chat and specify the document, audience, evidence location and output formats. Codex `0.174.0-alpha.17` reported the skill enabled from the collection and from `/tmp` through `skills/list`. A fresh ephemeral, read-only CLI session invoked the skill explicitly, read its `SKILL.md`, and returned the requested instruction from the skill body.

The collection directory had no Git metadata. It contains pre-existing Ubuntu and Windows snapshot trees. I added the maintained skill and collection index without initializing those snapshots into a new history. Existing snapshots were preserved. Generated outputs and isolated environments are covered by the collection's ignore rules.

## Files created or updated

| Area | Files |
| --- | --- |
| Collection | `README.md`, `AGENTS.md`, `INDEX.md`, `CHANGELOG.md`, `.gitignore` |
| Skill | `SKILL.md`, `agents/openai.yaml`, `README.md`, `CHANGELOG.md`, `HANDOVER.md`, `requirements.txt` |
| Authoring | Eleven targeted references, ten Markdown templates, one structured report starter and one configurable A4 engineering theme |
| Generation | `generate_report.py`, `model.py`, `render_document.py`, `word.py`, `update_fields.py`, `generate_index.py`, `generate_diagram.py`, `generate_charts.py` |
| Validation | `validate_document.py`, `validate_links.py`, `tests/build_samples.py`, `tests/test_workflows.py`, and synthetic evidence, source, diagram and chart fixtures |
| Installation | One directory symlink under the documented user-level Codex discovery location |

The existing Ubuntu `skill-creator` snapshot supplied the initializer, UI metadata generator and quick validator. The archived `technical-documentation` skill informed document selection, evidence handling and operations guidance. The new skill packages its own targeted references so it works independently at runtime. The archived PDF and Documents skills were consulted for visual checks and Word field handling. The Documents field-report utility supplied an independent field inventory. Generation uses locally verified libraries, with no runtime dependency on an archived or connected document skill.

## Environment

Python 3.12.3 ran the tests on Ubuntu 24.04. Direct dependencies installed in the repository's `.venv` were python-docx 1.2.0, ReportLab 4.4.9, PyMuPDF 1.27.2.3 and Matplotlib 3.10.8. `pip check` passed. Pillow 13.0.0 and lxml 6.2.1 were among the resolved dependencies. The PDF embeds the DejaVu Sans family available through Matplotlib. Word editing requires the theme font at the viewing workstation for consistent layout.

LibreOffice Writer 24.2.7.2 was extracted from Ubuntu packages into the ignored build directory solely for document-open verification. The Python environment and Writer verification needed no system-wide installation. Graphviz and Mermaid CLI were absent. The skill's diagram helper can call either executable when available.

## Phases and outcomes

| Phase | Verified result |
| --- | --- |
| 1. Existing skills and repository | Inspected the collection, platform snapshots, available skills, Git status and runtime. |
| 2. Specification and dependencies | Verified Codex user discovery and symlink support, used the Agent Skills frontmatter, and installed the rendering libraries in a venv. |
| 3. Architecture and design | Implemented one formal report source and an original A4 navy, charcoal and white theme. The design reference listing was accessible. Its preview image was unavailable through the browser tool. |
| 4. Templates and standards | Added ten Markdown starters, a structured starter and references for the requested document types, evidence, continuity, typography, pagination and visuals. |
| 5. Generation and indexing | Verified all three export formats, figure and table numbering, hierarchical contents, lists of figures and tables, glossary, abbreviation list, appendix index and subject index. |
| 6. Quality assurance | Bundled skill validator, dependency check and all 11 regression tests passed. The tests cover missing evidence, redaction, broken links, bad page targets, optional approval and page totals, chart gaps, repeat updates and editable Word round trips. |
| 7. Sample generation | Built the infrastructure audit, incident analysis, WordPress comparison and engineering lab report. All findings and measurements are marked synthetic. |
| 8. Visual review | Inspected every rendered page of the four final PDFs, 16 pages altogether. Improved diagram arrowheads and clarified subject-index destinations. Final preview image checksums matched the inspected pages after rerunning tests. |
| 9. Global installation | Verified the symlink, app-server discovery across directories and a fresh explicit invocation. |
| 10. Handover | Recorded where the source and outputs live, how to reproduce the build and the verified limits of the publishing workflow. |

## Acceptance results

| Synthetic report | Final PDF pages | PDF bookmarks | Internal link annotations | Navigation entries checked | DOCX opening |
| --- | ---: | ---: | ---: | ---: | --- |
| Infrastructure audit | 7 | 18 | 59 | 26 | Writer rendered 7 pages |
| Incident root-cause analysis | 3 | 9 | 18 | 8 | Writer rendered 3 pages |
| Docker versus native WordPress benchmark | 3 | 9 | 17 | 8 | Writer rendered 3 pages |
| Engineering lab report | 3 | 9 | 17 | 8 | Writer rendered 3 pages |

The final PDFs passed extraction, A4 size checks, embedded-font checks, hierarchy, link destination, cross-reference, index and logical/printed pagination checks. The comprehensive audit demonstrates an unnumbered cover, Roman preliminaries, Arabic page totals, a landscape inventory appendix, a topology diagram, a CPU chart and an alphabetical subject index. Layout preflight flagged spare space on audit pages 3 and 6. Visual inspection confirmed that the preliminary and landscape section breaks account for those areas. There were no blank pages or clipped tables in the final samples.

The four DOCX files opened and rendered in Writer. I reviewed the final Writer preview sheets for all 16 pages and verified the landscape footer after correcting its tab stop. Heading styles, editable tables, bookmarks and native fields passed package checks. An edit to a DOCX paragraph and table cell survived save and reopen. The isolated Writer startup initially failed because it required relocated libraries and configuration. After correction, all four documents opened. The Writer run emitted environment warnings about unavailable optional Java and language-tag files.

An independent forward test produced three formats from the synthetic incident evidence alone. It preserved the UTC+08:00 timeline, linked four citations, distinguished the likely immediate cause from the unknown initiating condition and inspected its three PDF pages. No live production systems were used.

## Publishing limits

- The DOCX includes native TOC, SEQ, REF, PAGE, PAGEREF, XE and INDEX fields where applicable. The authoring copy has clickable cached navigation. Desktop Microsoft Word field evaluation and the Windows automation helper remain unverified on this host. Writer verified opening and fallback rendering. Use the independently paginated PDF when you need verified page references from this build.
- Tables divide their available width across columns. Use landscape for wide tables and review unusually tall rows. Automated visual checks flag possible defects. Final readability, clipping and factual accuracy still require review.
- Formal structured content accepts prose, findings, tables, figures and internal links. Rich Markdown conversion, digital signatures, PDF/A and tagged PDF are outside this implementation. Portrait is the default. The Arabic PDF section supports an optional page total.
- Diagrams and charts export SVG and high-resolution PNG. The shared document pipeline embeds raster figures. The bundled JSON diagram renderer is suited to simple grids. Complex Mermaid and Graphviz rendering needs a corresponding CLI.
- The automated redaction and disclosure checks cover known text patterns. Inspect image assets and sensitive personal information manually. The local Markdown validator checks inline links and anchors. It does not check remote availability or all Markdown extensions.

## Reproduce and use

Run these commands from a Bash shell:

```bash
cd /home/danial/projects/ai-agents-skills
skill_dir="$PWD/skills/professional-documentation"

# Rebuild the four acceptance reports and render their page images
MPLCONFIGDIR="$PWD/.build/matplotlib" .venv/bin/python "$skill_dir/tests/build_samples.py" .build/samples

# Run the regression tests and validate the skill metadata
MPLCONFIGDIR="$PWD/.build/matplotlib" .venv/bin/python -m unittest discover -s "$skill_dir/tests"
python3 ubuntu/user-skills/.system/skill-creator/scripts/quick_validate.py "$skill_dir"

# Generate and inspect a report from your reviewed source
.venv/bin/python "$skill_dir/scripts/generate_report.py" /path/to/report-source.json generated/report
.venv/bin/python "$skill_dir/scripts/validate_document.py" generated/report/report.pdf --previews generated/report/previews
.venv/bin/python "$skill_dir/scripts/validate_document.py" generated/report/report.docx
.venv/bin/python "$skill_dir/scripts/validate_links.py" generated/report/report.md

# Regenerate a project's existing documentation index from its curated inventory
.venv/bin/python "$skill_dir/scripts/generate_index.py" /path/to/project/docs /path/to/project/docs/catalog.json
```

On a Windows workstation with Microsoft Word, copy the skill source or make it available as a Windows path. Run the field updater on distinct output paths and inspect the exported Word pagination before release.

```powershell
py -3 .\skills\professional-documentation\scripts\update_fields.py report.docx report-updated.docx --pdf report-word.pdf
```

The skill packaging and discovery follow the public specifications. The implementation makes no independent compliance or certification claim. [OpenAI Codex skills guide](https://learn.chatgpt.com/docs/build-skills) · [Agent Skills specification](https://agentskills.io/specification) · [Engineering report design reference](https://www.template.net/edit-online/433626/robotics-lab-report)
