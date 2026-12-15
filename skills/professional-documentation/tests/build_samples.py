#!/usr/bin/env python3
"""Build four synthetic sample reports and render each PDF page for inspection."""
import argparse
import json
import os
from pathlib import Path
import shutil
import sys

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL / "scripts"))
from generate_report import generate
from generate_charts import render as chart
from generate_diagram import render as diagram
from validate_document import check_pdf


def build(destination):
    fixtures = destination / "inputs"
    shutil.copytree(SKILL / "tests/fixtures", fixtures, dirs_exist_ok=True)
    for extension in ("png", "svg"):
        diagram(fixtures / "architecture.json", fixtures / f"architecture.{extension}")
        chart(fixtures / "cpu-observations.csv", fixtures / "cpu-chart.json", fixtures / f"cpu.{extension}")
        chart(fixtures / "benchmark-observations.csv", fixtures / "benchmark-chart.json",
              fixtures / f"benchmark.{extension}")
    theme = json.loads((SKILL / "assets/themes/engineering.json").read_text(encoding="utf-8"))
    for name in ("audit", "incident", "benchmark", "lab"):
        output = destination / name
        result = generate(fixtures / f"{name}.json", output, ("md", "docx", "pdf"), theme)
        manifest = json.loads((output / "pagination.json").read_text(encoding="utf-8"))
        check_pdf(output / "report.pdf", manifest, destination / "previews" / name)
        print(name, result["pdf"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    build(args.destination.resolve())
