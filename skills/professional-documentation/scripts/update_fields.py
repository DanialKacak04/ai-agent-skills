#!/usr/bin/env python3
"""Repaginate fields using desktop Microsoft Word on Windows."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--pdf", type=Path, help="Export the repaginated Word PDF as a separate file")
    args = parser.parse_args()
    if os.name != "nt" or not shutil.which("powershell.exe"):
        parser.exit(2, "Field evaluation requires Windows desktop Word. The built-in PDF renderer is independent.\n")
    source, destination = args.source.resolve(), args.destination.resolve()
    pdf = args.pdf.resolve() if args.pdf else None
    if source == destination or destination.exists() or (pdf and (pdf.exists() or pdf == destination)):
        parser.error("Use fresh output paths")
    if source.suffix.lower() != ".docx" or destination.suffix.lower() != ".docx" or (pdf and pdf.suffix.lower() != ".pdf"):
        parser.error("Expected DOCX source and destination and an optional PDF destination")
    env = dict(os.environ, REPORT_WORD_INPUT=str(source), REPORT_WORD_OUTPUT=str(destination),
               REPORT_WORD_PDF=str(pdf) if pdf else "")
    command = r"""
$ErrorActionPreference='Stop'
$word = New-Object -ComObject Word.Application
$doc = $null
try {
    $word.DisplayAlerts = 0
    $word.AutomationSecurity = 3
    $doc = $word.Documents.Open($env:REPORT_WORD_INPUT, $false, $true)
    for ($pass=0; $pass -lt 3; $pass++) {
        $doc.Repaginate()
        foreach ($root in $doc.StoryRanges) {
            $story = $root
            while ($null -ne $story) {
                if ($story.Fields.Update() -ne 0) { throw 'Word reported a field update error.' }
                $story = $story.NextStoryRange
            }
        }
        foreach ($toc in $doc.TablesOfContents) { $toc.Update() }
        foreach ($index in $doc.Indexes) { $index.Update() }
        $doc.Repaginate()
    }
    $doc.SaveAs2($env:REPORT_WORD_OUTPUT, 12)
    if ($env:REPORT_WORD_PDF) { $doc.ExportAsFixedFormat($env:REPORT_WORD_PDF, 17) }
} finally {
    if ($null -ne $doc) { $doc.Close(0) }
    $word.Quit(0)
}
"""
    subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", command],
                   env=env, check=True, timeout=180)
    print("Word field update completed. Verify rendered pagination before release.")


if __name__ == "__main__":
    main()
