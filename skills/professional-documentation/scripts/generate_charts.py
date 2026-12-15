#!/usr/bin/env python3
"""Render a chart from CSV and an explicit units, provenance and series specification."""
import argparse
import csv
from datetime import datetime
import json
import math
from pathlib import Path
import statistics
import textwrap

from model import SENSITIVE, nonempty, write_json


def render(source, spec_path, output):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.dates as mdates
    import matplotlib.pyplot as plt

    if output.suffix.lower() not in (".png", ".svg"):
        raise ValueError("Use PNG or SVG output")
    for path in (source, spec_path):
        if SENSITIVE.search(path.read_text(encoding="utf-8")):
            raise ValueError("Chart input may contain a secret. Sanitize it before rendering.")
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    for field in ("title", "x_label", "y_label", "unit", "source", "time_range", "x_column", "note"):
        nonempty(spec[field], f"Chart {field}")
    if type(spec["sample"]) is not bool or spec["kind"] not in ("line", "bar") or spec["x_type"] not in ("numeric", "category", "timestamp"):
        raise ValueError("Use a boolean sample flag, line/bar kind and numeric/category/timestamp x_type")
    if spec["kind"] == "bar" and spec["x_type"] != "category":
        raise ValueError("Grouped bars require categorical x values")
    if not spec["series"] or len(spec["series"]) > 6:
        raise ValueError("Provide one to six labeled series")
    with source.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    if not rows:
        raise ValueError("Chart requires data")
    raw_x = [row[spec["x_column"]] for row in rows]
    if any(not value or not value.strip() for value in raw_x):
        raise ValueError("Chart x values are required")
    x_type = spec["x_type"]
    if x_type == "timestamp":
        x = [datetime.fromisoformat(value) for value in raw_x]
        if any(value.utcoffset() is None for value in x):
            raise ValueError("Timestamps require a timezone offset")
    elif x_type == "numeric":
        x = [float(value) for value in raw_x]
        if any(not math.isfinite(value) for value in x):
            raise ValueError("Numeric x values must be finite")
    else:
        x = list(range(len(raw_x)))
        if len(set(raw_x)) != len(raw_x):
            raise ValueError("Categorical x labels must be unique")
    if any(a >= b for a, b in zip(x, x[1:])):
        raise ValueError("Use distinct, ascending x values")
    if spec["kind"] == "bar" and len(rows) > 16:
        raise ValueError("Limit grouped bars to 16 categories")
    fig, ax = plt.subplots(figsize=(8, 3.7), layout="constrained")
    fig.set_facecolor("white")
    colors = ["#285D79", "#9B552D", "#427057", "#795C89", "#A06F10", "#566275"]
    stats = []
    for i, series in enumerate(spec["series"]):
        label = nonempty(series["label"], "Series label")
        values = [float(row[series["column"]]) if row[series["column"]] not in ("", None) else math.nan
                  for row in rows]
        known = [value for value in values if math.isfinite(value)]
        missing = len(values) - len(known)
        if not known or (missing and spec.get("allow_missing") is not True):
            raise ValueError(f"Incomplete or non-finite series: {label}")
        values = [value if math.isfinite(value) else math.nan for value in values]
        stats.append({"series": label, "n": len(known), "missing": missing, "mean": statistics.mean(known),
                      "median": statistics.median(known), "min": min(known), "max": max(known)})
        if spec["kind"] == "bar":
            width = 0.74 / len(spec["series"])
            coords = [v + (i - (len(spec["series"]) - 1) / 2) * width for v in x]
            ax.bar(coords, values, width=width, label=label, color=colors[i], hatch=("" if i == 0 else "/" * i))
            lo, hi = ax.get_ylim()
            ax.set_ylim(min(0, lo), max(0, hi))
        else:
            ax.plot(x, values, color=colors[i], linestyle=("-", "--", "-.", ":")[i % 4],
                    marker=("o", "s", "^")[i % 3], linewidth=1.7, markersize=4, label=label)
    if x_type == "category":
        ax.set_xticks(x, raw_x, rotation=0 if len(x) < 5 else 25)
    elif x_type == "timestamp":
        locator = mdates.AutoDateLocator(minticks=3, maxticks=7, tz=x[0].tzinfo)
        ax.xaxis.set_major_locator(locator)
        ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(locator, tz=x[0].tzinfo))
    ax.set_title(("SYNTHETIC SAMPLE · " if spec["sample"] else "") + spec["title"],
                 loc="left", fontsize=12, color="#142942")
    ax.set_xlabel(spec["x_label"])
    ax.set_ylabel(f"{spec['y_label']} ({spec['unit']})")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#CCD7E1", linewidth=0.7)
    ax.set_axisbelow(True)
    ax.legend(loc="best", frameon=False, fontsize=8)
    counts = ", ".join(f"{row['series']} n={row['n']}, missing={row['missing']}" for row in stats)
    foot = f"{spec['source']} • {spec['time_range']} • {counts}. {spec['note']}"
    fig.supxlabel(textwrap.fill(foot, width=112), fontsize=8, ha="left", x=0.03, color="#46566A")
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=300, facecolor="white")
    plt.close(fig)
    write_json(output.with_suffix(".stats.json"), {"sample": spec["sample"], "source": spec["source"], "series": stats})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("spec", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        render(args.csv, args.spec, args.output)
    except (TypeError, ValueError, KeyError, OSError) as error:
        parser.exit(2, f"Chart generation failed: {error}\n")


if __name__ == "__main__":
    main()
