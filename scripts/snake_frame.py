"""Wraps the contribution animation with a header (total contributions and
date range), month labels and weekday labels. Used by snake.yml after the
animation is generated in dist/."""
import datetime
import json
import os
import pathlib
import re
import sys
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from themes import THEMES  # noqa: E402
from build import pick_theme  # noqa: E402

FONT = "'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif"
DIST = pathlib.Path("dist")
OUT = pathlib.Path("out")  # dist/ is read-only after the generator runs
USER = os.environ.get("GH_USER", "pranaybhatkar")
CELL = 16  # spacing of the grid in the generated animation


def fetch_calendar():
    """Week start dates and yearly total from GitHub; None if unavailable."""
    token = os.environ.get("GH_TOKEN")
    if not token:
        return None
    query = ('query($u:String!){user(login:$u){contributionsCollection{contributionCalendar'
             '{totalContributions weeks{firstDay}}}}}')
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"u": USER}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            cal = json.load(r)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
        weeks = [datetime.date.fromisoformat(w["firstDay"]) for w in cal["weeks"]]
        return weeks, cal["totalContributions"]
    except Exception as e:  # keep going without the total
        print("Calendar lookup failed:", e)
        return None


def fallback_weeks(n):
    today = datetime.date.today()
    last_sunday = today - datetime.timedelta(days=(today.weekday() + 1) % 7)
    return [last_sunday - datetime.timedelta(weeks=n - 1 - i) for i in range(n)]


def frame(src, dark, weeks, total):
    t = THEMES[pick_theme()]
    raw = src.read_text()
    m = re.match(r'<svg viewBox="([-\d.]+) ([-\d.]+) ([\d.]+) ([\d.]+)"[^>]*>', raw)
    vx, vy, vw, vh = (float(v) for v in m.groups())
    inner = raw[m.end():].rsplit("</svg>", 1)[0]

    left, top, bottom = 34, 46, 30
    W, H = vw + left, vh + top + bottom
    title_c = t["text"] if dark else "#1f2328"
    sub_c = t["muted"] if dark else "#57606a"
    accent = t["primary"]

    def gx(col):  # grid column -> outer x
        return left + (col * CELL - vx)

    def gy(row):
        return top + (row * CELL - vy)

    marks, prev = [], None
    for i, d in enumerate(weeks):
        mark = d + datetime.timedelta(days=6) if i == 0 else d
        if mark.month != prev and i < len(weeks) - 2:
            label = mark.strftime("%b") + (mark.strftime(" &#8217;%y") if mark.month == 1 else "")
            marks.append((i, label))
            prev = mark.month
    if len(marks) > 1 and marks[1][0] - marks[0][0] < 3:
        marks.pop(0)  # avoid two labels side by side at the start
    months = [f'<text x="{gx(i):.0f}" y="{gy(7) + 16:.0f}" font-size="11" fill="{sub_c}">{label}</text>'
              for i, label in marks]
    days = "".join(
        f'<text x="{left - 6}" y="{gy(r) + 10:.0f}" text-anchor="end" font-size="10" fill="{sub_c}">{name}</text>'
        for r, name in ((1, "Mon"), (3, "Wed"), (5, "Fri"))
    )
    start, end = weeks[0], datetime.date.today()
    span = f'{start.strftime("%b %Y")} – {end.strftime("%b %Y")}'
    head = (f'<tspan font-weight="700" fill="{accent}">{total}</tspan> contributions · '
            if total is not None else "")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" viewBox="0 0 {W:.0f} {H:.0f}" '
        f'font-family="{FONT}">'
        f'<text x="{left}" y="22" font-size="15" fill="{title_c}">{head}<tspan fill="{sub_c}">{span}</tspan></text>'
        f'<text x="{W - 8:.0f}" y="22" text-anchor="end" font-size="12" fill="{sub_c}">'
        f'Updated {end.strftime("%d %b %Y")}</text>'
        f'{days}{"".join(months)}'
        f'<svg x="{left}" y="{top}" width="{vw:.0f}" height="{vh:.0f}" viewBox="{vx:g} {vy:g} {vw:g} {vh:g}" overflow="visible">'
        f'{inner}</svg></svg>\n'
    )


def main():
    srcs = {"snake-dark.svg": True, "snake-light.svg": False}
    sample = (DIST / "snake-dark.svg").read_text()
    n_cols = len(set(re.findall(r'<rect[^>]*?x="(\d+)"', sample))) or 53
    cal = fetch_calendar()
    weeks, total = cal if cal else (fallback_weeks(n_cols), None)
    OUT.mkdir(exist_ok=True)
    for name, dark in srcs.items():
        (OUT / name).write_text(frame(DIST / name, dark, weeks, total))
    print(f"Framed {len(srcs)} files; weeks={len(weeks)} total={total}")


if __name__ == "__main__":
    main()
