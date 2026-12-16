"""Builds the profile's SVG assets in the chosen theme.

Usage: python scripts/build.py [theme-key]
With no key, the theme is picked from the current 4-hour slot, cycling
through all themes in ROTATION.
"""
import datetime
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from themes import THEMES, ROTATION, HOURS_PER_THEME, PERMANENT_THEME  # noqa: E402
from parts import typing, quote, button, BUTTONS  # noqa: E402
from timeline import timeline  # noqa: E402
from toolkit import toolkit  # noqa: E402
from cards import PROJECTS, SMALL, project_card, small_card, portfolio_card  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONT = "'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif"


def pick_theme():
    if len(sys.argv) > 1 and sys.argv[1] in THEMES:
        return sys.argv[1]
    if PERMANENT_THEME:
        return PERMANENT_THEME
    # 4-hour slots counted from midnight UTC on 16 Dec 2026.
    start = datetime.datetime(2026, 12, 16, tzinfo=datetime.timezone.utc)
    now = datetime.datetime.now(datetime.timezone.utc)
    slot = int((now - start).total_seconds() // (HOURS_PER_THEME * 3600))
    return ROTATION[slot % len(ROTATION)]


def wave_path(width, height, base, amp, length):
    """A repeating wave, two widths long so it can slide seamlessly."""
    d = f"M0 {base}"
    x = 0
    up = True
    while x < width * 2:
        cx = x + length / 2
        cy = base - amp if up else base + amp
        d += f" Q{cx} {cy} {x + length} {base}"
        x += length
        up = not up
    d += f" L{width * 2} {height} L0 {height} Z"
    return d


def banner(t):
    w, h = 1200, 300
    stars = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{t["text"]}" opacity="0.5">'
        f'<animate attributeName="opacity" values="0.15;0.7;0.15" dur="{d}s" repeatCount="indefinite"/></circle>'
        for x, y, r, d in [
            (90, 50, 1.4, 4), (210, 95, 1, 5), (330, 40, 1.2, 6), (470, 70, 1, 4.5),
            (1010, 45, 1.3, 5.5), (1120, 90, 1, 4), (880, 30, 1.1, 6.5), (760, 85, 0.9, 5),
        ]
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{t["bg1"]}"/>
      <stop offset="1" stop-color="{t["bg2"]}"/>
    </linearGradient>
    <radialGradient id="sun" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{t["primary"]}" stop-opacity="0.95"/>
      <stop offset="0.55" stop-color="{t["accent"]}" stop-opacity="0.45"/>
      <stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="title" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t["text"]}"/>
      <stop offset="1" stop-color="{t["muted"]}"/>
    </linearGradient>
    <clipPath id="frame"><rect width="{w}" height="{h}" rx="18"/></clipPath>
  </defs>
  <style>
    .w1 {{ animation: slide 14s linear infinite; }}
    .w2 {{ animation: slide 9s linear infinite reverse; }}
    .sun {{ animation: glow 6s ease-in-out infinite; transform-origin: 960px 190px; }}
    .fade {{ animation: rise 1.4s ease-out both; }}
    .fade2 {{ animation: rise 1.4s ease-out 0.4s both; }}
    @keyframes slide {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-{w}px); }} }}
    @keyframes glow {{ 0%,100% {{ transform: scale(1); opacity: .9; }} 50% {{ transform: scale(1.06); opacity: 1; }} }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: translateY(0); }} }}
  </style>
  <g clip-path="url(#frame)">
    <rect width="{w}" height="{h}" fill="url(#sky)"/>
    {stars}
    <circle class="sun" cx="960" cy="190" r="120" fill="url(#sun)"/>
    <path class="w1" d="{wave_path(w, h, 235, 14, 200)}" fill="{t["wave1"]}" opacity="0.9"/>
    <path class="w2" d="{wave_path(w, h, 258, 10, 150)}" fill="{t["wave2"]}"/>
    <g class="fade">
      <text x="80" y="140" font-family="{FONT}" font-size="64" font-weight="700" fill="url(#title)" letter-spacing="1">Pranay Bhatkar</text>
    </g>
    <g class="fade2">
      <rect x="82" y="162" width="56" height="4" rx="2" fill="{t["primary"]}"/>
      <text x="80" y="200" font-family="{FONT}" font-size="22" fill="{t["muted"]}" letter-spacing="0.5">Product Manager <tspan fill="{t["primary"]}">·</tspan> Engineer <tspan fill="{t["primary"]}">·</tspan> Data <tspan fill="{t["primary"]}">·</tspan> Law</text>
    </g>
  </g>
</svg>
'''


def footer(t):
    w, h = 1200, 170
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{t["bg2"]}"/><stop offset="1" stop-color="{t["bg1"]}"/>
    </linearGradient>
    <clipPath id="frame"><rect width="{w}" height="{h}" rx="18"/></clipPath>
  </defs>
  <style>
    .w1 {{ animation: slide 16s linear infinite; }}
    .w2 {{ animation: slide 11s linear infinite reverse; }}
    @keyframes slide {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-{w}px); }} }}
  </style>
  <g clip-path="url(#frame)">
    <path class="w1" d="{wave_path(w, h, 46, 14, 200)}" fill="{t["wave1"]}" opacity="0.85"/>
    <path class="w2" d="{wave_path(w, h, 66, 10, 150)}" fill="url(#sea)"/>
    <text x="{w / 2}" y="118" text-anchor="middle" font-family="{FONT}" font-size="20" fill="{t["text"]}">Thanks for stopping by <tspan fill="{t["primary"]}">·</tspan> let&#8217;s build products people come back to</text>
    <text x="{w / 2}" y="146" text-anchor="middle" font-family="{FONT}" font-size="13" letter-spacing="2" fill="{t["muted"]}">MUMBAI, INDIA</text>
  </g>
</svg>
'''


def main():
    key = pick_theme()
    t = THEMES[key]
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / "banner.svg").write_text(banner(t))
    (ASSETS / "typing.svg").write_text(typing(t))
    (ASSETS / "quote.svg").write_text(quote(t))
    (ASSETS / "timeline.svg").write_text(timeline(t))
    for p in PROJECTS:
        (ASSETS / f"card-{p['key']}.svg").write_text(project_card(t, p))
    for p in SMALL:
        (ASSETS / f"card-{p['key']}.svg").write_text(small_card(t, p))
    (ASSETS / "card-portfolio.svg").write_text(portfolio_card(t))
    (ASSETS / "toolkit.svg").write_text(toolkit(t))
    (ASSETS / "footer.svg").write_text(footer(t))
    for key, label in BUTTONS:
        (ASSETS / f"btn-{key}.svg").write_text(button(t, key, label))
    print(f"Built assets in theme: {t['name']}")


if __name__ == "__main__":
    main()
