"""Render the report figure with Python's standard library."""
import csv
from pathlib import Path
from html import escape

results = Path(__file__).parent / "results"
ink, muted, teal, plum = "#172e46", "#526880", "#007468", "#824484"
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 460" width="800" height="460">',
       '<rect width="800" height="460" fill="#f8fafc" rx="16"/>']


def label(x, y, value, size=18, color=ink, weight=400, anchor="start"):
    svg.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" '
               f'fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')


def line(x1, y1, x2, y2, color="#dce4eb", width=1):
    svg.append(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{color}" stroke-width="{width}"/>')


def dot(x, y, radius, color):
    svg.append(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{color}"/>')


with (results / "accuracy.csv").open() as source:
    rows = list(csv.DictReader(source))
label(30, 44, "Sarcasm detection  /  Held-out Reddit comments", 26, ink, 700)
label(30, 79, "Generalization accuracy (%)", 18, muted)
for x, text, color in [(415, "Raw text", teal), (570, "Full preprocessing", plum)]:
    dot(x, 73, 6, color)
    label(x + 14, 79, text, 17, color)
for tick in range(0, 101, 20):
    x = 205 + tick * 5
    line(x, 124, x, 396)
    label(x, 116, tick, 15, muted, anchor="middle")
for i, row in enumerate(sorted(rows, key=lambda r: -float(r["raw"]))):
    y = 141 + i * 40
    label(30, y + 6, row["model"], 17, ink, 600)
    for key, color, offset in [("raw", teal, -7 if row["full"] else 0), ("full", plum, 10)]:
        if not row[key]:
            continue
        end = 205 + 5 * float(row[key])
        line(205, y + offset, end, y + offset, color, 8)
        label(end + 9, y + offset + 5, row[key], 15, color, 700)
label(30, 436, "o1 used a smaller sample. Paired bars show the two comparisons reported in §4.1.", 16, muted)
(results / "accuracy.svg").write_text("\n".join(svg + ["</svg>"]), encoding="utf-8")
