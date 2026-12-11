"""Generate the GitHub profile artwork (header + link buttons) as self-contained SVGs.

Text is converted to vector paths from JetBrains Mono (the portfolio site's typeface, OFL),
so the artwork renders identically on every OS and needs no font loading inside GitHub's
image sandbox. Colours are the portfolio site's tokens (app/globals.css, app/icon.svg).

Usage (from the repository root):
    pip install fonttools brotli
    python scripts/build_artwork.py <JetBrainsMono-variable.ttf|.woff2> assets

The font is JetBrains Mono (SIL Open Font License), the variable build with a wght axis:
https://github.com/JetBrains/JetBrainsMono. Edit the text constants below (EYEBROW, NAME,
TAGLINE, ...) and rerun; it rewrites header.svg and btn-*.svg.

Everything is dark-first and theme-independent on purpose: GitHub's README renderer wraps each
<img> in its own link, which breaks <picture> light/dark switching inside a link. One dark
header plus solid buttons read well on both GitHub themes and keep their links.
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

FONT_PATH, OUT = sys.argv[1], Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

_fonts = {}


def font(weight):
    if weight not in _fonts:
        f = TTFont(FONT_PATH)
        _fonts[weight] = instantiateVariableFont(f, {"wght": weight})
    return _fonts[weight]


def text_width(s, size, weight=400, ls=0.0):
    f = font(weight)
    cmap, hmtx, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    w = sum(hmtx[cmap[ord(c)]][0] for c in s) * size / upm
    return w + ls * (len(s) - 1)


def text_path(s, x, y, size, weight=400, ls=0.0, anchor="start"):
    """Return the SVG path data for `s` with its baseline at y."""
    f = font(weight)
    cmap, hmtx, gs, upm = f.getBestCmap(), f["hmtx"], f.getGlyphSet(), f["head"].unitsPerEm
    scale = size / upm
    if anchor != "start":
        w = text_width(s, size, weight, ls)
        x -= w if anchor == "end" else w / 2
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
    cx = x
    for c in s:
        g = cmap[ord(c)]
        gs[g].draw(TransformPen(pen, (scale, 0, 0, -scale, cx, y)))
        cx += hmtx[g][0] * scale + ls
    return pen.getCommands()


def t(s, x, y, size, fill, weight=400, ls=0.0, anchor="start", extra=""):
    return f'<path d="{text_path(s, x, y, size, weight, ls, anchor)}" fill="{fill}"{extra}/>'


# ---------------------------------------------------------------------------------------------
# Palette: the portfolio site's icon (#0d0f12, #3dd6b0, #ff8f73).
DARK = dict(
    bg="#0d0f12", border="#1f262d", glow="#3dd6b0", glow_op=0.16, dots="#ffffff", dots_op=0.045,
    accent="#3dd6b0", name="#f1f4f6", tagline="#a3afba", meta="#77838e", rule="#1f262d",
    cell="#171d23", hit="#3dd6b0", miss="#ff8f73",
)

EYEBROW = "AI ENGINEER · COMPUTER VISION RESEARCHER · SOFTWARE DEVELOPER"
NAME = "Gashahun Demise"
TAGLINE = "Building reliable computer vision and machine learning systems"
LOCATION = "ADDIS ABABA, ETHIOPIA"
SITE = "GASHAHUNDEMISE.VERCEL.APP"

# 4x4 "confusion matrix": strong diagonal, faint confusions, one misclassification cell.
# Values are opacities of the accent colour; "m" marks the misclassification cell.
MATRIX = [
    [1.00, 0.10, 0.00, 0.06],
    [0.08, 0.88, 0.16, 0.00],
    [0.00, "m", 0.94, 0.10],
    [0.05, 0.00, 0.12, 0.80],
]


def header(p):
    W, H = 1200, 320
    L, R = 64, 1136
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'role="img" aria-labelledby="t d">',
        f'<title id="t">{escape(NAME)}</title>',
        f'<desc id="d">{escape("AI Engineer, Computer Vision Researcher and Software Developer. " + TAGLINE + ". Addis Ababa, Ethiopia.")}</desc>',
        "<defs>",
        f'<radialGradient id="glow" cx="1030" cy="40" r="520" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{p["glow"]}" stop-opacity="{p["glow_op"]}"/>'
        f'<stop offset="1" stop-color="{p["glow"]}" stop-opacity="0"/></radialGradient>',
        f'<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<circle cx="2" cy="2" r="1" fill="{p["dots"]}" fill-opacity="{p["dots_op"]}"/></pattern>',
        '<linearGradient id="fade" x1="0" x2="1"><stop offset="0.35" stop-color="#fff" stop-opacity="0"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>',
        f'<mask id="dotmask"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>',
        f'<clipPath id="card"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18"/></clipPath>',
        f'<linearGradient id="scan" x1="0" x2="0" y1="0" y2="1">'
        f'<stop offset="0" stop-color="{p["accent"]}" stop-opacity="0"/>'
        f'<stop offset="1" stop-color="{p["accent"]}" stop-opacity="0.22"/></linearGradient>',
        "</defs>",
        "<style>.scan{animation:scan 4.2s cubic-bezier(.45,0,.55,1) infinite alternate}"
        "@keyframes scan{from{transform:translateY(0)}to{transform:translateY(170px)}}"
        "@media (prefers-reduced-motion:reduce){.scan{animation:none;opacity:0}}</style>",
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="{p["bg"]}" stroke="{p["border"]}"/>',
        '<g clip-path="url(#card)">',
        f'<rect width="{W}" height="{H}" fill="url(#glow)"/>',
        f'<rect width="{W}" height="{H}" fill="url(#dots)" mask="url(#dotmask)"/>',
        "</g>",
    ]

    # Text block, mirroring the site hero: eyebrow headline -> name -> tagline.
    slash_w = text_width("// ", 13, 500, 1.6) + 1.6
    out.append(t("//", L, 84, 13, p["accent"], 500, 1.6, extra=' fill-opacity="0.55"'))
    out.append(t(EYEBROW, L + slash_w, 84, 13, p["accent"], 500, 1.6))
    out.append(t(NAME, L - 3, 162, 66, p["name"], 700, -1.6))
    out.append(t(TAGLINE, L, 210, 21, p["tagline"], 400, 0))

    # Footer rule and meta line.
    out.append(f'<path d="M{L} 250.5H{R}" stroke="{p["rule"]}"/>')
    out.append(f'<circle cx="{L + 4}" cy="281" r="4" fill="{p["accent"]}"/>')
    out.append(t(LOCATION, L + 18, 285.5, 12, p["meta"], 500, 2.0))
    out.append(t(SITE, R, 285.5, 12, p["meta"], 500, 2.0, anchor="end"))

    # Confusion-matrix motif inside a detection-style viewfinder.
    cell, gap = 34, 6
    size = 4 * cell + 3 * gap
    gx, gy = R - size - 14, 62
    for r, row in enumerate(MATRIX):
        for c, v in enumerate(row):
            x, y = gx + c * (cell + gap), gy + r * (cell + gap)
            out.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="5" fill="{p["cell"]}"/>')
            if v == "m":
                out.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="5" fill="{p["miss"]}" fill-opacity="0.9"/>')
            elif v:
                out.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="5" fill="{p["hit"]}" fill-opacity="{v}"/>')
    m, k = 12, 18  # viewfinder margin and corner length
    x0, y0, x1, y1 = gx - m, gy - m, gx + size + m, gy + size + m
    corners = (
        f"M{x0} {y0 + k}V{y0}H{x0 + k}M{x1 - k} {y0}H{x1}V{y0 + k}"
        f"M{x1} {y1 - k}V{y1}H{x1 - k}M{x0 + k} {y1}H{x0}V{y1 - k}"
    )
    out.append(f'<path d="{corners}" fill="none" stroke="{p["accent"]}" stroke-width="2" stroke-linecap="round"/>')
    out.append(
        f'<g class="scan"><rect x="{x0 + 6}" y="{y0 - 6}" width="{x1 - x0 - 12}" height="12" fill="url(#scan)"/>'
        f'<rect x="{x0 + 6}" y="{y0 + 5}" width="{x1 - x0 - 12}" height="1.5" rx=".75" fill="{p["accent"]}" fill-opacity=".7"/></g>'
    )
    out.append("</svg>")
    (OUT / "header.svg").write_text("".join(out) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------------------------
# Link buttons: pills, like the site's .button (primary = filled accent, secondary = outline).

def icon(kind, x, y, col, bg):
    """16x16 icon with its top-left at (x, y)."""
    if kind == "grid":  # the site's favicon: a 3x3 matrix with a diagonal
        cells, s = [], 4.4
        on = {(0, 0), (1, 1), (2, 2), (2, 1)}
        for r in range(3):
            for c in range(3):
                op = 1 if (r, c) in on else 0.35
                cells.append(f'<rect x="{x + c * 5.8:.1f}" y="{y + r * 5.8:.1f}" width="{s}" height="{s}" rx="1" fill="{col}" fill-opacity="{op}"/>')
        return "".join(cells)
    if kind == "in":
        glyphs = text_path("in", x + 8, y + 12.6, 11.5, 800, -0.6, anchor="middle")
        return f'<rect x="{x}" y="{y}" width="16" height="16" rx="3.5" fill="{col}"/><path d="{glyphs}" fill="{bg}"/>'
    if kind == "mail":
        return (f'<rect x="{x + 0.75}" y="{y + 2.75}" width="14.5" height="10.5" rx="2" fill="none" stroke="{col}" stroke-width="1.5"/>'
                f'<path d="M{x + 1.5} {y + 4}l6.5 5 6.5-5" fill="none" stroke="{col}" stroke-width="1.5" stroke-linejoin="round"/>')
    if kind == "doc":
        return (f'<path d="M{x + 3} {y + 0.75}h6.5l4 4V{y + 15.25}H{x + 3}z" fill="none" stroke="{col}" stroke-width="1.5" stroke-linejoin="round"/>'
                f'<path d="M{x + 9.5} {y + 0.75}v4h4M{x + 5.5} {y + 8.5}h5M{x + 5.5} {y + 11.5}h5" fill="none" stroke="{col}" stroke-width="1.5" stroke-linejoin="round"/>')
    raise ValueError(kind)


BUTTONS = [
    ("portfolio", "grid", "Portfolio", True),
    ("linkedin", "in", "LinkedIn", False),
    ("email", "mail", "Email", False),
    ("resume", "doc", "Résumé on request", False),
]

# Solid fills so each pill reads on GitHub's light (#ffffff) and dark (#0d1117) backgrounds.
BTN = dict(fill="#3dd6b0", fill_ink="#0d0f12", surface="#0d0f12", line="#2f3842", ink="#e6edf3", icon="#3dd6b0")


def button(slug, kind, label, primary):
    p = BTN
    size, weight, ls = 13.5, 700, 0.2
    H, pad_l, pad_r, gap = 40, 18, 20, 10
    tw = text_width(label, size, weight, ls)
    W = round(pad_l + 16 + gap + tw + pad_r)
    ink = p["fill_ink"] if primary else p["ink"]
    icol = p["fill_ink"] if primary else p["icon"]
    ibg = p["fill"] if primary else p["surface"]
    if primary:
        frame = f'<rect width="{W}" height="{H}" rx="20" fill="{p["fill"]}"/>'
    else:
        frame = f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="19.5" fill="{p["surface"]}" stroke="{p["line"]}"/>'
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(label)}">'
        f'<title>{escape(label)}</title>{frame}{icon(kind, pad_l, 12, icol, ibg)}'
        f'{t(label, pad_l + 16 + gap, 24.8, size, ink, weight, ls)}</svg>\n'
    )
    (OUT / f"btn-{slug}.svg").write_text(svg, encoding="utf-8")


header(DARK)
for b in BUTTONS:
    button(*b)
for name in ["header.svg"] + [f"btn-{b[0]}.svg" for b in BUTTONS]:
    print(f"{(OUT / name).stat().st_size:>7}  {name}")
