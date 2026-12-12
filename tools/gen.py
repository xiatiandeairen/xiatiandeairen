#!/usr/bin/env python3
"""Generates the profile's pixel-art SVGs into assets/light/ and assets/dark/ (and assets/avatar.png).

Each image comes in a light and a dark version; the README picks one per GitHub theme with <picture>,
so the page looks native on both. Colours follow GitHub's own greys, with one coral accent.
Animation is SMIL whose base values are the complete picture: where it does not run, the image is
still whole. Text on the project cards comes verbatim from real runs (tools/cards.py says where).

  python3 tools/gen.py            write assets/{light,dark}/*.svg
  python3 tools/gen.py --avatar   also write assets/avatar.png (needs cairosvg)
"""
import html
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
MONO = "ui-monospace,'SF Mono',Menlo,Consolas,'Noto Sans Mono CJK SC','PingFang SC',monospace"

THEMES = {
    "light": dict(page="#ffffff", bg="#f6f8fa", border="#d0d7de", fg="#1f2328", dim="#afb8c1", sub="#656d76",
                  acc="#e5534b", ink="#1f2328", outline=None, skin="#f2c9a0", bar="#eaeef2", glint="#ffffff"),
    "dark": dict(page="#0d1117", bg="#161b22", border="#30363d", fg="#e6edf3", dim="#484f58", sub="#8d96a0",
                 acc="#f47067", ink="#0d1117", outline="#3d444d", skin="#e0b48a", bar="#0d1117", glint="#e6edf3"),
}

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
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "0": [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "6": [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."],
    ".": [".....", ".....", ".....", ".....", ".....", ".##..", ".##.."],
    "-": [".....", ".....", ".....", ".###.", ".....", ".....", "....."],
    " ": [".....", ".....", ".....", ".....", ".....", ".....", "....."],
}

# Me: black hair, shades, mouth in the accent colour.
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
# An agent: screen face, antenna, feet.
ROBOT = [
    ".....K.....",
    "....KKK....",
    ".KKKKKKKKK.",
    "KK.......KK",
    "KK.KK.KK.KK",
    "KK.......KK",
    "KK..KKK..KK",
    ".KKKKKKKKK.",
    "..K.....K..",
]

# Commands the header's prompt cycles through, as typed in the run logs (tools/cards.py says where).
TICKER = ["$ agb xcodebuild build -scheme App", "$ aq hold ios-sim", "$ av end 1211-01"]


def text_width(s, block, gap=1):
    return len(s) * (5 + gap) * block - gap * block


def pixel_text(s, x, y, block, fill, gap=1):
    """Block letters as one path; returns (svg, width)."""
    d = []
    cx = x
    for ch in s.upper():
        for r, row in enumerate(FONT[ch]):
            for c, v in enumerate(row):
                if v == "#":
                    d.append(f"M{cx + c * block} {y + r * block}h{block}v{block}h-{block}z")
        cx += (5 + gap) * block
    return f'<path fill="{fill}" d="{"".join(d)}"/>', cx - x - gap * block


def sprite(grid, x, y, b, colors, outline=None):
    """Pixel sprite, one path per colour; an optional one-block outline around the silhouette."""
    pts = {}
    filled = {(r, c) for r, row in enumerate(grid) for c, v in enumerate(row) if v in colors}
    if outline:
        ring = {(r + dr, c + dc) for r, c in filled for dr in (-1, 0, 1) for dc in (-1, 0, 1)} - filled
        pts[outline] = sorted(ring)
    for r, row in enumerate(grid):
        for c, v in enumerate(row):
            if v in colors:
                pts.setdefault(colors[v], []).append((r, c))
    return "".join(
        f'<path fill="{col}" d="{"".join(f"M{x + c * b} {y + r * b}h{b}v{b}h-{b}z" for r, c in p)}"/>'
        for col, p in pts.items()
    )


def blink(content, base, values, key_times, dur):
    """Wrap content in a group whose opacity steps through values; base is the still frame."""
    return (f'<g opacity="{base}">{content}<animate attributeName="opacity" values="{values}" '
            f'keyTimes="{key_times}" calcMode="discrete" dur="{dur}s" repeatCount="indefinite"/></g>')


def card_svg(w, h, body, t, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" role="img" '
        f'aria-label="{html.escape(title)}"><title>{html.escape(title)}</title>'
        f'<rect width="{w}" height="{h}" fill="{t["page"]}"/>'
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="{t["bg"]}" stroke="{t["border"]}" '
        f'stroke-width="2"/>{body}</svg>\n'
    )


def me_colors(t):
    return {"K": t["ink"], "S": t["skin"], "R": t["acc"], "W": t["glint"]}


def header(t):
    W, H, dur, n = 1200, 400, 7.2, 6
    b = [sprite(ME, 72, 64, 13, me_colors(t), t["outline"])]
    for i in range(n):
        col, row = i % 3, i // 3
        x, y = 360 + col * 100, 78 + row * 96
        b.append(sprite(ROBOT, x, y, 7, {"K": t["dim"]}))
        # the agent at work lights up in turn; in the still frame the third one is lit
        lit = sprite(ROBOT, x, y, 7, {"K": t["acc"]})
        if i == 0:
            b.append(blink(lit, 0, "1;0", f"0;{1 / n:.4f}", dur))
        else:
            b.append(blink(lit, 1 if i == 2 else 0, "0;1;0", f"0;{i / n:.4f};{(i + 1) / n:.4f}", dur))
    for k, line in enumerate(["1 HUMAN.", "6 AGENTS.", "0 MEETINGS."]):
        w = text_width(line, 7)
        b.append(pixel_text(line, W - 72 - w, 70 + k * 78, 7, t["acc"] if k == 1 else t["fg"])[0])
    b.append(f'<path d="M2 318H{W - 2}V384a14 14 0 0 1-14 14H16a14 14 0 0 1-14-14z" fill="{t["bar"]}"/>')
    b.append(f'<text x="72" y="370" font-family="{MONO}" font-size="34" fill="{t["acc"]}">$</text>')
    m = len(TICKER)
    for i, cmd in enumerate(TICKER):
        txt = (f'<text x="110" y="370" font-family="{MONO}" font-size="34" fill="{t["fg"]}">'
               f'{html.escape(cmd[2:])}</text>')
        if i == 0:
            b.append(blink(txt, 1, "1;0", f"0;{1 / m:.4f}", dur))
        else:
            b.append(blink(txt, 0, "0;1;0", f"0;{i / m:.4f};{min(1, (i + 1) / m):.4f}", dur))
    return card_svg(W, H, "".join(b), t, "1 human. 6 agents. 0 meetings.")


def section(t, label):
    W, H = 800, 44
    p, w = pixel_text(label, 0, 12, 3, t["fg"])
    body = (
        f'<rect width="{W}" height="{H}" fill="{t["page"]}"/>'
        f'<rect x="0" y="16" width="12" height="12" fill="{t["acc"]}"/><g transform="translate(24 0)">{p}</g>'
        f'<rect x="{24 + w + 20}" y="21" width="{W - 44 - w}" height="2" fill="{t["border"]}"/>'
    )
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" role="img" '
            f'aria-label="{label}"><title>{label}</title>{body}</svg>\n')


def card(t, name, c):
    W, H = 400, 300
    p, _ = pixel_text(name.upper(), 0, 28, 3, t["fg"])
    b = [f'<rect x="28" y="30" width="10" height="17" fill="{t["acc"]}"/><g transform="translate(48 0)">{p}</g>']
    for i, (txt, kind) in enumerate(c["lines"]):
        col = t["acc"] if kind == "cmd" else t["sub"]
        b.append(f'<text x="28" y="{100 + i * 30}" font-family="{MONO}" font-size="19" fill="{col}">'
                 f'{html.escape(txt)}</text>')
    b.append(f'<text x="28" y="234" font-family="{MONO}" font-size="30" font-weight="700" fill="{t["fg"]}">'
             f'{html.escape(c["metric"])}</text>')
    b.append(f'<text x="28" y="268" font-family="{MONO}" font-size="16" fill="{t["sub"]}">'
             f'{html.escape(c["caption"])}</text>')
    return card_svg(W, H, "".join(b), t, f"{name}: {c['metric']}")


def footer(t):
    W, H = 800, 120
    b = [sprite(ME, 28, 14, 6, me_colors(t), t["outline"])]
    for i in range(6):
        b.append(sprite(ROBOT, 160 + i * 52, 42, 4, {"K": t["acc"] if i == 5 else t["dim"]}))
    p, w = pixel_text("SHIP IT.", 0, 39, 6, t["fg"])
    b.append(f'<g transform="translate({W - 36 - w} 0)">{p}</g>')
    return card_svg(W, H, "".join(b), t, "Ship it.")


def avatar_png(path):
    """GitHub avatar: the same character at the keyboard, the team behind, on the dark card grey."""
    import cairosvg

    t = THEMES["dark"]
    W = 460
    b = [f'<rect width="{W}" height="{W}" fill="{t["bg"]}"/>']
    for i, x in enumerate([62, 191, 320]):
        b.append(sprite(ROBOT, x, 52, 7, {"K": t["acc"] if i == 1 else t["dim"]}))
    b.append(sprite(ME, 118, 150, 14, me_colors(t), t["outline"]))
    b.append(f'<rect x="80" y="380" width="300" height="36" fill="{t["border"]}"/>')
    for k in range(9):
        b.append(f'<rect x="{94 + k * 32}" y="392" width="20" height="8" fill="{t["sub"]}"/>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {W}" width="{W}" height="{W}">{"".join(b)}</svg>'
    cairosvg.svg2png(bytestring=svg.encode(), write_to=str(path))


def banner_png(path):
    """LinkedIn banner (1584x396): the header's claim and team on the dark card grey.

    LinkedIn's photo covers the lower-left on desktop, so content stays right of x=520.
    cairosvg can't resolve ui-monospace, so the command line names Menlo directly.
    """
    import cairosvg

    t, W, H, mono = THEMES["dark"], 1584, 396, "Menlo"
    b = [f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>']
    b += [f'<rect x="{x}" y="{y}" width="3" height="3" fill="{t["border"]}"/>'
          for y in range(18, H, 36) for x in range(18, W, 36)]
    for i in range(6):
        b.append(sprite(ROBOT, 560 + i * 86, 70, 6, {"K": t["acc"] if i == 2 else t["dim"]}))
    for k, line in enumerate(["1 HUMAN.", "6 AGENTS.", "0 MEETINGS."]):
        w = text_width(line, 6)
        b.append(pixel_text(line, W - 80 - w, 60 + k * 66, 6, t["acc"] if k == 1 else t["fg"])[0])
    b.append(f'<rect x="560" y="290" width="{W - 640}" height="56" rx="8" fill="{t["page"]}" '
             f'stroke="{t["border"]}" stroke-width="2"/>')
    b.append(f'<text x="584" y="328" font-family="{mono}" font-size="26" fill="{t["acc"]}">$</text>')
    b.append(f'<text x="614" y="328" font-family="{mono}" font-size="26" fill="{t["fg"]}">'
             f'{html.escape(TICKER[0][2:])}</text>')
    # 2.2s: warm build in a fresh worktree, from the agb run log (tools/cards.py)
    b.append(f'<text x="{W - 104}" y="328" font-family="{mono}" font-size="26" fill="{t["sub"]}" '
             f'text-anchor="end">2.2s</text>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{"".join(b)}</svg>'
    cairosvg.svg2png(bytestring=svg.encode(), write_to=str(path))


def main():
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    from cards import CARDS

    written = []
    for name, t in THEMES.items():
        d = OUT / name
        d.mkdir(parents=True, exist_ok=True)
        files = {"header.svg": header(t), "footer.svg": footer(t)}
        for s in ["UPSTREAM", "BUILT", "MORE"]:
            files[f"{s.lower()}.svg"] = section(t, s)
        for proj, c in CARDS.items():
            files[f"card-{proj}.svg"] = card(t, proj, c)
        for f, s in files.items():
            (d / f).write_text(s)
            written.append(f"{name}/{f}")
    if "--avatar" in sys.argv:
        avatar_png(OUT / "avatar.png")
        written.append("avatar.png")
    if "--banner" in sys.argv:
        banner_png(OUT / "linkedin-banner.png")
        written.append("linkedin-banner.png")
    print("\n".join(written))


if __name__ == "__main__":
    main()
