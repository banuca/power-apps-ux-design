"""WCAG 2.2 contrast checker for Power Apps colour tokens.

Usage:
  python -I contrast.py "#5B6470" "#FFFFFF"          one pair (text on background), needs 4.5
  python -I contrast.py "#8C949E" "#FFFFFF" --ui      one pair for large text / UI parts, needs 3.0
  python -I contrast.py --house                       check every house-style pair
  python -I contrast.py --accent "#0B6E79"            check a new accent (and its derived pressed/tint)
  python -I contrast.py --file pairs.txt              lines: FG BG NEED [note]; lines starting // are comments

Exit code 1 if any pair fails, so it can gate a build.
"""
import sys

WHITE = "#FFFFFF"
CANVAS = "#F4F5F7"


def _rgb(h):
    h = h.strip().lstrip("#")
    if len(h) != 6:
        raise ValueError(f"not a 6-digit hex colour: {h}")
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def _hex(c):
    return "#" + "".join(f"{round(v):02X}" for v in c)


def _lum(h):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = _rgb(h)
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def ratio(fg, bg):
    a, b = sorted([_lum(fg), _lum(bg)], reverse=True)
    return (a + 0.05) / (b + 0.05)


def mix(h, other, t):
    a, b = _rgb(h), _rgb(other)
    return _hex([a[i] * (1 - t) + b[i] * t for i in range(3)])


def derive(accent):
    """Pressed = 20% towards black, tint = 90% towards white (house-style rule)."""
    return mix(accent, "#000000", 0.20), mix(accent, WHITE, 0.90)


def accent_pairs(name, accent):
    pressed, tint = derive(accent)
    return [
        (WHITE, accent, 4.5, f"{name}: white on accent"),
        (WHITE, pressed, 4.5, f"{name}: white on pressed {pressed}"),
        (accent, tint, 4.5, f"{name}: accent text on tint {tint}"),
        (accent, WHITE, 4.5, f"{name}: accent text on surface"),
        (accent, CANVAS, 4.5, f"{name}: accent text on canvas"),
    ]


ACCENTS = {"Teal": "#0B6E79", "Indigo": "#4338CA", "Berry": "#A21C5B",
           "Plum": "#7A2E8E", "Ink": "#2E3A4B"}

HOUSE = [
    ("#1B1F24", WHITE, 4.5, "text on surface"),
    ("#1B1F24", CANVAS, 4.5, "text on canvas"),
    ("#5B6470", WHITE, 4.5, "secondary text on surface"),
    ("#5B6470", CANVAS, 4.5, "secondary text on canvas"),
    ("#6B7480", WHITE, 4.5, "tertiary text on surface"),
    ("#8C949E", WHITE, 3.0, "input border on surface"),
    ("#1F7A3D", "#E8F5EC", 4.5, "success on tint"),
    ("#8A5A00", "#FFF4DC", 4.5, "warning on tint"),
    ("#B42318", "#FDECEA", 4.5, "danger on tint"),
    ("#1E5AA8", "#E8F0FB", 4.5, "info on tint"),
    (WHITE, "#1B1F24", 4.5, "snackbar text"),
]


def report(pairs):
    failed = 0
    for fg, bg, need, note in pairs:
        r = ratio(fg, bg)
        ok = r >= need
        failed += not ok
        print(f"{'PASS' if ok else 'FAIL'} {r:5.2f}:1 (need {need}) {fg} on {bg}  {note}")
    print(f"\n{len(pairs) - failed}/{len(pairs)} pass")
    return 1 if failed else 0


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "--house":
        pairs = list(HOUSE)
        for n, a in ACCENTS.items():
            pairs += accent_pairs(n, a)
        return report(pairs)
    if argv[0] == "--accent":
        return report(accent_pairs("new", argv[1]))
    if argv[0] == "--file":
        pairs = []
        with open(argv[1], encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("//"):
                    continue
                p = line.split()
                pairs.append((p[0], p[1], float(p[2]), " ".join(p[3:])))
        return report(pairs)
    need = 3.0 if "--ui" in argv else 4.5
    return report([(argv[0], argv[1], need, "")])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
