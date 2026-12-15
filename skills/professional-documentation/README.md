# Professional Documentation

Use `$professional-documentation` in Codex for evidence-based documentation and formal Markdown, Word and PDF exports. The format follows the [Codex skill guide](https://learn.chatgpt.com/docs/build-skills) and [Agent Skills specification](https://agentskills.io/specification).

## Set up

From the collection root on Linux:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --index-url https://pypi.org/simple -r skills/professional-documentation/requirements.txt
skill_dir="$PWD/skills/professional-documentation"
```

Use Python 3.11 or newer. The dependency file pins the direct packages for Word, PDF generation and inspection, and chart/diagram rendering. Python alone supports Markdown and project indexing. The tested platform and resolved versions are recorded in [the handover](HANDOVER.md). For complex diagrams, install Graphviz or Mermaid CLI through your approved package process. For fully evaluated Word fields, use desktop Microsoft Word. ReportLab generates the standard PDF without Word, Pandoc or LibreOffice.

To install for all local Codex chats, inspect the destination first. Use the user-level discovery directory and preserve any existing installation:

```bash
mkdir -p /home/danial/.agents/skills
ln -s /home/danial/projects/ai-agents-skills/skills/professional-documentation /home/danial/.agents/skills/professional-documentation
```

Use the skill selector in a new Codex chat to confirm discovery, then enter `$professional-documentation`. Update the repository source to update the installed skill. If symlinks are unavailable in another environment, copy the folder to that environment's supported user directory and replace the copy only after preserving any local edits.

## Generate and check a report

Use an existing Markdown document as the authority for ordinary repository documentation. For a formal multi-format report, use one JSON source. Copy [the structured starter](assets/templates/technical-report/source.json) and consult [the source format](references/source-format.md) or [the template directory](assets/templates/README.md). Put reviewed figures alongside the source and export to a dedicated output directory.

```bash
.venv/bin/python "$skill_dir/scripts/generate_report.py" report-source.json generated/report
.venv/bin/python "$skill_dir/scripts/validate_document.py" generated/report/report.pdf --previews generated/report/previews
.venv/bin/python "$skill_dir/scripts/validate_document.py" generated/report/report.docx
.venv/bin/python "$skill_dir/scripts/validate_links.py" generated/report/report.md
```

Use `--formats md` for Markdown only or `--formats md pdf` to select exports. The same output paths are overwritten on a successful rebuild. Generate into a new directory for each independently retained revision. Relative Markdown image paths refer to adjacent files in `media/`, so distribute that directory with the Markdown. Read [the pagination standard](references/pagination-standard.md) for updating Word fields. Read [the quality workflow](references/quality-assurance.md) before release.

## Maintain an index and render visuals

```bash
.venv/bin/python "$skill_dir/scripts/generate_index.py" docs docs/catalog.json
.venv/bin/python "$skill_dir/scripts/validate_links.py" docs --root "$PWD"
.venv/bin/python "$skill_dir/scripts/generate_diagram.py" architecture.json architecture.svg
.venv/bin/python "$skill_dir/scripts/generate_charts.py" measurements.csv chart.json chart.png
```

See [the sample inputs](tests/fixtures/) for explicit diagram coordinates, a chart series specification and source data. The chart tool writes a statistics sidecar. The diagram tool also accepts reviewed `.mmd` or `.dot` files if the appropriate CLI is available.

## Run acceptance checks

```bash
MPLCONFIGDIR="$PWD/.build/matplotlib" .venv/bin/python "$skill_dir/tests/build_samples.py" .build/samples
MPLCONFIGDIR="$PWD/.build/matplotlib" .venv/bin/python -m unittest discover -s "$skill_dir/tests"
```

The sample build produces four sets of Markdown, DOCX and PDF exports, their validation records, and PNG previews. The structured report schema supports prose, findings, tables and figures. It isn't a general Markdown-to-Word converter. Evidence review, secret inspection of visual assets and final page review require human or visual inspection.
