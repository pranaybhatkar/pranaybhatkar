"""Featured work cards. Each card is its own SVG so each can carry its own link."""

FONT = "'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif"

PROJECTS = [
    {
        "key": "uc-lite",
        "label": "CAPSTONE MVP",
        "title": "UC lite",
        "desc": ["An AI rebooking flow for Urban Company,", "built to lift 90-day repeat bookings"],
        "chips": ["AI", "Vercel", "Neon DB"],
        "live": True,
    },
    {
        "key": "uc-engine",
        "label": "DISCOVERY ENGINE",
        "title": "UC Repeat-Booking Engine",
        "desc": ["Tags 1,600+ public posts to find why", "customers do or don't book again"],
        "chips": ["n8n", "Gemini", "Vercel"],
        "live": True,
        "tag": "DEMO",
    },
    {
        "key": "groww",
        "label": "AI WORKFLOW",
        "title": "Groww Review Pulse",
        "desc": ["Play Store reviews into a weekly product", "pulse, with human approval via MCP"],
        "chips": ["n8n", "MCP", "Python"],
        "live": True,
        "tag": "DEMO",
    },
    {
        "key": "rag",
        "label": "RAG CHATBOT",
        "title": "Facts-only MF Assistant",
        "desc": ["Answers mutual fund questions from 5", "sources, with citations and no advice"],
        "chips": ["RAG", "ChromaDB", "Streamlit"],
        "live": True,
    },
]

PORTFOLIO = [
    ("PRDs", ["PhonePe · failed payments", "Practo · booking confidence"]),
    ("Teardowns", ["Flipkart Minutes", "Rapido"]),
    ("Case studies", ["JioHotstar · market", "District · market", "Urban Company · UX"]),
]


def esc(s):
    return s.replace("&", "&amp;").replace("'", "&#8217;")


def project_card(t, p):
    w, h = 440, 210
    chips, x = [], 24
    for c in p["chips"]:
        cw = len(c) * 7.6 + 22
        chips.append(
            f'<rect x="{x}" y="{h - 46}" width="{cw:.0f}" height="24" rx="12" fill="{t["primary"]}" fill-opacity="0.14" '
            f'stroke="{t["primary"]}" stroke-opacity="0.4"/>'
            f'<text x="{x + cw / 2:.0f}" y="{h - 29.5}" text-anchor="middle" font-family="{FONT}" font-size="12.5" '
            f'font-weight="600" fill="{t["primary"]}">{esc(c)}</text>'
        )
        x += cw + 8
    live = (
        f'<circle cx="{w - 70}" cy="32" r="4" fill="{t["accent"]}"><animate attributeName="opacity" '
        f'values="1;0.3;1" dur="2s" repeatCount="indefinite"/></circle>'
        f'<text x="{w - 60}" y="36.5" font-family="{FONT}" font-size="12" font-weight="700" letter-spacing="1" '
        f'fill="{t["accent"]}">{p.get("tag", "LIVE")}</text>'
        if p.get("live") else ""
    )
    desc = "".join(
        f'<text x="24" y="{108 + i * 22}" font-family="{FONT}" font-size="15" fill="{t["text"]}" opacity="0.78">{esc(line)}</text>'
        for i, line in enumerate(p["desc"])
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t["bg2"]}"/><stop offset="1" stop-color="{t["bg1"]}"/>
    </linearGradient>
    <radialGradient id="glow" cx="1" cy="0" r="1">
      <stop offset="0" stop-color="{t["primary"]}" stop-opacity="0.28"/><stop offset="0.6" stop-color="{t["primary"]}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="url(#g)" stroke="{t["primary"]}" stroke-opacity="0.45"/>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="url(#glow)"/>
  <text x="24" y="37" font-family="{FONT}" font-size="12" font-weight="700" letter-spacing="2" fill="{t["primary"]}">{p["label"]}</text>
  {live}
  <text x="24" y="74" font-family="{FONT}" font-size="22" font-weight="700" fill="{t["text"]}">{esc(p["title"])}</text>
  {desc}
  {"".join(chips)}
  <text x="{w - 24}" y="{h - 28}" text-anchor="end" font-family="{FONT}" font-size="18" fill="{t["muted"]}">&#8599;</text>
</svg>
'''


def portfolio_card(t):
    w, h = 900, 200
    cols = []
    col_w = (w - 48) / len(PORTFOLIO)
    for i, (head, items) in enumerate(PORTFOLIO):
        x = 24 + i * col_w
        rows = "".join(
            f'<circle cx="{x + 4}" cy="{118 + j * 24}" r="3" fill="{t["accent"]}"/>'
            f'<text x="{x + 16}" y="{123 + j * 24}" font-family="{FONT}" font-size="15" fill="{t["text"]}" opacity="0.85">{esc(it)}</text>'
            for j, it in enumerate(items)
        )
        cols.append(
            f'<text x="{x}" y="92" font-family="{FONT}" font-size="13" font-weight="700" letter-spacing="2" '
            f'fill="{t["primary"]}">{head.upper()}</text>{rows}'
        )
        if i:
            cols.append(f'<line x1="{x - 18}" y1="78" x2="{x - 18}" y2="{h - 22}" stroke="{t["muted"]}" stroke-opacity="0.2"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t["bg2"]}"/><stop offset="1" stop-color="{t["bg1"]}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="url(#g)" stroke="{t["accent"]}" stroke-opacity="0.45"/>
  <text x="24" y="44" font-family="{FONT}" font-size="22" font-weight="700" fill="{t["text"]}">PM Portfolio <tspan font-weight="400" fill="{t["muted"]}">· NextLeap</tspan></text>
  <text x="{w - 24}" y="44" text-anchor="end" font-family="{FONT}" font-size="14" font-weight="600" fill="{t["accent"]}">View all pieces &#8599;</text>
  {"".join(cols)}
</svg>
'''


SMALL = [
    {"key": "calendar", "label": "AI AGENT", "title": "Calendar Assistant",
     "desc": "Emails the day's top 2 meetings every morning", "chips": ["n8n", "Groq", "MCP"], "live": False},
    {"key": "tutor", "label": "EDTECH TOOL", "title": "Tutor Module",
     "desc": "Designs a syllabus from a batch's profile", "chips": ["Python", "Streamlit", "SQLite"], "live": True},
    {"key": "zomato", "label": "WEB APP", "title": "Zomato lite",
     "desc": "Restaurant reviews saved to a real database", "chips": ["Next.js", "Neon", "Vercel"], "live": True},
    {"key": "weather", "label": "WEB APP", "title": "Weather Mood",
     "desc": "Live weather with a computed mood badge", "chips": ["JavaScript", "API", "Vercel"], "live": True},
]


def small_card(t, p):
    w, h = 440, 132
    chips, x = [], 24
    for c in p["chips"]:
        cw = len(c) * 7 + 18
        chips.append(
            f'<rect x="{x}" y="{h - 38}" width="{cw:.0f}" height="21" rx="10.5" fill="{t["accent"]}" fill-opacity="0.12" '
            f'stroke="{t["accent"]}" stroke-opacity="0.35"/>'
            f'<text x="{x + cw / 2:.0f}" y="{h - 23.5}" text-anchor="middle" font-family="{FONT}" font-size="11.5" '
            f'font-weight="600" fill="{t["accent"]}">{esc(c)}</text>'
        )
        x += cw + 7
    live = (
        f'<circle cx="{w - 62}" cy="27" r="3.5" fill="{t["accent"]}"/>'
        f'<text x="{w - 53}" y="31" font-family="{FONT}" font-size="11" font-weight="700" letter-spacing="1" '
        f'fill="{t["accent"]}">LIVE</text>' if p["live"] else ""
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="{t["bg2"]}" stroke="{t["accent"]}" stroke-opacity="0.35"/>
  <text x="24" y="31" font-family="{FONT}" font-size="11" font-weight="700" letter-spacing="2" fill="{t["muted"]}">{p["label"]}</text>
  {live}
  <text x="24" y="58" font-family="{FONT}" font-size="18" font-weight="700" fill="{t["text"]}">{esc(p["title"])}</text>
  <text x="24" y="80" font-family="{FONT}" font-size="13.5" fill="{t["text"]}" opacity="0.75">{esc(p["desc"])}</text>
  {"".join(chips)}
  <text x="{w - 22}" y="{h - 22}" text-anchor="end" font-family="{FONT}" font-size="16" fill="{t["muted"]}">&#8599;</text>
</svg>
'''
