"""Count solved problems by difficulty and refresh the README stats banner.

Each LeetHub problem folder has a README.md containing <h3>Easy|Medium|Hard</h3>.
This script tallies them, writes assets/stats.svg, and updates the block between
the STATS markers in the root README.md.

Run from anywhere:  python scripts/update_stats.py
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SVG_PATH = ROOT / "assets" / "stats.svg"
README_PATH = ROOT / "README.md"

START = "<!-- STATS:START -->"
END = "<!-- STATS:END -->"

DIFFICULTY_RE = re.compile(r"<h3>\s*(Easy|Medium|Hard)\s*</h3>", re.IGNORECASE)

# (label, light-theme colour, dark-theme colour)
LEVELS = [
    ("Easy", "#16a34a", "#22c55e"),
    ("Medium", "#eab308", "#eab308"),
    ("Hard", "#dc2626", "#ef4444"),
]


def count_difficulties() -> dict[str, int]:
    counts = {name: 0 for name, _, _ in LEVELS}
    for readme in sorted(ROOT.glob("*/README.md")):
        match = DIFFICULTY_RE.search(readme.read_text(encoding="utf-8", errors="ignore"))
        if match:
            counts[match.group(1).capitalize()] += 1
    return counts


def render_svg(counts: dict[str, int]) -> str:
    total = sum(counts.values())
    width, height = 600, 150
    pad = 24
    bar_y, bar_h = 62, 14
    bar_w = width - 2 * pad

    # Stacked bar segments.
    segments = []
    x = float(pad)
    for name, _, _ in LEVELS:
        if total == 0 or counts[name] == 0:
            continue
        w = bar_w * counts[name] / total
        segments.append(
            f'<rect class="{name.lower()}" x="{x:.2f}" y="{bar_y}" width="{w:.2f}" height="{bar_h}"/>'
        )
        x += w

    # Legend: one column per difficulty.
    col_w = bar_w / 3
    legend = []
    for i, (name, _, _) in enumerate(LEVELS):
        cx = pad + i * col_w
        n = counts[name]
        pct = f"{100 * n / total:.0f}%" if total else "0%"
        legend.append(
            f'<g transform="translate({cx:.2f},104)">'
            f'<circle class="{name.lower()}" cx="5" cy="-5" r="5"/>'
            f'<text class="label" x="16" y="0">{name}</text>'
            f'<text class="num" x="0" y="30">{n}</text>'
            f'<text class="pct" x="{12 + 13 * len(str(n))}" y="30">{pct}</text>'
            f"</g>"
        )

    light = "".join(f".{n.lower()}{{fill:{c}}}" for n, c, _ in LEVELS)
    dark = "".join(f".{n.lower()}{{fill:{c}}}" for n, _, c in LEVELS)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="LeetCode progress: {total} solved. Easy {counts['Easy']}, Medium {counts['Medium']}, Hard {counts['Hard']}.">
  <style>
    text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .card {{ fill: #ffffff; stroke: #d0d7de; }}
    .track {{ fill: #eaeef2; }}
    .title {{ font-size: 18px; font-weight: 600; fill: #1f2328; }}
    .total {{ font-size: 18px; font-weight: 600; fill: #1f2328; }}
    .sub {{ font-size: 13px; fill: #656d76; }}
    .label {{ font-size: 13px; fill: #656d76; }}
    .num {{ font-size: 24px; font-weight: 700; fill: #1f2328; }}
    .pct {{ font-size: 13px; fill: #656d76; }}
    {light}
    @media (prefers-color-scheme: dark) {{
      .card {{ fill: #0d1117; stroke: #30363d; }}
      .track {{ fill: #21262d; }}
      .title, .total, .num {{ fill: #e6edf3; }}
      .sub, .label, .pct {{ fill: #8d96a0; }}
      {dark}
    }}
  </style>
  <defs>
    <clipPath id="bar">
      <rect x="{pad}" y="{bar_y}" width="0" height="{bar_h}" rx="7">
        <animate attributeName="width" from="0" to="{bar_w}" dur="1.2s" fill="freeze"
                 calcMode="spline" keyTimes="0;1" keySplines="0.22 1 0.36 1"/>
      </rect>
    </clipPath>
  </defs>
  <rect class="card" x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="10"/>
  <text class="title" x="{pad}" y="38">LeetCode Progress</text>
  <text x="{width - pad}" y="38" text-anchor="end"><tspan class="total">{total}</tspan><tspan class="sub" dx="6">solved</tspan></text>
  <rect class="track" x="{pad}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="7"/>
  <g clip-path="url(#bar)">
    {"".join(segments)}
  </g>
  {"".join(legend)}
</svg>
"""


def render_readme_block(counts: dict[str, int]) -> str:
    total = sum(counts.values())
    # The query string changes whenever the counts do, so GitHub's image cache refreshes.
    version = f"{counts['Easy']}-{counts['Medium']}-{counts['Hard']}"
    alt = f"{total} solved: {counts['Easy']} Easy, {counts['Medium']} Medium, {counts['Hard']} Hard"
    return (
        f"{START}\n"
        f'<p align="center"><img src="assets/stats.svg?v={version}" alt="{alt}" width="600"></p>\n'
        f"{END}"
    )


def update_readme(counts: dict[str, int]) -> None:
    # newline="" keeps the file's existing line endings (LF or CRLF) untouched.
    with README_PATH.open(encoding="utf-8", newline="") as f:
        text = f.read()
    eol = "\r\n" if "\r\n" in text else "\n"
    block = render_readme_block(counts).replace("\n", eol)
    if START in text and END in text:
        pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
        text = pattern.sub(lambda _: block, text, count=1)
    else:
        text = text.rstrip("\r\n") + eol + eol + block + eol
    with README_PATH.open("w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> None:
    counts = count_difficulties()
    SVG_PATH.parent.mkdir(parents=True, exist_ok=True)
    SVG_PATH.write_text(render_svg(counts), encoding="utf-8", newline="\n")
    update_readme(counts)
    print(f"Easy {counts['Easy']}, Medium {counts['Medium']}, Hard {counts['Hard']}, total {sum(counts.values())}")


if __name__ == "__main__":
    main()
