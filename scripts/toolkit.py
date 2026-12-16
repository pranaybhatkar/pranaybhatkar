"""Toolkit section: grouped skill chips."""

FONT = "'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif"

GROUPS = [
    ("Product craft", ["PRDs", "KPI trees", "User research", "Competitor analysis", "Wireframing", "Teardowns"]),
    ("Design & prototyping", ["Figma", "Whimsical", "Lovable"]),
    ("AI & automation", ["n8n", "MCP", "Gemini", "Groq", "RAG", "ChromaDB"]),
    ("Build & ship", ["Next.js", "Streamlit", "Vercel", "Neon", "Cursor", "Postman", "Git"]),
    ("Languages & data", ["Python", "SQL", "JavaScript", "HTML / CSS", "C++", "MongoDB"]),
]


def toolkit(t):
    w = 960
    label_w = 222
    row_h = 54
    top = 78
    h = top + row_h * len(GROUPS) + 22
    rows = []
    for i, (name, items) in enumerate(GROUPS):
        y = top + i * row_h
        color = t["primary"] if i % 2 == 0 else t["accent"]
        rows.append(
            f'<text x="32" y="{y + 22}" font-family="{FONT}" font-size="13" font-weight="700" letter-spacing="1.5" '
            f'fill="{color}">{name.upper().replace("&", "&amp;")}</text>'
        )
        x = label_w + 20
        for j, item in enumerate(items):
            cw = len(item) * 7.6 + 22
            rows.append(
                f'<g class="chip" style="animation-delay:{0.08 * (i * 4 + j):.2f}s">'
                f'<rect x="{x:.0f}" y="{y}" width="{cw:.0f}" height="32" rx="16" fill="{color}" fill-opacity="0.12" '
                f'stroke="{color}" stroke-opacity="0.45"/>'
                f'<text x="{x + cw / 2:.0f}" y="{y + 21}" text-anchor="middle" font-family="{FONT}" font-size="14" '
                f'font-weight="600" fill="{t["text"]}">{item.replace("&", "&amp;")}</text></g>'
            )
            x += cw + 8
        if i < len(GROUPS) - 1:
            rows.append(f'<line x1="32" y1="{y + row_h - 11}" x2="{w - 32}" y2="{y + row_h - 11}" '
                        f'stroke="{t["muted"]}" stroke-opacity="0.12"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t["bg1"]}"/><stop offset="1" stop-color="{t["bg2"]}"/>
    </linearGradient>
  </defs>
  <style>
    .chip {{ animation: pop 0.6s ease-out both; }}
    @keyframes pop {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
  </style>
  <rect width="{w}" height="{h}" rx="18" fill="url(#g)"/>
  <text x="{w / 2}" y="46" text-anchor="middle" font-family="{FONT}" font-size="26" font-weight="700" fill="{t["text"]}">Toolkit</text>
  {"".join(rows)}
</svg>
'''
