"""The first picture of my profile: a corridor in the style of the shooters of 1993,
walked by a tiny raycaster, with me in the status bar."""
import base64, math, struct, zlib

from pixel import *  # noqa: F403

W, VIEW, BAR = 240, 104, 33
HORIZON, FRAMES, PERIOD, SPREAD = 48, 16, 4, .8
BLACK = "#07080d"


def rgb(c): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))

BASE = {"mortar": "#2b1d1a", "brick": "#8a5038", "brick2": "#74402f", "edge": "#b06c48", "steel": "#6b7686", "steel2": "#4c5563", "rivet": "#a9b4c2",
        "yellow": "#d9a441", "dark": "#14161f", "glass": "#0b1712", "code": "#58e08a", "code2": "#e6c35c", "code3": "#6fb7ff",
        "floor": "#59463a", "floor2": "#4a392f", "gap": "#241a17", "ceil": "#343a48", "ceil2": "#2a2f3b", "lamp": "#fff1c4", "red": "#e0523f"}


def wall(kind, u, v):
    """The colour at one of 32 x 32 pixels of a wall."""
    if kind == "brick":
        row = v // 8
        if v % 8 == 0 or (u + row % 2 * 8) % 16 == 0: return "mortar"
        if v % 8 == 1: return "edge"
        return "brick" if ((u + row % 2 * 8) // 16 * 7 + row * 5) % 3 else "brick2"
    if kind == "pillar":
        if v < 3 or v > 28: return "steel2"
        if 12 <= v < 19: return "yellow" if (u + v) // 4 % 2 else "dark"
        if u in (2, 29) and v % 6 == 4: return "rivet"
        return "steel2" if u in (0, 31) or v in (3, 11, 19, 28) else "steel"
    # A monitor on the wall, full of code.
    if v < 3 or v > 28 or u in (0, 31): return "steel2"
    if 5 <= u <= 26 and 6 <= v <= 20:
        if u in (5, 26) or v in (6, 20): return "dark"
        line = (v - 8) // 2
        if v % 2 == 0 and 0 <= line < 6:
            start, end = 7 + (0, 2, 4, 4, 2, 0)[line], (17, 22, 19, 24, 15, 11)[line]
            if start <= u < end and u != start + 4: return ("code", "code3", "code2")[(line + (u > start + 4)) % 3]
        return "glass"
    if v in (23, 24) and u % 4 in (1, 2) and 6 < u < 25: return "red" if u < 9 else "rivet"
    return "steel"


def solid(x, y): return x < 1 or x > 4 or (x in (1, 4) and y % PERIOD < 2)


def frame(n):
    """One picture of the corridor as rows of (colour, light)."""
    px, py = 3.0001, n * PERIOD / FRAMES + .011
    out = [[None] * W for _ in range(VIEW)]
    for col in range(W):
        rx, ry = (2 * (col + .5) / W - 1) * SPREAD, 1.0
        mx, my = int(px), int(py)
        dx, dy = abs(1 / rx) if rx else 1e9, abs(1 / ry)
        sx, sy = (1 if rx > 0 else -1), 1
        tx, ty = ((mx + 1 - px) if rx > 0 else (px - mx)) * dx, (my + 1 - py) * dy
        while True:
            if tx < ty: dist, tx, mx, side = tx, tx + dx, mx + sx, 0
            else: dist, ty, my, side = ty, ty + dy, my + sy, 1
            if solid(mx, my) or dist > 16: break
        height = W / (2 * SPREAD) / max(dist, .05)
        top = HORIZON - height / 2
        hit = (py + dist * ry) if side == 0 else (px + dist * rx)
        u = int((hit % 1) * 32)
        kind = "pillar" if side else ("screen" if mx in (0, 5) else "brick")
        for y in range(VIEW):
            v = (y + .5 - top) / height
            if 0 <= v < 1:
                out[y][col] = (wall(kind, u, int(v * 32)), int(dist * .72 + side * .8)) if dist <= 16 else ("dark", 9)
                continue
            far = .5 * W / (2 * SPREAD) / abs(y + .5 - HORIZON)
            fx, fy = px + far * rx, py + far * ry
            light = int(far * .72)
            if y > HORIZON:
                gap = min(fx % 1, fy % 1) < .05
                c = "gap" if gap else ("floor" if (int(fx) + int(fy)) % 2 else "floor2")
            elif .25 < (fx % 2) / 2 < .75 and int(fy) % 2 == 0 and .3 < fy % 1 < .7: c, light = "lamp", max(0, light - 3)
            else: c = "gap" if min(fx % 1, fy % 1) < .04 else ("ceil" if int(fy) % 2 else "ceil2")
            out[y][col] = (c, light)
    return out


def corridor():
    """All pictures side by side as one PNG with a palette."""
    frames = [frame(n) for n in range(FRAMES)]
    index, palette, raw = {}, [], bytearray()
    for y in range(VIEW):
        raw.append(0)
        for f in frames:
            for name, light in f[y]:
                k = min(light, 8) / 8
                c = tuple(int(a * (1 - k) + b * k) for a, b in zip(rgb(BASE[name]), rgb(BLACK)))
                if c not in index: index[c] = len(palette); palette.append(c)
                raw.append(index[c])
    assert len(palette) <= 256, len(palette)
    chunk = lambda kind, data: struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W * FRAMES, VIEW, 8, 3, 0, 0, 0)) + chunk(b"PLTE", b"".join(bytes(c) for c in palette))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))
    return "data:image/png;base64," + base64.b64encode(png).decode()


def mirror(half): return [r[::-1] + r for r in half]

BUG = mirror(["....K.......", "....KK......", "....K.......", "KKKK........", "GGGGKKK.....", "LLGGGGGK....", "LGGEEEGGK...", "GGEEeEEGK...", "GGEEEWEGKKKK", "GGGEEEGGKVVV",
              "gGGGGGGKVVVV", "gggGGgKVVVVV", "KKKKKKKVVVV.", "MKKMK.KVVV..", "MK.MK..KK...", "KKKK........", "GLGGKK......", "gGgGGGK.KK..", "GGGGgGGKK...", "ggGgGGK..KK.", "GGGgGK.KKK..", "gGGgK....K..", "KKKK........"])
BUG2 = mirror([r.replace("V", ".") if i in (8, 9, 10) else r for i, r in enumerate(["....K.......", "....KK......", "....K.......", "KKKK........", "GGGGKKK.....", "LLGGGGGK....", "LGGEEEGGK...", "GGEEeEEGK...", "GGEEEWEGK...", "GGGEEEGGKK..",
              "gGGGGGGKVVK.", "gggGGgKVVVVK", "KKKKKKKVVVVV", "MKKMK.KVVVVV", "MK.MK..KVVVV", "KKKK....KKK.", "GLGGKK......", "gGgGGGK.KK..", "GGGGgGGKK...", "ggGgGGK..KK.", "GGGgGK.KKK..", "gGGgK....K..", "KKKK........"])])
BUG_C = {"K": BLACK, "G": GREEN, "g": TEAL, "L": LIME, "E": RED, "e": YELLOW, "W": WHITE, "V": CYAN, "M": SILVER}
BOOM = [["....KK....", "..KLLLLK..", ".KLYYYYLK.", "KLYWWWWYLK", "KLYWWWWYLK", ".KLYYYYLK.", "..KLLLLK..", "....KK...."],
        ["L..G...L...G", "..L..G...L..", ".G..LL..G...", "...L..L....L", "L.G....G..G.", "..L.G..L....", "G....L....L.", "...G...G...."],
        ["G.......g...", "............", "...g.....G..", "............", ".G....g.....", "..........g.", "...g........", ".......G...."]]
BOOM_C = {"K": GREEN, "L": LIME, "Y": YELLOW, "W": WHITE, "G": GREEN, "g": TEAL}
MUG = ["...s..s.....", "..s..s......", "...s..s.....", "KKKKKKKKK...", "KCCCCCCCKKK.", "KWWWWWWWK.K.", "KWSSSSSWK.K.", "KWWWWWWWKKK.", "KSWWWWWSK...", ".KKKKKKK...."]
MUG_C = {"K": BLACK, "W": WHITE, "S": SILVER, "C": "#7a4a2b", "s": STEEL}


def gauntlet(g, cx, bottom):
    """My red glove, seen from behind it."""
    dark, mid, red, light = "#4a1220", "#8c2338", "#c93b4a", "#f07a6a"
    def shade(i, w): return light if w * .22 <= i < w * .34 else red if w * .1 <= i < w * .62 else mid if i < w * .86 else dark
    top = bottom - 50
    for y in range(50):
        if y < 22: w = (12, 18, 22, 24, 26, 27, 28, 28, 28, 28, 28, 28, 28, 27, 27, 26, 26, 25, 24, 24, 23, 23)[y]
        else: w = 24 + (y - 22) * 14 // 28
        for i in range(-1, w + 1):
            c = BLACK if i in (-1, w) else shade(i, w)
            if y >= 22 and (y - 22) % 7 == 0: c = BLACK
            elif y >= 22 and (y - 22) % 7 == 1 and 0 <= i < w: c = light if i < w * .6 else red
            g.px[cx - w // 2 + i, top + y] = c
    for k in range(4):  # knuckles
        x = cx - 13 + k * 7
        g.rect(x, top + 1, 6, 6, BLACK).rect(x + 1, top + 1, 4, 5, red).rect(x + 1, top + 1, 2, 2, light).rect(x, top + 8, 6, 1, dark)
    g.rect(cx - 18, top + 9, 6, 12, BLACK).rect(cx - 17, top + 10, 5, 10, red).rect(cx - 17, top + 10, 2, 5, light)
    for (dx, dy) in ((i, j) for i in range(-6, 7) for j in range(-6, 7)):  # the stone
        r = dx * dx + dy * dy
        if r <= 40: g.px[cx + dx, top + 15 + dy] = BLACK if r > 30 else YELLOW if r > 19 else GREEN if dx + dy > -1 else LIME
    g.rect(cx - 2, top + 12, 2, 2, WHITE)
    for side in (-1, 1):  # golden spikes
        for k, y0 in enumerate((26, 36)):
            for j in range(9):
                n = 9 - j
                for i in range(n):
                    x = cx + side * (14 + (y0 + j - 22) // 4 + i)
                    g.px[x, top + y0 + j - i // 2] = BLACK if i == n - 1 or j == 8 else (YELLOW if j < 4 else ORANGE)
    return g


def face(look, grin=False):
    rows = ["......KKKKKKKK......", "....KKccccccccKK....", "...KcdccccccccccK...", "..KcdccccccccccccK..", "..KcccccccccccccCK..", "..KccccccccccccCCK..",
            ".KKKKKKKKKKKKKKKKKK.", ".KdccccccccccccccCK.", ".KKKKKKKKKKKKKKKKKK.", "..KhhShSSSSShShhhK..", "..KhSSSSSSSSSSSShK..", ".KSKKKKKKSSKKKKKKSK.", ".KSKWWWWKKKKWWWWKSK.",
            ".KSKWWWWKSSKWWWWKSK.", ".KsKKKKKKSsKKKKKKsK.", "..KSSSSSSSsSSSSSSK..", "..KSSSSSSssSSSSSSK..", "..KsSSSSSSSSSSSSsK..", "...KSSSmmmmmmSSSK...", "...KsSSSSSSSSSSsK...", "....KsSSSssSSSsK....",
            ".....KKssssssKK.....", "...KKaaKssssKaaKK...", "..KaaaAKKKKKKAaaaK.."]
    if grin: rows[17:20] = ["..KsSSmSSSSSSmSSsK..", "...KSSmWWWWWWmSSK...", "...KsSSmmmmmmSSsK..."]
    g = Grid().art(0, 0, rows, {"K": BLACK, "c": SLATE, "d": STEEL, "C": "#232a40", "h": "#1b1a24", "S": "#f0c6a0", "s": "#c98f6e", "W": WHITE, "m": "#7a2f35", "a": STEEL, "A": SLATE})
    for x in (4, 12): g.rect(x + look, 12, 2, 2, BLACK)
    return g

TUX = ["......KKKKK.....", ".....KKKKKKK....", ".....KWWKWWK....", ".....KWKKKWK....", ".....KKYYYKK....", ".....KYYYYYK....", "....KKWYYYWKK...", "...KKWWWWWWWKK..", "..KKWWWWWWWWWKK.",
       "..KKWWWWWWWWWKK.", ".KKKWWWWWWWWWKKK", ".KKKWWWWWWWWWKKK", "..KKWWWWWWWWWKK.", ".YYYKWWWWWWWKYYY", "YYYYYKKKKKKKYYYYY"[:16], ".YYYY.......YYYY"]
TUX_C = {"K": "#10121b", "W": WHITE, "Y": YELLOW}


def digits(g, right, y, s):
    """Big red numbers, right aligned."""
    x = right - sum(12 for _ in s) + 2
    for k in s:
        for j, row in enumerate(BIG[k].split()):
            for i, on in enumerate(row):
                if on == "1": g.rect(x + i * 2 + 1, y + j * 2 + 1, 2, 2, "#3d0d14")
        for j, row in enumerate(BIG[k].split()):
            for i, on in enumerate(row):
                if on == "1": g.rect(x + i * 2, y + j * 2, 2, 1, "#ff6a55").rect(x + i * 2, y + j * 2 + 1, 2, 1, "#b8202f")
        x += 12


def bar(stars):
    g = Grid()
    top, tone = VIEW, ["#5a5f6b", "#555a66", "#606572", "#50545f"]
    for y in range(BAR):
        for x in range(W): g.px[x, top + y] = tone[(x * 7 + y * 13 + x * y % 11) % 4]
    g.rect(0, top, W, 1, "#8d93a1").rect(0, top + BAR - 1, W, 1, "#2c2f38")
    cells = [("COFFEE", 0, 42), ("HEALTH", 42, 56), ("ARMS", 98, 36), ("", 134, 30), ("STARS", 164, 44), ("OS", 208, 32)]
    for name, x, w in cells:
        g.rect(x, top + 1, 1, BAR - 2, "#8d93a1").rect(x + w - 1, top + 1, 1, BAR - 2, "#2c2f38")
        if name: g.text(x + (w - width(name, SMALL)) // 2, top + 25, name, WHITE, SMALL, "#23252d")
    digits(g, 38, top + 6, "99"); digits(g, 93, top + 6, "100%"); digits(g, 204, top + 6, str(stars))
    for i, name in enumerate(["RS", "PY", "TS", "C+", "JV", "C#"]):
        g.text(103 + i % 3 * 10, top + 7 + i // 3 * 8, name, YELLOW if i < 4 else SILVER, SMALL, "#23252d")
    g.rect(136, top + 3, 26, 28, "#2a2e3d").rect(136, top + 3, 26, 1, "#1a1c26").rect(136, top + 3, 1, 28, "#1a1c26")
    g.art(216, top + 5, TUX, TUX_C)
    return g


def hero(stars):
    T = 8
    show = lambda name, spans: (f".{name}{{opacity:0;animation:{name} {T}s step-end infinite}}@keyframes {name}{{0%{{opacity:0}}"
                                + "".join(f"{a/T*100:.2f}%{{opacity:1}}{b/T*100:.2f}%{{opacity:0}}" for a, b in spans) + "}")
    cx, style, body = W // 2, [], []
    steps = [(1.0, 1.5, .3, 56), (1.5, 2.0, .45, 58), (2.0, 2.5, .7, 62), (2.5, 3.0, 1.05, 68), (3.0, 3.6, 1.6, 77)]
    for i, (a, b, size, y) in enumerate(steps):
        x = cx + (-6, 5, -4, 3, 0)[i]
        style.append(show(f"b{i}", [(a, b)]))
        body.append(f'<g class="b{i}"><g class="f0">{Grid().sprite(x, y, BUG, BUG_C, size).svg()}</g><g class="f1">{Grid().sprite(x, y, BUG2, BUG_C, size).svg()}</g></g>')
    for i, (a, b, size, y) in enumerate([(3.6, 3.75, 4.5, 74), (3.75, 3.95, 4.5, 78), (3.95, 4.2, 6, 88)]):
        style.append(show(f"x{i}", [(a, b)])); body.append(f'<g class="x{i}">{Grid().sprite(cx, y, BOOM[i], BOOM_C, size).svg()}</g>')
    for i, (a, b, size, y) in enumerate([(5.2, 5.6, .4, 57), (5.6, 6.0, .65, 63), (6.0, 6.4, 1.1, 74), (6.4, 6.8, 1.9, 92)]):
        style.append(show(f"m{i}", [(a, b)])); body.append(f'<g class="m{i}">{Grid().sprite(cx - 8 - i * 9, y, MUG, MUG_C, size).svg()}</g>')
    flash = Grid().sprite(cx, VIEW - 40, BOOM[0], {"K": GREEN, "L": LIME, "Y": YELLOW, "W": WHITE}, 2.4).svg()
    style.append(show("flash", [(3.45, 3.7)])); style.append(show("lit", [(3.45, 3.55)]))
    say = lambda s, c: Grid().text(4, 4, s, c, SMALL, BLACK).svg()
    style += [show("t0", [(3.8, 5.6)]), show("t1", [(6.8, 8)]), show("grin", [(3.75, 5.2), (6.8, 7.6)]),
              show("left", [(.4, 1.0), (5.6, 6.8)]), show("right", [(5.2, 5.6), (7.6, 8)]), show("ahead", [(0, .4), (1.0, 3.75)])]
    style += [f".walk{{image-rendering:pixelated;animation:walk 2s steps({FRAMES}) infinite}}@keyframes walk{{to{{transform:translateX(-{W*FRAMES}px)}}}}",
              ".f0{animation:f .2s step-end infinite}.f1{animation:f .2s step-end -.1s infinite}@keyframes f{0%{opacity:1}50%{opacity:0}}",
              ".sway{animation:sway 1s step-end infinite}@keyframes sway{0%{transform:none}12%{transform:translate(2px,1px)}25%{transform:translate(4px,2px)}37%{transform:translate(2px,1px)}50%{transform:none}62%{transform:translate(-2px,1px)}75%{transform:translate(-4px,2px)}87%{transform:translate(-2px,1px)}}",
              f".kick{{animation:kick {T}s step-end infinite}}@keyframes kick{{0%{{transform:none}}{3.45/T*100:.2f}%{{transform:translate(-24px,-7px)}}{3.6/T*100:.2f}%{{transform:translate(-10px,-3px)}}{3.75/T*100:.2f}%{{transform:none}}}}"]
    hand = gauntlet(Grid(), cx + 34, VIEW + 8).svg()
    faces = "".join(f'<g class="{n}">{f.svg()}</g>' for n, f in (("ahead", face(1)), ("left", face(0)), ("right", face(2)), ("grin", face(1, True))))
    still = "@media (prefers-reduced-motion:reduce){.ahead{opacity:1}}"
    return page(W, VIEW + BAR, 5, "First person view through a corridor of brick walls and monitors. A bug comes closer and is fixed. Below it a status bar with my face.",
        "".join(style) + still,
        f'<clipPath id="v"><rect width="{W}" height="{VIEW}"/></clipPath><g clip-path="url(#v)"><image class="walk" href="{corridor()}" width="{W*FRAMES}" height="{VIEW}" preserveAspectRatio="none"/>'
        + "".join(body) + f'<rect class="lit" width="{W}" height="{VIEW}" fill="{LIME}" fill-opacity=".18"/><g class="kick"><g class="flash">{flash}</g><g class="sway">{hand}</g></g>'
        f'<g class="t0">{say("BUG FIXED.", LIME)}</g><g class="t1">{say("PICKED UP A FRESH COFFEE.", YELLOW)}</g></g>{bar(stars).svg()}<g transform="translate(139 {VIEW+6})">{faces}</g>')
