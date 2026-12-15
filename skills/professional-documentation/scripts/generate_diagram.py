#!/usr/bin/env python3
"""Render an explicit architecture diagram from JSON, Mermaid or Graphviz source."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess

from model import SENSITIVE


def local_diagram(source, output):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyArrowPatch

    data = json.loads(source.read_text(encoding="utf-8"))
    nodes = {}
    positions = set()
    for node in data["nodes"]:
        key, label = node["id"], node["label"]
        x, y = node["at"]
        if (key in nodes or (x, y) in positions or not label.strip() or len(label) > 38
                or type(x) is not int or type(y) is not int or not 0 <= min(x, y) <= max(x, y) <= 7):
            raise ValueError("Use unique nodes, short labels and distinct integer coordinates from 0 to 7")
        nodes[key] = (x, y, label)
        positions.add((x, y))
    if not nodes:
        raise ValueError("Provide diagram nodes")
    width = max(x for x, _ in positions) + 1
    height = max(y for _, y in positions) + 1
    fig, ax = plt.subplots(figsize=(max(5, width * 2.45), max(1.55, height * 1.45)))
    ax.set_xlim(-0.52, width - 0.48)
    ax.set_ylim(-0.51, height - 0.49)
    ax.axis("off")
    for x, y, label in nodes.values():
        ax.text(x, y, label, ha="center", va="center", fontsize=11, color="#142942",
                bbox={"boxstyle": "round,pad=.48", "facecolor": "#EFF4F8", "edgecolor": "#285D79"})
    fig.canvas.draw()
    transform = ax.transData.inverted()
    boxes = [artist.get_bbox_patch() for artist in ax.texts]
    by_key = dict(zip(nodes, boxes, strict=True))
    seen = set()
    for edge in data["edges"]:
        head, tail, label = edge["from"], edge["to"], edge["label"]
        pair = frozenset((head, tail))
        if head == tail or pair in seen or not label.strip():
            raise ValueError("Use one labeled arrow per pair. For complex diagrams use Mermaid or Graphviz.")
        seen.add(pair)
        xs, ys, _ = nodes[head]
        xe, ye, _ = nodes[tail]
        arrow = FancyArrowPatch((xs, ys), (xe, ye), patchA=by_key[head], patchB=by_key[tail],
                                arrowstyle="-|>", mutation_scale=16, color="#285D79", linewidth=1.2,
                                shrinkA=3, shrinkB=7, zorder=4)
        ax.add_patch(arrow)
        ax.annotate(label, ((xs + xe) / 2, (ys + ye) / 2), xytext=(0, 8),
                    textcoords="offset points", ha="center", fontsize=9, color="#283540")
    fig.savefig(output, dpi=300, bbox_inches="tight", pad_inches=0.14, facecolor="white")
    plt.close(fig)


def render(source, output):
    suffix = output.suffix.lower().lstrip(".")
    if suffix not in ("svg", "png"):
        raise ValueError("Use SVG or PNG output")
    if source.resolve() == output.resolve():
        raise ValueError("Preserve the source file")
    if SENSITIVE.search(source.read_text(encoding="utf-8")):
        raise ValueError("Diagram source contains a potential secret. Sanitize the source before rendering.")
    output.parent.mkdir(parents=True, exist_ok=True)
    if source.suffix == ".json":
        local_diagram(source, output)
        return
    command = {
        ".dot": ["dot", f"-T{suffix}", "-Gdpi=300", str(source.resolve()), "-o", str(output.resolve())],
        ".mmd": ["mmdc", "-s", "3", "-i", str(source.resolve()), "-o", str(output.resolve())],
    }.get(source.suffix)
    if not command:
        raise ValueError("Use JSON, DOT or MMD source")
    if not shutil.which(command[0]):
        raise ValueError(f"Optional renderer unavailable: {command[0]}")
    subprocess.run(command, check=True, timeout=90)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Use reviewed, locally authored sources")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        render(args.source, args.output)
    except (TypeError, ValueError, KeyError, OSError, subprocess.SubprocessError) as error:
        parser.exit(2, f"Diagram generation failed: {error}\n")


if __name__ == "__main__":
    main()
