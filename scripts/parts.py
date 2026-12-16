"""Typing line, quote card and link buttons."""

FONT = "'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', Consolas, 'Courier New', monospace"
SERIF = "Georgia, 'Times New Roman', serif"

TYPING_LINES = [
    "Building UC lite: a rebooking MVP for Urban Company",
    "Writing PRDs and product teardowns",
    "Turning app reviews into product insights with AI",
    "Engineer &#8594; Data &#8594; Law &#8594; Product",
]
CHAR_W = 12.6  # width of one monospace character at 21px
PER_LINE = 4.0  # seconds each line is on screen


def typing(t):
    w, h = 900, 60
    total = PER_LINE * len(TYPING_LINES)
    css, body = [], []
    for i, line in enumerate(TYPING_LINES):
        n = len(line.replace("&#8594;", "x"))
        tw = n * CHAR_W + 4
        x0 = (w - tw) / 2

        def pct(sec):
            return f"{sec / total * 100:.2f}%"

        start = i * PER_LINE
        css.append(
            f"@keyframes t{i} {{ 0% {{ width:0 }} "
            f"{pct(start)} {{ width:0; animation-timing-function: steps({n}, end) }} "
            f"{pct(start + 1.6)} {{ width:{tw:.1f}px }} "
            f"{pct(start + 3.4)} {{ width:{tw:.1f}px; animation-timing-function: steps({n}, end) }} "
            f"{pct(start + 3.9)} {{ width:0 }} 100% {{ width:0 }} }}"
            f" .r{i} {{ animation: t{i} {total}s infinite; }}"
        )
        body.append(
            f'<clipPath id="c{i}"><rect class="r{i}" x="{x0:.1f}" y="0" width="0" height="{h}"/></clipPath>'
            f'<text clip-path="url(#c{i})" x="{x0 + 2:.1f}" y="38" font-family="{MONO}" '
            f'font-size="21" fill="{t["primary"]}">{line}</text>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n'
        f'<style>{" ".join(css)}</style>\n{"".join(body)}\n</svg>\n'
    )


def typing_still(t, index=0):
    """A still frame (one full line) used only for previews."""
    line = TYPING_LINES[index]
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="60" viewBox="0 0 900 60">'
        f'<text x="450" y="38" text-anchor="middle" font-family="{MONO}" font-size="21" '
        f'fill="{t["primary"]}">{line}<tspan fill="{t["accent"]}">&#9612;</tspan></text></svg>'
    )


def quote(t):
    w, h = 900, 170
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="qbg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t["bg1"]}"/>
      <stop offset="1" stop-color="{t["bg2"]}"/>
    </linearGradient>
    <linearGradient id="bar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{t["primary"]}"/>
      <stop offset="1" stop-color="{t["accent"]}"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" rx="16" fill="url(#qbg)"/>
  <rect x="0" y="0" width="6" height="{h}" rx="3" fill="url(#bar)"/>
  <text x="40" y="100" font-family="{SERIF}" font-size="120" fill="{t["primary"]}" opacity="0.35">&#8220;</text>
  <text x="{w / 2}" y="74" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="28" fill="{t["text"]}">Many disciplines, one question:</text>
  <text x="{w / 2}" y="112" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="28" fill="{t["text"]}">what does the user <tspan fill="{t["primary"]}">really</tspan> need?</text>
  <text x="{w / 2}" y="148" text-anchor="middle" font-family="{FONT}" font-size="14" letter-spacing="3" fill="{t["muted"]}">&#8212; PRANAY BHATKAR</text>
</svg>
'''


ICONS = {
    "linkedin": '<rect x="2" y="2" width="16" height="16" rx="3" fill="none" stroke="{c}" stroke-width="2"/>'
                '<circle cx="6.5" cy="6.5" r="1.3" fill="{c}"/>'
                '<path d="M6.5 9v5M10 14V9m0 2.2c0-1.4 1-2.2 2.2-2.2S14 9.8 14 11v3" stroke="{c}" '
                'stroke-width="1.8" fill="none" stroke-linecap="round"/>',
    "resume": '<path d="M5 2h7l4 4v12H5z" fill="none" stroke="{c}" stroke-width="2" stroke-linejoin="round"/>'
              '<path d="M8 10h6M8 13h6M8 7h3" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>',
    "email": '<rect x="2" y="4" width="16" height="12" rx="2" fill="none" stroke="{c}" stroke-width="2"/>'
             '<path d="M3 5l7 6 7-6" fill="none" stroke="{c}" stroke-width="1.8" stroke-linejoin="round"/>',
    "portfolio": '<rect x="2" y="2" width="7" height="7" rx="1.5" fill="none" stroke="{c}" stroke-width="2"/>'
                 '<rect x="11" y="2" width="7" height="7" rx="1.5" fill="none" stroke="{c}" stroke-width="2"/>'
                 '<rect x="2" y="11" width="7" height="7" rx="1.5" fill="none" stroke="{c}" stroke-width="2"/>'
                 '<rect x="11" y="11" width="7" height="7" rx="1.5" fill="{c}"/>',
}

BUTTONS = [
    ("linkedin", "LinkedIn"),
    ("resume", "Resume"),
    ("portfolio", "PM Portfolio"),
]


def button(t, key, label):
    w = round(48 + len(label) * 8.7 + 26)
    h = 46
    icon = ICONS[key].format(c=t["primary"])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="23" fill="{t["bg2"]}" stroke="{t["primary"]}" stroke-width="1.5"/>
  <g transform="translate(18 13)">{icon}</g>
  <text x="48" y="29" font-family="{FONT}" font-size="16" font-weight="600" fill="{t["text"]}">{label}</text>
</svg>
'''
