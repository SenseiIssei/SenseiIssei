"""One title screen per project, each in the style of a different old game."""
import random

from pixel import *  # noqa: F403

W, VIEW, H = 160, 72, 112
BLACK = "#0b0c14"


def caruspex():
    """The racer."""
    HOR, s = 30, Grid()
    for y, c in ((0, "#29366f"), (8, "#5d275d"), (15, "#8f3b5e"), (21, RED), (26, ORANGE)): s.rect(0, y, W, HOR + 1 - y, c)
    for dy in range(-16, 1):
        r = int((256 - dy * dy) ** .5)
        if dy % 4 or dy < -9: s.rect(94 - r, HOR + dy, 2 * r, 1, YELLOW)
    rnd = random.Random(5); x = 0
    while x < W:
        w = rnd.randrange(6, 14); h = rnd.randrange(3, 11) if abs(x - 88) > 18 else rnd.randrange(2, 4); s.rect(x, HOR - h, w, h + 1, "#3a1f4d")
        for _ in range(3): s.px[x + rnd.randrange(1, w - 1), HOR - rnd.randrange(1, h + 1)] = YELLOW
        x += w
    roads = []
    for f in range(4):
        g = Grid()
        for y in range(HOR + 1, VIEW):
            d = y - HOR; far = 60 / d; band = int(far * 2.2 + f / 2) % 2; half = 3 + d * 1.75; mid = W // 2 + int(14 * (1 - d / 42) ** 2)
            g.rect(0, y, W, 1, GREEN if band else "#2f9e56")
            a, b, curb = int(mid - half), int(mid + half), max(1, d // 7)
            g.rect(a - curb, y, b - a + 2 * curb, 1, WHITE if band else RED).rect(a, y, b - a, 1, "#4b5268" if band else "#454c61")
            if band: g.rect(mid - d // 22, y, 1 + d // 11, 1, WHITE)
        roads.append(g.svg())
    road = flip("rd", roads, .07)
    car = (Grid().rect(5, 0, 18, 1, BLACK).rect(4, 1, 20, 6, BLACK).rect(5, 1, 18, 1, RED).rect(6, 2, 16, 4, SKY).rect(7, 2, 5, 2, CYAN)
           .rect(1, 6, 26, 8, BLACK).rect(2, 6, 24, 6, RED).rect(2, 6, 24, 1, ORANGE).rect(2, 10, 24, 2, WINE).rect(3, 8, 5, 2, ORANGE).rect(20, 8, 5, 2, ORANGE).rect(3, 8, 2, 1, YELLOW).rect(23, 8, 2, 1, YELLOW)
           .rect(11, 9, 6, 2, WHITE).rect(2, 13, 6, 4, BLACK).rect(20, 13, 6, 4, BLACK).rect(3, 14, 4, 1, SLATE).rect(21, 14, 4, 1, SLATE))
    t = lambda s_, c: Grid().text(5, 5, s_, c, SMALL, BLACK).svg()
    style = road[0] + moves("dr", 6, [(0, 66, 51), (1, 64, 51), (1.4, 60, 51), (1.8, 56, 51), (2.8, 60, 51), (3.2, 66, 51), (3.6, 72, 51), (4, 76, 51), (5, 72, 51), (5.5, 68, 51)]) + spans("q0", 6, [(0, 2)]) + spans("q1", 6, [(2, 4)]) + spans("q2", 6, [(4, 6)])
    return style, s.svg() + road[1] + f'<g class="dr">{car.svg()}</g><g class="q0">{t("READING FAULTS", WHITE)}</g><g class="q1">{t("P0301 FOUND", YELLOW)}</g><g class="q2">{t("ALL CLEAR", LIME)}</g>'


def fude():
    """The paint program."""
    s = Grid().rect(0, 0, W, VIEW, SLATE).rect(0, 0, 18, VIEW, SILVER).rect(17, 0, 1, VIEW, STEEL).rect(26, 5, 126, 62, BLACK).rect(25, 4, 126, 62, "#fff6e0")
    for i, c in enumerate([RED, ORANGE, YELLOW, LIME, GREEN, SKY, BLUE, NAVY, WINE, BLACK, WHITE, STEEL]):
        x, y = 2 + i % 2 * 7, 5 + i // 2 * 9
        s.rect(x, y, 6, 7, BLACK).rect(x + 1, y + 1, 4, 5, c)
    N, steps, at = 36, {}, {}
    def dab(k, x, y, c): steps.setdefault(min(N - 1, k), Grid()).px[x, y] = c
    for y in range(9, 26):
        for x in range(107, 124):
            if (x - 115) ** 2 + (y - 17) ** 2 <= 64: dab((x - 107) // 4, x, y, RED)
    ridge = lambda x: 14 + max(0, abs(x - 78) - 5) * 7 // 10
    for x in range(34, 124):
        for y in range(ridge(x), 48):
            dab(5 + (x - 34) // 5, x, y, BLUE if x < 80 + (y * 7 % 5) + (y - 14) // 3 else NAVY)
        for y in range(ridge(x), 25 + (x * 7 % 5) - (x % 3)):
            if y < 48: dab(24 + (x - 60) // 9, x, y, WHITE)
    for k in range(7):
        for x in range(30 + k * 5 % 9, 146 - k * 11 % 13):
            if (x + k * 13) % 37 > 5: dab(29 + k, x, 50 + k * 2, SKY if k % 2 else CYAN)
    for k in range(N):
        cells = steps.get(k, Grid()).px
        xs, ys = [p[0] for p in cells], [p[1] for p in cells]
        at[k] = (max(xs) - 2, (min(ys) + max(ys)) // 2 - 16) if cells else at.get(k - 1, (110, 0))
    T, dt = 8, .17
    style = "".join(f".p{k}{{animation:p{k} {T}s step-end infinite}}@keyframes p{k}{{0%{{opacity:0}}{(.3 + k*dt)/T*100:.2f}%{{opacity:1}}}}" for k in steps)
    style += moves("br", T, [(0, 128, 6)] + [(.3 + k * dt, *at[k]) for k in range(N)] + [(.3 + N * dt, 132, 44)])
    brush = Grid()
    for i in range(12): brush.rect(5 + i, 11 - i, 3, 2, ORANGE if i > 2 else SILVER)
    brush.rect(3, 13, 3, 2, BLACK).rect(2, 15, 2, 1, BLACK)
    return style, s.svg() + "".join(f'<g class="p{k}">{g.svg()}</g>' for k, g in steps.items()) + f'<g class="br">{brush.svg()}</g>'


def sensei():
    """The one with the falling blocks."""
    C, bx, by = 5, 55, 4
    def cell(g, i, j, c): return g.rect(bx + i * C, by + j * C, C, C, BLACK).rect(bx + i * C, by + j * C, C - 1, C - 1, c).rect(bx + i * C, by + j * C, C - 1, 1, WHITE)
    s = Grid().rect(0, 0, W, VIEW, "#20264a")
    for y in range(0, VIEW, 8):
        for x in range(y % 16 // 2, W, 8): s.rect(x, y, 4, 4, "#262d55")
    s.rect(bx - 3, by - 2, 10 * C + 5, 13 * C + 4, SILVER).rect(bx - 2, by - 1, 10 * C + 3, 13 * C + 2, BLACK)
    for x, name in ((6, "BEFORE"), (114, "AFTER")): s.rect(x, 8, 40, 55, SILVER).rect(x + 1, 9, 38, 53, BLACK).text(x + 20 - width(name, SMALL) // 2, 12, name, YELLOW, SMALL)
    rnd = random.Random(3)
    def lines(x, n):
        g = Grid()
        for k in range(n): g.rect(x + 4, 21 + k * 3, rnd.randrange(14, 32), 1, rnd.choice([SILVER, SKY, LIME, STEEL]))
        return g.svg()
    colours = [RED, ORANGE, YELLOW, GREEN, SKY, "#8a63d2"]
    rest, full = Grid(), Grid()
    heights = [3, 2, 2, 3, 1, 1, 0, 0, 2, 1]
    for i, h in enumerate(heights):
        for k in range(h): cell(rest, i, 8 - k, colours[(i // 2 + k * 2) % 6])
    for j in range(9, 13):
        for i in range(10):
            if i != 6: cell(full, i, j, colours[(i // 3 + j * 2 + i * j % 2) % 6])
    piece = Grid()
    for j in range(4): cell(piece, 6, j, CYAN)
    flash = Grid().rect(bx, by + 9 * C, 10 * C - 1, 4 * C, WHITE)
    T, dt = 5, .28
    style = (moves("pc", T, [(0, -10, 0), (dt, -10, C), (2 * dt, -5, 2 * C), (3 * dt, 0, 3 * C)] + [(k * dt, 0, k * C) for k in range(4, 10)])
             + spans("u0", T, [(0, 2.9), (3.05, 3.2)]) + spans("fl", T, [(2.75, 2.9), (3.05, 3.2)]) + moves("ds", T, [(0, 0, 0), (3.35, 0, 4 * C)])
             + spans("aft", T, [(3.35, 5)]))
    return style, (s.svg() + lines(6, 13) + f'<g class="aft">{lines(114, 4)}</g><g class="ds">{rest.svg()}</g><g class="u0">{full.svg()}<g class="pc">{piece.svg()}</g></g><g class="fl">{flash.svg()}</g>')


def odysync():
    """The voyage."""
    s = Grid()
    for y, c in ((0, BLUE), (14, SKY), (30, "#7fd0f5"), (40, CYAN)): s.rect(0, y, W, 56 - y, c)
    for y in (13, 29, 39):
        for x in range(0, W, 2): s.px[x, y] = {13: SKY, 29: "#7fd0f5", 39: CYAN}[y]
    cloud = Grid()
    for x, y, k in ((14, 10, 1), (70, 20, 0), (118, 7, 1), (150, 23, 0)):
        for dx, dy, w in ((0, 4, 22), (3, 2, 15), (7, 0, 7)): cloud.rect(x + dx, y + dy, w if k else w * 2 // 3, 2, WHITE)
    land = Grid()
    for x, w, top in ((26, 34, 44), (140, 46, 42)):
        for j in range(50 - top): land.rect(x + max(0, 5 - j * 2), top + j, w - 2 * max(0, 5 - j * 2), 1, LIME if j == 0 else GREEN if j < 3 else YELLOW)
        for k in range(3): land.rect(x + w // 2 + k // 2, top - 9 + k * 3, 2, 3, "#7a4a2b")
        for dx, dy in ((-5, -8), (-3, -10), (1, -10), (4, -8)): land.rect(x + w // 2 + dx, top + dy, 4, 2, GREEN)
        land.rect(x + 8, top - 8, 1, 8, WHITE).rect(x + 9, top - 8, 6, 4, RED)
    def wave(y, top, body, phase):
        g = Grid().rect(0, y + 2, W, VIEW - y - 2, body)
        for x in range(0, W, 16): g.rect(x + phase, y + 1, 9, 2, top).rect(x + phase + 2, y, 5, 1, WHITE)
        return g
    ship = Grid()
    ship.rect(23, 0, 2, 30, "#5a3620").rect(25, 0, 9, 4, LIME)
    for j in range(16):
        w = 9 + int(5 * (1 - ((j - 8) / 8) ** 2)); ship.rect(25, 6 + j, w, 1, WHITE if j % 6 < 4 else RED); ship.rect(23 - w + 2, 7 + j, w - 3, 1, SILVER if j % 6 < 4 else WINE)
    for j in range(9): ship.rect(4 + j, 27 + j, 40 - 2 * j, 1, YELLOW if j == 0 else "#a8623a" if j < 3 else "#7a4a2b" if j != 5 else "#5a3620")
    for k in range(4): ship.rect(14 + k * 6, 30, 2, 2, BLACK)
    style = scroll("cl", W, 4) + scroll("ld", 200, 10) + scroll("w1", W, 16) + scroll("w2", W, 28) + scroll("w3", W, 44) + moves("bb", 2, [(0, 0, 0), (.3, 0, -1), (.6, 0, -2), (1, 0, -2), (1.3, 0, -1), (1.6, 0, 0)])
    return style, (s.svg() + loop("cl", cloud.svg(), W) + loop("ld", land.svg(), 200) + loop("w1", wave(48, SKY, BLUE, 0).svg(), W)
                   + f'<g transform="translate(54 24)"><g class="bb">{ship.svg()}</g></g>' + loop("w2", wave(56, SKY, "#2f4db0", 7).svg(), W) + loop("w3", wave(64, BLUE, NAVY, 3).svg(), W))


ME = [["..KKKKK...", ".KSSSSSK..", ".KSSSSSKKK", "..FKKKKK..", "..FWKFWK..", "..FFFFFF..", ".KDDDDDK..", "KDDSSDDDK.", "KFDSSDDKF.", "..DDDDD...", "..KK.KK...", ".KKK..KKK."],
      ["..KKKKK...", ".KSSSSSK..", ".KSSSSSKKK", "..FKKKKK..", "..FWKFWK..", "..FFFFFF..", ".KDDDDDK..", "KDDSSDDDK.", "KFDSSDDKF.", "..DDDDD...", "...KKKK...", "...KKKK..."]]
ME_C = {"K": BLACK, "S": SLATE, "F": "#f0c6a0", "W": WHITE, "D": STEEL}


def pythia():
    """The platformer. The platforms are a chart."""
    s = Grid().rect(0, 0, W, VIEW, "#10231f")
    for y in range(0, VIEW, 9): s.rect(0, y, W, 1, "#1a3630")
    for x in range(0, W, 16): s.rect(x, 0, 1, VIEW, "#1a3630")
    tops = [52, 46, 49, 40, 34, 38, 43, 36, 30, 35, 44, 50]
    P, n = 20 * len(tops), len(tops)
    chart = Grid()
    for i, top in enumerate(tops):
        x, up = i * 20, top < tops[i - 1]; c, d = (LIME, GREEN) if up else (RED, WINE)
        chart.rect(x + 6, top + 13 + i % 3 * 3, 1, 9, c).rect(x, top, 14, 15 + i % 3 * 3, d).rect(x, top, 13, 14 + i % 3 * 3, c).rect(x + 1, top + 1, 11, 1, WHITE if up else ORANGE)
        chart.art(x + 3, top - 20, ["..YY..", ".YWYO.", ".YWYO.", ".YWYO.", ".YYYO.", "..OO.."], {"Y": YELLOW, "W": WHITE, "O": ORANGE}) if i % 3 == 1 else None
    V = 28; each = 20 / V; T = P / V; X = 42
    steps = []
    # Candle i is under the runner from (i*20 - X) / V on, for 14 pixels. He jumps the gap.
    for i in range(n):
        t = i * each; a, b = tops[i], tops[(i + 1) % n]
        steps.append((t, 0, a - 12))
        for k in range(1, 7): q = k / 7; steps.append((t + each * (.5 + q / 2), 0, round(a + (b - a) * q - 26 * q * (1 - q)) - 12))
    run = flip("rn", [Grid().art(0, 0, m, ME_C).svg() for m in ME], .12)
    style = scroll("ch", P, V) + moves("jp", T, steps) + run[0]
    hud = Grid().text(5, 5, "PAPER MONEY ONLY", YELLOW, SMALL, BLACK)
    return style, s.svg() + f'<g transform="translate({X})">' + '<g class="ch">' + "".join(f'<g transform="translate({k*P})">{chart.svg()}</g>' for k in (-1, 0, 1)) + "</g>" + f'<g class="jp">{run[1]}</g></g>' + hud.svg()


KNIGHT = [".....RR.......", "....RRKKK.....", "....KSSSSK....", "...KSSSSSSK...", "...KSKKKKKK...", "...KSKYKYKK...", "...KSSSSSSK...", "....KSSSSK...K", "..KKBBBBBKK.KW", ".KSSBBYBBSSKKW", ".KSKBYYYBKSSKW", ".KK.BBYBB.KKYW",
          "...KBBBBBK..Y.", "...KSSKSSK....", "...KSSKSSK....", "..KKKKKKKKK..."]
SLIME = ["......KKKKKK......", "....KKGGGGGGKK....", "...KGLLGGGGGGGK...", "..KGLLGGGGGGGGGK..", "..KGLGGGGGGGGGGK..", ".KGGKKGGGGKKGGGGK.", ".KGGWKGGGGWKGGGGK.", ".KGGGGGGGGGGGGGgK.", "KGGGGKKKKKKGGGGggK", "KGGGGKWWWWKGGGGggK", "KgGGGGKKKKGGGGgggK", "KggggggggggggggggK", ".KKKKKKKKKKKKKKKK."]


def mercysf():
    """The role play. It plays itself."""
    s = Grid().rect(0, 0, W, VIEW, "#241a33")
    for r, y in enumerate(range(0, 40, 6)):
        for x in range(-(r % 2) * 7, W, 14): s.rect(max(0, x), y, 13 if x >= 0 else 13 + x, 5, "#33264a" if (x * 3 + r) % 5 else "#3b2d55")
    s.rect(0, 40, W, 12, "#4a3a3a").rect(0, 40, W, 1, "#6b5450")
    for x in range(4, W, 23): s.rect(x, 45, 9, 1, "#3a2d2d")
    for x in (24, 78, 132): s.rect(x, 16, 3, 8, "#7a4a2b").rect(x - 1, 15, 5, 2, SILVER)
    fire = flip("fi", ["".join(Grid().rect(x + (k == 2), 8 + k, 2, 7 - k, ORANGE).rect(x, 11, 3, 4, ORANGE).rect(x + 1, 11 + k % 2, 1, 4 - k % 2, YELLOW).svg() for x in (24, 78, 132)) for k in range(3)], .16)
    box = Grid().rect(2, 51, W - 4, 20, WHITE).rect(3, 52, W - 6, 18, NAVY).rect(3, 52, W - 6, 5, BLUE)
    for i, (a, b) in enumerate((("QUEST", "ARENA"), ("DUNGEON", "FORTRESS"))): box.text(13 + i * 34, 54, a, WHITE, SMALL).text(13 + i * 34, 62, b, WHITE, SMALL)
    box.rect(96, 54, 1, 14, SILVER).text(101, 54, "HERO", WHITE, SMALL).text(101, 62, "AUTO", LIME, SMALL).rect(120, 54, 33, 5, BLACK).rect(121, 55, 29, 3, LIME).rect(120, 62, 33, 5, BLACK).rect(121, 63, 22, 3, YELLOW)
    cur = Grid().rect(0, 0, 1, 5, YELLOW).rect(1, 1, 1, 3, YELLOW).rect(2, 2, 1, 1, YELLOW)
    T = 6
    knight = Grid().art(0, 0, KNIGHT, {"K": BLACK, "S": SILVER, "R": RED, "B": BLUE, "Y": YELLOW, "W": WHITE})
    slime = Grid().art(0, 0, SLIME, {"K": BLACK, "G": GREEN, "L": LIME, "g": TEAL, "W": WHITE})
    white = Grid().art(0, 0, SLIME, {k: WHITE for k in "KGLgW"})
    num = lambda n, c: Grid().text(0, 0, n, c, BIG, BLACK).svg()
    style = (fire[0] + moves("cu", T, [(0, 8, 54), (1, 8, 62), (3, 42, 54), (4, 42, 62), (5.4, 8, 54)])
             + moves("kn", T, [(0, 34, 31), (1.3, 56, 31), (1.45, 78, 31), (1.6, 88, 31), (1.9, 60, 31), (2.05, 34, 31), (4.3, 56, 31), (4.45, 78, 31), (4.6, 88, 31), (4.9, 60, 31), (5.05, 34, 31)])
             + moves("sl", T, [(0, 106, 34), (.5, 106, 33), (1, 106, 34), (1.6, 112, 34), (1.9, 106, 34), (2.6, 96, 28), (2.8, 70, 26), (3, 54, 34), (3.2, 84, 30), (3.4, 106, 34), (4.6, 112, 34), (4.9, 106, 34), (5.4, 106, 33)])
             + spans("hw", T, [(1.6, 1.7), (1.8, 1.9), (4.6, 4.7), (4.8, 4.9)]) + spans("n1", T, [(1.6, 2.4)]) + spans("n2", T, [(4.6, 5.4)]) + spans("n0", T, [(3, 3.6)]))
    return style, (s.svg() + fire[1] + f'<g class="sl">{slime.svg()}<g class="hw">{white.svg()}</g></g><g class="kn">{knight.svg()}</g>' + box.svg() + f'<g class="cu">{cur.svg()}</g>'
        + "".join(f'<g class="{k}"><g transform="translate({x} {y})">{num(n, c)}</g></g>' for k, x, y, n, c in (("n1", 118, 20, "128", WHITE), ("n2", 114, 20, "256", YELLOW), ("n0", 32, 20, "1", RED))))


STAR = ["...Y...", "..YYY..", "YYYYYYY", ".YYYYY.", ".YYYYY.", ".YY.YY.", ".Y...Y."]
GAMES = [("caruspex", "CARUSPEX", caruspex, ["READS AND CLEARS CAR FAULT CODES,", "EVERY BRAND, 18 LANGUAGES"], "RUST, TAURI 2", "SenseiIssei/Caruspex"),
         ("fude", "FUDE", fude, ["PAINTING APP FOR PEN TABLETS.", "OPENS IN 25 MS, ONE 11 MB FILE"], "RUST, WGPU", "SenseiIssei/fude"),
         ("sensei", "SENSEI", sensei, ["SELF-HOSTED AI WORKSPACE THAT PACKS", "PROMPTS BEFORE THEY LEAVE THE PC"], "PYTHON, MCP", "SenseiIssei/Sensei"),
         ("odysync", "ODYSYNC", odysync, ["SAFE SOFTWARE AND DRIVER UPDATES", "FOR WINDOWS, MACOS AND LINUX"], "RUST, TAURI, REACT", "SenseiIssei/Odysync"),
         ("pythia", "PYTHIA", pythia, ["TRADING COCKPIT, PAPER MONEY FIRST,", "WITH A LAB THAT COUNTS EVERY TRY"], "RUST, PYTHON, TAURI", "SenseiIssei/Pythia"),
         ("mercysf", "MERCY SF", mercysf, ["PLAYS SHAKES & FIDGET FOR YOU:", "QUESTS, ARENA, DUNGEONS, FORTRESS"], "RUST, TAURI, REACT", "SenseiIssei/MercySF")]


def game(entry, stars):
    key, name, scene, lines, stack, _ = entry
    style, body = scene()
    g = Grid().rect(0, VIEW, W, H - VIEW, INK).rect(0, VIEW, W, 1, SILVER).rect(0, VIEW + 1, W, 1, STEEL).text(6, VIEW + 7, name, WHITE)
    if stars: n = str(stars); g.text(W - 6 - width(n), VIEW + 7, n, YELLOW).art(W - 6 - width(n) - 10, VIEW + 7, STAR, {"Y": YELLOW})
    for i, line in enumerate(lines): g.text(6, VIEW + 18 + i * 7, line, SILVER, SMALL)
    g.text(W - 6 - width(stack, SMALL), VIEW + 33, stack, LIME, SMALL)
    edge = Grid().rect(0, 0, W, 1, BLACK).rect(0, H - 1, W, 1, BLACK).rect(0, 0, 1, H, BLACK).rect(W - 1, 0, 1, H, BLACK)
    alt = f"{name.title()}: {' '.join(lines).lower()}" + (f". {stars} stars" if stars else "")
    return page(W, H, 5, alt.replace("&", "&amp;"), style, f'<clipPath id="v"><rect width="{W}" height="{VIEW}"/></clipPath><g clip-path="url(#v)">{body}</g>{g.svg()}{edge.svg()}')
