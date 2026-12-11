#!/usr/bin/env python3
"""Generates the profile's pixel-art SVGs into assets/ (and the avatar PNG with --avatar).

Every SVG has an opaque full-size background, so it reads the same on GitHub's light and dark themes,
and carries its animation as SMIL whose base values are the complete picture: where animation does not
run, the first frame is still whole. Replay text comes verbatim from real runs; the lines are in
tools/replays.py, which says where the logs are.

  python3 tools/gen.py            write assets/*.svg
  python3 tools/gen.py --avatar   also write assets/avatar.png (needs cairosvg)
"""
import html
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

ORANGE = "#FF5722"
INK = "#111111"
PAPER = "#FFF4EC"
SKIN = "#F2C9A0"
RED = "#E53935"
DIM = "#8B949E"
GREEN = "#3FB950"
MONO = "ui-monospace,'SF Mono',Menlo,Consolas,'Noto Sans Mono CJK SC','PingFang SC',monospace"

# 5x7 block font: one string per row, '#' is a lit block.
FONT = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".####", "#....", "#....", "#....", "#....", "#....", ".####"],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".####", "#....", "#....", "#..##", "#...#", "#...#", ".###."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "J": ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "0": [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."],
    ".": [".....", ".....", ".....", ".....", ".....", ".##..", ".##.."],
    "-": [".....", ".....", ".....", ".###.", ".....", ".....", "....."],
    "/": ["....#", "...#.", "...#.", "..#..", ".#...", ".#...", "#...."],
    ">": [".#...", "..#..", "...#.", "....#", "...#.", "..#..", ".#..."],
    "_": [".....", ".....", ".....", ".....", ".....", ".....", "#####"],
    " ": [".....", ".....", ".....", ".....", ".....", ".....", "....."],
}

# Me: black hair, shades, red mouth (the same character as the X avatar).
ME = [
    "....KKKKKKKK....",
    "...KKKKKKKKKK...",
    "..KKKKKKKKKKKK..",
    "..KKSSSSSSSSKK..",
    "..SSSSSSSSSSSS..",
    ".KKKKKKKKKKKKKK.",
    ".KWKKKKKKWKKKKK.",
    "..KKKKKSSKKKKK..",
    "..SSSSSSSSSSSS..",
    "..SSSSSRRRSSSS..",
    "...SSSSSSSSSS...",
    "....SSSSSSSS....",
    "..KKKKKKKKKKKK..",
    ".KKKKKKKKKKKKKK.",
    "KKKKKKKKKKKKKKKK",
]
ROBOT = [
    ".....K.....",
    "....KKK....",
    "KKKKKKKKKKK",
    "KKKKKKKKKKK",
    "KKK..K..KKK",
    "KKK..K..KKK",
    "KKKKKKKKKKK",
    "KKK.....KKK",
    "KKKKKKKKKKK",
]
COLORS = {"K": INK, "S": SKIN, "R": RED, "W": "#FFFFFF", "O": ORANGE}


def text_width(s, block, gap=1):
    return len(s) * (5 + gap) * block - gap * block


def pixel_text(s, x, y, block, fill, gap=1):
    """Block letters as one path; returns (svg, width)."""
    d = []
    cx = x
    for ch in s.upper():
        glyph = FONT[ch]
        for r, row in enumerate(glyph):
            for c, v in enumerate(row):
                if v == "#":
                    d.append(f"M{cx + c * block} {y + r * block}h{block}v{block}h-{block}z")
        cx += (5 + gap) * block
    return f'<path fill="{fill}" d="{"".join(d)}"/>', cx - x - gap * block


def sprite(grid, x, y, block, extra=""):
    by_color = {}
    for r, row in enumerate(grid):
        for c, v in enumerate(row):
            if v in COLORS:
                by_color.setdefault(v, []).append(f"M{x + c * block} {y + r * block}h{block}v{block}h-{block}z")
    return "".join(f'<path fill="{COLORS[k]}" d="{"".join(v)}"{extra}/>' for k, v in by_color.items())


def svg(w, h, body, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" role="img" '
        f'aria-label="{html.escape(title)}"><title>{html.escape(title)}</title>{body}</svg>\n'
    )


def header():
    W, H = 1200, 440
    b = [f'<rect width="{W}" height="{H}" fill="{ORANGE}"/>']
    # me, big, bottom-left
    b.append(sprite(ME, 48, 92, 14))
    b.append(pixel_text("me", 128, 312, 5, INK)[0])
    # six agents, lighting up in turn (base: all ink, so a still frame is whole)
    for i in range(6):
        col, row = i % 3, i // 3
        x, y = 300 + col * 102, 96 + row * 104
        b.append(sprite(ROBOT, x, y, 8))
        begin = i * 0.6
        b.append(
            f'<g fill="{PAPER}" opacity="0"><rect x="{x + 24}" y="{y + 32}" width="16" height="16"/>'
            f'<rect x="{x + 48}" y="{y + 32}" width="16" height="16"/>'
            f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.02;0.12;0.14;1" dur="7.2s" '
            f'begin="{begin}s" repeatCount="indefinite"/></g>'
        )
    b.append(pixel_text("my team", 378, 312, 5, INK)[0])
    # the claim, right-aligned like the X banner
    for k, line in enumerate(["1 HUMAN.", "6 AGENTS.", "0 MEETINGS."]):
        w = text_width(line, 8)
        b.append(pixel_text(line, W - 48 - w, 76 + k * 88, 8, INK)[0])
    # ticker: the three commands, one at a time (base: the first one shows)
    ticker = [
        "$ agb xcodebuild build -scheme App",
        "$ aq hold ios-sim",
        "$ av end 1211-01",
    ]
    b.append(f'<rect x="0" y="360" width="{W}" height="80" fill="{INK}"/>')
    n = len(ticker)
    for i, t in enumerate(ticker):
        base = "1" if i == 0 else "0"
        a, z = i / n, (i + 1) / n
        vals = ";".join(["1" if (j == i) else "0" for j in range(n)] + ["1" if i == 0 else "0"])
        kt = ";".join(f"{j / n:.4f}" for j in range(n)) + ";1"
        b.append(
            f'<text x="48" y="414" font-family="{MONO}" font-size="40" fill="{PAPER}" opacity="{base}">'
            f'{html.escape(t)}<animate attributeName="opacity" values="{vals}" keyTimes="{kt}" '
            f'calcMode="discrete" dur="7.2s" repeatCount="indefinite"/></text>'
        )
    b.append(
        f'<rect x="1120" y="384" width="24" height="40" fill="{ORANGE}">'
        f'<animate attributeName="opacity" values="1;0;1" keyTimes="0;0.5;1" calcMode="discrete" dur="1s" '
        f'repeatCount="indefinite"/></rect>'
    )
    return svg(W, H, "".join(b), "1 human. 6 agents. 0 meetings. — Tao Xia")


def section(label):
    W, H = 800, 76
    b = [f'<rect width="{W}" height="{H}" fill="{INK}"/>']
    b.append(sprite(ROBOT, 20, 18, 6).replace(INK, ORANGE))
    p, _ = pixel_text(label, 96, 17, 6, ORANGE)
    b.append(p)
    b.append(f'<rect x="{W - 44}" y="30" width="24" height="18" fill="{ORANGE}"/>')
    return svg(W, H, "".join(b), label)


def replay(name, lines, dur=12.0):
    """A terminal window replaying real output. Each entry: (text, kind) kind in cmd|out|ok|warn."""
    W = 800
    top, lh = 76, 40
    H = top + 24 + lh * len(lines) + 44
    b = [f'<rect width="{W}" height="{H}" fill="{INK}"/>']
    b.append(f'<rect width="{W}" height="56" fill="#1E1E1E"/>')
    for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        b.append(f'<rect x="{22 + i * 26}" y="20" width="16" height="16" fill="{c}"/>')
    p, w = pixel_text(name, 0, 14, 4, ORANGE)
    b.append(f'<g transform="translate({(W - w) / 2:.0f} 0)">{p}</g>')
    colors = {"cmd": ORANGE, "out": PAPER, "ok": GREEN, "warn": "#F0B429", "dim": DIM}
    n = len(lines)
    step = 0.3 / n  # lines arrive over the first 30% of the loop, then hold
    for i, (t, kind) in enumerate(lines):
        y = top + 24 + lh * i + 28
        at = i * step
        b.append(
            f'<text x="24" y="{y}" font-family="{MONO}" font-size="28" fill="{colors[kind]}" '
            f'xml:space="preserve">{html.escape(t)}'
            f'<animate attributeName="opacity" values="0;1;1" keyTimes="0;{at:.4f};1" calcMode="discrete" '
            f'dur="{dur}s" repeatCount="indefinite"/></text>'
        )
    b.append(
        f'<text x="{W - 24}" y="{H - 14}" text-anchor="end" font-family="{MONO}" font-size="16" '
        f'fill="{DIM}">replayed from a real run</text>'
    )
    return svg(W, H, "".join(b), f"{name}: replay of a real run")


def footer():
    W, H = 800, 120
    b = [f'<rect width="{W}" height="{H}" fill="{ORANGE}"/>']
    b.append(sprite(ME, 24, 12, 6))
    for i in range(6):
        x = 150 + i * 52
        b.append(sprite(ROBOT, x, 44, 4))
        b.append(
            f'<g fill="{PAPER}" opacity="0"><rect x="{x + 12}" y="60" width="8" height="8"/>'
            f'<rect x="{x + 24}" y="60" width="8" height="8"/>'
            f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;0.05;0.15;1" dur="6s" '
            f'begin="{i * 0.5}s" repeatCount="indefinite"/></g>'
        )
    p, w = pixel_text("SHIP IT.", 0, 40, 6, INK)
    b.append(f'<g transform="translate({W - 28 - w} 0)">{p}</g>')
    return svg(W, H, "".join(b), "Ship it.")


def avatar_svg():
    """The GitHub avatar: same character, different scene — at the keyboard, the team behind."""
    W = 460
    b = [f'<rect width="{W}" height="{W}" fill="{ORANGE}"/>']
    for i, x in enumerate([40, 176, 312]):
        b.append(sprite(ROBOT, x, 40, 12))
    b.append(sprite(ME, 118, 150, 14))
    b.append(f'<rect x="60" y="384" width="340" height="40" fill="{INK}"/>')
    for k in range(10):
        b.append(f'<rect x="{74 + k * 32}" y="394" width="22" height="8" fill="{PAPER}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {W}" width="{W}" height="{W}">{"".join(b)}</svg>'


def main():
    OUT.mkdir(exist_ok=True)
    files = {
        "header.svg": header(),
        "upstream.svg": section("UPSTREAM"),
        "built.svg": section("BUILT"),
        "more.svg": section("MORE"),
        "footer.svg": footer(),
    }
    from replays import REPLAY_LINES  # noqa: E402  (tools/replays.py: the lines, copied from the logs)

    for name, lines in REPLAY_LINES.items():
        files[f"replay-{name}.svg"] = replay(name, lines)
    for f, s in files.items():
        (OUT / f).write_text(s)
    if "--avatar" in sys.argv:
        import cairosvg

        cairosvg.svg2png(bytestring=avatar_svg().encode(), write_to=str(OUT / "avatar.png"))
    print("\n".join(sorted(files)))


if __name__ == "__main__":
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    main()
