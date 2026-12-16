"""Prints this fortnight's colours for the contribution animation, in the
query format the snake generator expects. Used by snake.yml."""
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from themes import THEMES  # noqa: E402
from build import pick_theme  # noqa: E402


def mix(a, b, f):
    a = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * f):02x}" for x, y in zip(a, b))


def main():
    t = THEMES[pick_theme()]
    dark_dots = t.get("dots_dark") or [mix(t["bg2"], "#ffffff", 0.08)] + [mix(t["bg2"], t["primary"], f) for f in (0.35, 0.55, 0.78, 1.0)]
    light_dots = t.get("dots_light") or ["#ebedf0"] + [mix("#ffffff", t["primary"], f) for f in (0.35, 0.55, 0.78, 1.0)]
    lines = [
        f"dark=color_snake={t['accent']}&color_dots={','.join(dark_dots)}",
        f"light=color_snake={t['accent']}&color_dots={','.join(light_dots)}",
    ]
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
