"""Career journey timeline: a vertical zigzag with alternating cards."""

FONT = "'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif"

# kind: "edu" or "work". The last entry gets the pulsing "now" marker.
ENTRIES = [
    ("2018", "edu", "B.E. Electronics", "Vidyalankar Institute of Technology", "Where the engineering mindset began"),
    ("Jan – Mar 2019", "work", "Intern", "IIFL Securities", "First look at markets and finance"),
    ("2021", "edu", "PG Diploma, Big Data Analytics", "CDAC ACTS, Pune", "Python, SQL and data pipelines"),
    ("2022", "edu", "Full Stack with Python", "Fynd Academy", "Backend and full-stack development"),
    ("Oct 2023 – Oct 2024", "work", "Product Support Engineer", "Fynd · JioMart Partners", "Bridge between engineering, sales and clients"),
    ("Oct 2024 – Feb 2025", "work", "Relationship Manager", "Blox", "Sales, market research and closing deals"),
    ("2025", "edu", "LLB (Bachelor of Laws)", "University of Mumbai", "Structured thinking and clear arguments"),
    ("Jul – Dec 2025", "work", "Customer Journey Advisor", "Accenture", "Candidate journeys for high-volume hiring"),
    ("2026", "edu", "Product Management Fellowship", "NextLeap", "PRDs, teardowns, case studies, UC lite capstone"),
]


def esc(s):
    return s.replace("&", "&amp;")


def timeline(t):
    w = 960
    cx = w / 2
    top = 90
    step = 128
    card_w, card_h = 390, 112
    h = top + step * (len(ENTRIES) - 1) + card_h + 34
    out = []
    # heading
    out.append(
        f'<text x="{cx}" y="44" text-anchor="middle" font-family="{FONT}" font-size="26" '
        f'font-weight="700" fill="{t["text"]}">My Journey</text>'
        f'<g font-family="{FONT}" font-size="13" fill="{t["muted"]}">'
        f'<circle cx="{cx - 80}" cy="68" r="5" fill="{t["primary"]}"/><text x="{cx - 70}" y="72">Work</text>'
        f'<circle cx="{cx + 20}" cy="68" r="5" fill="{t["accent"]}"/><text x="{cx + 30}" y="72">Learning</text></g>'
    )
    # spine
    y_first, y_last = top + card_h / 2, top + step * (len(ENTRIES) - 1) + card_h / 2
    out.append(
        f'<line x1="{cx}" y1="{y_first}" x2="{cx}" y2="{y_last}" stroke="url(#spine)" stroke-width="3" stroke-linecap="round"/>'
    )
    for i, (date, kind, title, org, line) in enumerate(ENTRIES):
        y = top + step * i
        cy = y + card_h / 2
        color = t["primary"] if kind == "work" else t["accent"]
        left = i % 2 == 0
        x = cx - 34 - card_w if left else cx + 34
        delay = 0.15 * i
        last = i == len(ENTRIES) - 1
        # connector
        x_conn = x + card_w if left else x
        out.append(f'<line x1="{x_conn}" y1="{cy}" x2="{cx}" y2="{cy}" stroke="{color}" stroke-width="1.5" opacity="0.6"/>')
        # dot
        if last:
            out.append(
                f'<circle cx="{cx}" cy="{cy}" r="9" fill="none" stroke="{color}" stroke-width="2">'
                f'<animate attributeName="r" values="9;18;9" dur="2.4s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values="0.9;0;0.9" dur="2.4s" repeatCount="indefinite"/></circle>'
            )
        out.append(f'<circle cx="{cx}" cy="{cy}" r="8" fill="{t["bg1"]}" stroke="{color}" stroke-width="3"/>')
        out.append(f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="{color}"/>')
        # card
        pill_w = len(date) * 7.4 + 22
        out.append(
            f'<g class="card" style="animation-delay:{delay:.2f}s">'
            f'<rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" rx="14" fill="{t["bg2"]}" '
            f'stroke="{color}" stroke-opacity="0.55" stroke-width="1.2"/>'
            f'<rect x="{x + 18}" y="{y + 14}" width="{pill_w:.0f}" height="22" rx="11" fill="{color}" fill-opacity="0.18"/>'
            f'<text x="{x + 29}" y="{y + 29.5}" font-family="{FONT}" font-size="12.5" font-weight="600" fill="{color}">{esc(date)}</text>'
            + (f'<text x="{x + card_w - 18}" y="{y + 30}" text-anchor="end" font-family="{FONT}" font-size="12" '
               f'font-weight="700" letter-spacing="2" fill="{color}">NOW</text>' if last else "")
            + f'<text x="{x + 18}" y="{y + 60}" font-family="{FONT}" font-size="17" font-weight="700" fill="{t["text"]}">{esc(title)}</text>'
            f'<text x="{x + 18}" y="{y + 80}" font-family="{FONT}" font-size="14" fill="{t["muted"]}">{esc(org)}</text>'
            f'<text x="{x + 18}" y="{y + 99}" font-family="{FONT}" font-size="13.5" fill="{t["text"]}" opacity="0.72">{esc(line)}</text>'
            f'</g>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h:.0f}" viewBox="0 0 {w} {h:.0f}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{t["bg1"]}"/><stop offset="1" stop-color="{t["bg2"]}"/>
    </linearGradient>
    <linearGradient id="spine" gradientUnits="userSpaceOnUse" x1="0" y1="{top}" x2="0" y2="{h:.0f}">
      <stop offset="0" stop-color="{t["accent"]}"/><stop offset="1" stop-color="{t["primary"]}"/>
    </linearGradient>
  </defs>
  <style>
    .card {{ animation: up 0.8s ease-out both; }}
    @keyframes up {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: translateY(0); }} }}
  </style>
  <rect width="{w}" height="{h:.0f}" rx="18" fill="url(#bg)"/>
  {"".join(out)}
</svg>
'''
