"""Draws the pixel art of my GitHub Sponsors page into assets/pixel.

    python arcade/sponsors.py [folder]
"""
import os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pixel import *  # noqa: E402,F403

CAR = ["...........KKKKKKKKKKKKK...............",
       ".........KKRRRRRRRRRRRRRKK.............",
       "........KRRwwwwwRwwwwwwwwRK............",
       ".......KRRwWWwwwRwWWwwwwwwRK...........",
       "......KRRwWWwwwwRwwwwwwwwwwRK..........",
       "..KKKKKRRRRRRRRRRRRRRRRRRRRRRKKKKKKK...",
       ".KRRRRRRRRRRRRRRdRRRRRRRRRRRRRRRRRRRKK.",
       "KOORRRRRRRRRRRRRdRKKRRRRRRRRRRRRRRRRYYK",
       "KOORRRRRRRRRRRRRdRRRRRRRRRRRRRRRRRRRYYK",
       "KRRRRRRRRRRRRRRRdRRRRRRRRRRRRRRRRRRRRRK",
       "KddddddddddddddddddddddddddddddddddddsK",
       ".KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK."]
CAR_C = {"K": INK, "R": RED, "d": WINE, "w": SKY, "W": WHITE, "O": ORANGE, "Y": YELLOW, "s": SILVER}
WHEEL = [["..KKKK..", ".KKKKKK.", "KKsSSsKK", "KKSKKSKK", "KKSKKSKK", "KKsSSsKK", ".KKKKKK.", "..KKKK.."],
         ["..KKKK..", ".KKKKKK.", "KKSssSKK", "KKsKKsKK", "KKsKKsKK", "KKSssSKK", ".KKKKKK.", "..KKKK.."]]
WHEEL_C = {"K": "#0b0c14", "s": STEEL, "S": SILVER}
BUG_TOP = [".L..L..........", "..L.L.KKKKK....", ".KKKKKGGGGGK...", "KWWGKGGgGGgGK..", "KWKGKGGGGGGGGK.", "KGGGKGgGGgGGGK.", ".KKKKGGGGGGGGK.", "....KKKKKKKKK.."]
BUG = [BUG_TOP + ["....L...L...L..", "...L...L...L..."], BUG_TOP + ["....L...L...L..", ".....L...L...L."]]
FLAT = ["..K...KKKKKKK..", ".KgKKKgGgGgGgK."]
BUG_C = {"G": LIME, "g": GREEN, "L": GREEN, "K": "#0b0c14", "W": WHITE}
COIN = [["..YYYY..", ".YWWYYO.", "YWYOOYYO", "YWYOOYYO", "YWYOOYYO", "YYYOOYYO", ".YYYYYO.", "..OOOO.."],
        ["...YY...", "..YWYO..", "..YWYO..", "..YWYO..", "..YWYO..", "..YYYO..", "..YYYO..", "...OO..."]]
COIN_C = {"Y": YELLOW, "W": WHITE, "O": ORANGE}


def banner():
    W, H, ROAD, P = 220, 84, 66, 220
    rnd = random.Random(7)
    sky = Grid().rect(0, 0, W, H, INK)
    for _ in range(46): sky.px[rnd.randrange(W), rnd.randrange(14, 46)] = rnd.choice([SLATE, SLATE, STEEL, NAVY])
    # Two rows of houses. The near ones are lit by lines of code.
    far, near = Grid(), Grid()
    x = 0
    while x < P:
        w = min(rnd.randrange(12, 24), P - x); top = rnd.randrange(26, 40)
        far.rect(x, top, w, ROAD - top, "#222845"); x += w
    x = 2
    while x < P - 8:
        w = min(rnd.randrange(24, 38), P - x - 2); top = rnd.randrange(32, 46)
        near.rect(x, top, w, ROAD - top, NAVY).rect(x, top, w, 1, SLATE)
        indent = 0
        for y in range(top + 4, ROAD - 3, 3):
            indent = max(0, min(3, indent + rnd.choice([-1, 0, 1, 1])))
            i, end = x + 3 + indent * 3, x + w - 3
            for c in rnd.sample([SKY, LIME, YELLOW, ORANGE, SILVER, CYAN], 3)[: rnd.randrange(1, 4)]:
                n = rnd.randrange(3, 9)
                if i + n > end: break
                near.rect(i, y, n, 1, c); i += n + 1
        x += w + rnd.randrange(3, 9)
    road = Grid()
    for x in range(0, W + 24, 24):
        road.rect(x, ROAD, 24, 1, SILVER).rect(x, ROAD + 1, 24, 6, SLATE).rect(x + 4, ROAD + 4, 10, 1, YELLOW)
        for r in range(2):
            y = ROAD + 7 + r * 6
            road.rect(x, y, 24, 6, "#3f1f45").rect(x, y, 24, 1, INK)
            for k in range(0, 24, 12): road.rect(x + (k + 6 * r) % 24, y, 1, 6, INK).rect(x + (k + 6 * r) % 24 + 1, y + 1, 11 if (k + 6 * r) % 24 < 13 else 5, 1, WINE)
    hud = Grid().text(8, 7, "SENSEI ISSEI", WHITE)
    hud.text(W - 8 - 5 * 7 - width("COFFEE") - 4, 7, "COFFEE", SILVER)
    for k in range(5): hud.rect(W - 8 - 35 + k * 7 + 1, 7, 6, 7, SLATE).rect(W - 8 - 35 + k * 7 + 2, 8, 4, 5, INK)
    bars = "".join(f'<g class="c c{k}">{Grid().rect(W - 8 - 35 + k * 7 + 2, 8, 4, 5, ORANGE).svg()}</g>' for k in range(5))
    cx, cy, T, V = 44, ROAD - 15, 6, 60
    car = Grid().art(cx, cy, CAR, CAR_C).svg()
    wheels = "".join(f'<g class="f{i}">' + Grid().art(cx + 5, cy + 8, WHEEL[i], WHEEL_C).art(cx + 26, cy + 8, WHEEL[i], WHEEL_C).svg() + "</g>" for i in (0, 1))
    puff = Grid().rect(cx - 5, cy + 9, 3, 2, STEEL).rect(cx - 9, cy + 7, 3, 3, SLATE).svg()
    bug = "".join(f'<g class="f{i}">{Grid().art(W, ROAD - 10, BUG[i], BUG_C).svg()}</g>' for i in (0, 1))
    flat = Grid().art(W, ROAD - 2, FLAT, BUG_C).svg()
    coin = "".join(f'<g class="s{i}">{Grid().art(W + 3, ROAD - 41, COIN[i], COIN_C).svg()}</g>' for i in (0, 1))
    pop = Grid().text(cx + 2, cy - 14, "BUG FIXED", LIME, SMALL, None).svg()
    plus = Grid().text(cx + 42, cy - 24, "+1", YELLOW).svg()
    # The jump, as whole pixels: takes the coin and lands on the bug.
    t0, dur, high, frames = 1.95, .95, 28, 20
    jump = "0%{transform:none}" + "".join(
        f"{(t0 + dur*k/frames)/T*100:.2f}%{{transform:translateY(-{round(high*4*(k/frames)*(1-k/frames))}px)}}" for k in range(frames + 1))
    far_s = f"{(W + 20)}"
    style = (scroll("far", P, 5) + scroll("near", P, 14) + scroll("road", 24, V) +
        f".jump{{animation:jump {T}s step-end infinite}}@keyframes jump{{{jump}}}"
        f".run{{animation:run {T}s linear infinite}}@keyframes run{{0%{{transform:none}}{(W+20)/V/T*100:.2f}%,100%{{transform:translateX(-{far_s}px)}}}}"
        f".live{{animation:live {T}s step-end infinite}}@keyframes live{{0%{{opacity:1}}{(t0+dur)/T*100:.2f}%{{opacity:0}}}}.flat{{opacity:0;animation:flat {T}s step-end infinite}}@keyframes flat{{{(t0+dur)/T*100:.2f}%{{opacity:1}}}}"
        f".take{{animation:take {T}s step-end infinite}}@keyframes take{{0%{{opacity:1}}{2.42/T*100:.2f}%{{opacity:0}}}}"
        f".plus{{opacity:0;animation:plus {T}s step-end infinite}}@keyframes plus{{{2.42/T*100:.2f}%{{opacity:1}}{2.6/T*100:.2f}%{{opacity:1;transform:translateY(-2px)}}{2.8/T*100:.2f}%{{opacity:1;transform:translateY(-4px)}}{3.1/T*100:.2f}%{{opacity:0}}}}"
        f".pop{{opacity:0;animation:pop {T}s step-end infinite}}@keyframes pop{{{2.95/T*100:.2f}%{{opacity:1}}{4.5/T*100:.2f}%{{opacity:0}}}}"
        ".f0{animation:f .25s step-end infinite}.f1{animation:f .25s step-end -.125s infinite}.s0{animation:f .5s step-end infinite}.s1{animation:f .5s step-end -.25s infinite}@keyframes f{0%{opacity:1}50%{opacity:0}}"
        ".puff{animation:puff .6s step-end infinite}@keyframes puff{0%{opacity:0}33%{opacity:1}66%{opacity:.6;transform:translate(-3px,-1px)}}"
        ".hum{animation:hum .5s step-end infinite}@keyframes hum{50%{transform:translateY(1px)}}"
        f".c{{animation-duration:{T*5}s;animation-timing-function:step-end;animation-iteration-count:infinite}}"
        + "".join(f".c{k}{{animation-name:c{k}}}@keyframes c{k}{{0%{{opacity:1}}{(5-k)*18}%{{opacity:0}}96%{{opacity:1}}}}" for k in range(1, 5)))
    pair = lambda name, g: f'<g class="{name}">{g}<g transform="translate({P})">{g}</g></g>'
    return page(W, H, 6, "A small red car drives through a city made of code and lands on a bug", style,
        f'<clipPath id="v"><rect width="{W}" height="{H}"/></clipPath><g clip-path="url(#v)">' + sky.svg() + pair("far", far.svg()) + pair("near", near.svg()) +
        f'<g class="road">{road.svg()}</g>{hud.svg()}{bars}<g class="run"><g class="live">{bug}</g><g class="flat">{flat}</g><g class="take">{coin}</g></g>'
        f'<g class="jump"><g class="puff">{puff}</g><g class="hum">{car}</g>{wheels}</g><g class="plus">{plus}</g><g class="pop">{pop}</g></g>')


def costs(rows):
    W, H = 220, 25 + 17 * len(rows) + 17
    g = window(Grid(), W, H).text(18, 8, "WHAT IT COSTS EACH MONTH", YELLOW).rect(10, 18, W - 20, 1, SLATE)
    body, y = "", 25
    for i, (name, value) in enumerate(rows):
        g.text(18, y, name, WHITE); v = f"{value} \u20ac"; g.text(W - 12 - width(v), y, v, WHITE)
        for k in range(48): g.rect(18 + k * 4, y + 9, 3, 2, SLATE)
        n = max(1, round(value / 5))
        bar = Grid()
        for k in range(n): bar.rect(18 + k * 4, y + 9, 3, 2, [LIME, SKY, ORANGE][i % 3])
        body += f'<clipPath id="b{i}"><rect class="b{i}" x="18" y="{y+9}" width="{n*4}" height="2"/></clipPath><g clip-path="url(#b{i})">{bar.svg()}</g>'
        rows[i] = (name, value, n); y += 17
    total = f"{sum(r[1] for r in rows)} \u20ac"
    g.rect(10, y - 2, W - 20, 1, SLATE).text(18, y + 3, "ROUGHLY IN TOTAL", SILVER).text(W - 12 - width(total), y + 3, total, YELLOW)
    cursor = Grid().text(10, 25, ">", YELLOW).svg()
    n = len(rows)
    style = (f".cur{{animation:cur {n*1.5}s step-end infinite}}@keyframes cur{{" + "".join(f"{100*k/n:.2f}%{{transform:translateY({17*k}px)}}" for k in range(n)) + "}"
        + "".join(f".b{i}{{animation:b{i} 9s steps({r[2]}) infinite}}@keyframes b{i}{{0%{{width:0}}{4 + 26*r[2]/48:.1f}%,100%{{width:{r[2]*4}px}}}}" for i, r in enumerate(rows)))
    alt = "What it costs each month: " + ", ".join(f"{r[0].lower()} {r[1]} euros" for r in rows)
    return page(W, H, 6, alt, style, g.svg() + body + f'<g class="cur">{cursor}</g>')


PARTS = [
("BLE ADAPTER", "FOR THE IPHONE APP", 37, ["...KKKKKKKKKK...", "..KssssssssssK..", "..KsBBBBBBBBsK..", "..KsBBWBBBBBsK..", "..KsBBWWBBBBsK..", "..KsBBWBBBBBsK..", "..KssssssssssK..", "..KKKKKKKKKKKK..", "...KYKYKYKYK....", "...KYKYKYKYK...."]),
("CANABLE", "RAW CAN OVER USB", 25, ["................", "...GGGGGGGGGG...", "SSSGKKGGGLGGGOO.", "SssGKKGGGGGGGOO.", "SssGKKGKKKGGGGG.", "SssGGGGKKKGGGOO.", "SSSGLGGKKKGGGOO.", "...GGGGGGGGGG...", "................"]),
("OBDLINK MX+", "THE ONE TESTERS ASK FOR", 165, ["...KKKKKKKKKK...", "..KRRRRRRRRRRK..", "..KRddddddddRK..", "..KRdWdWdWdWRK..", "..KRddddddddRK..", "..KRRRRRRRRRRK..", "..KLRRRRRRRRRK..", "..KKKKKKKKKKKK..", "...KYKYKYKYK....", "...KYKYKYKYK...."]),
("ANDROID PHONE", "USED. I ONLY OWN AN IPHONE", 130, ["....KKKKKKKK....", "....KssssssK....", "....KLLLLLLK....", "....KLKLLKLK....", "....KLLLLLLK....", "....KGGGGGGK....", "....KGGGGGGK....", "....KGGGGGGK....", "....KssKKssK....", "....KKKKKKKK...."]),
("J2534 INTERFACE", "WHAT WORKSHOPS USE", 200, ["................", ".KKKKKKKKKKKK...", ".KOOOOOOOOOOKKK.", ".KOWWWWWWOOOKsK.", ".KOWKKKKWOOOKsK.", ".KOWWWWWWOLOKsK.", ".KOOOOOOOOOOKKK.", ".KKKKKKKKKKKK...", "................"]),
("OLD CONTROL UNITS", "A TEST CAR ON THE DESK", 80, ["................", "KSSSSSSSSSSSSSSK", "KSsssssssssssssK", "KSsKKKKKKKKKKssK", "KSsKYYYYYYYYKssK", "KSsKKKKKKKKKKssK", "KSsssssssssssssK", "KKKKKKKKKKKKKKKK", "..Y.Y.Y.Y.Y.Y..."])]
PARTS_C = {"K": "#0b0c14", "s": STEEL, "S": SILVER, "B": BLUE, "W": WHITE, "Y": YELLOW, "G": GREEN, "L": LIME, "O": ORANGE, "R": RED, "d": WINE}


def parts(rows):
    """An old item shop. The cursor walks from part to part."""
    W, H, ROW, TOP = 220, 25 + 22 * len(rows) + 19, 22, 24
    g = window(Grid(), W, H).text(18, 8, "PARTS I STILL NEED TO TEST", YELLOW).rect(10, 18, W - 20, 1, SLATE)
    body = ""
    for i, (name, note, price, art) in enumerate(rows):
        y = TOP + i * ROW
        g.rect(18, y, 22, 18, SLATE).rect(19, y + 1, 20, 16, NAVY)
        body += f'<g class="i{i}">{Grid().art(21, y + 9 - len(art) // 2, art, PARTS_C).svg()}</g>'
        v = f"{price} \u20ac"
        g.text(46, y + 2, name, WHITE).text(46, y + 12, note, SILVER, SMALL).text(W - 12 - width(v), y + 2, v, WHITE)
    y = TOP + len(rows) * ROW
    total = f"{sum(r[2] for r in rows)} \u20ac"
    g.rect(10, y, W - 20, 1, SLATE).text(18, y + 5, "ROUGHLY IN TOTAL", SILVER).text(W - 12 - width(total), y + 5, total, YELLOW)
    n, step = len(rows), 1.5
    style = moves("cur", n * step, [(k * step, 0, k * ROW) for k in range(n)]) + "".join(
        f".i{k}{{animation:i{k} {n*step:g}s step-end infinite}}@keyframes i{k}{{0%{{transform:none}}"
        + "".join(f"{(k*step+a)/(n*step)*100:.2f}%{{transform:translateY({d}px)}}" for a, d in ((.05, -1), (.35, 0), (.65, -1), (.95, 0))) + "}" for k in range(n))
    alt = "Parts I still need to test: " + ", ".join(f"{r[0].lower()} about {r[2]} euros" for r in rows)
    return page(W, H, 6, alt, style, g.svg() + body + f'<g class="cur">{Grid().text(10, TOP + 5, ">", YELLOW).svg()}</g>')


ICONS = {
"caruspex": (["......RRRRRR......", ".....RwwRwwwR.....", "....RwwwRwwwwR....", ".RRRRRRRRRRRRRRRR.", "RRRRRRRRRRRRRRRRRY", "RRRRRRRRRRRRRRRRRY", "ddKKKKddddddKKKKdd", "..KssK......KssK..", "..KKKK......KKKK.."],
    {"R": RED, "w": SKY, "d": WINE, "K": "#0b0c14", "s": SILVER, "Y": YELLOW}),
"fude": ([".............OO...", "............OOOO..", "...........OOOO...", "..........OOOO....", ".........OOOO.....", "........ssOO......", ".......ssss.......", "......CCss........", ".....CCCC.........", "....CCCC..........", "...CCC............", "..CC......CC..CCC.", ".CCCCCCCCCCCCCC..."],
    {"O": ORANGE, "s": SILVER, "C": CYAN}),
"sensei": (["SSSSSSSSSSSSSSSSSS", "SKKKKKKKKKKKKKKKKS", "SKLKKKKKKKKKKKKKKS", "SKKLKKKKKKKKKKKKKS", "SKKKLKKKKKKKKKKKKS", "SKKLKKKKKKKKKKKKKS", "SKLKKKLLLLKKKKKKKS", "SKKKKKKKKKKKKKKKKS", "SSSSSSSSSSSSSSSSSS", "......ssssss......", "....ssssssssss...."],
    {"S": SILVER, "s": STEEL, "K": "#0b0c14", "L": LIME}),
"odysync": (["......BBBBBB......", "....BB......BB..B.", "...B..........BBB.", "..B...........BBB.", "..B..........BBBB.", "..................", ".GGGG..........G..", ".GGG...........G..", ".GGG..........G...", ".G..GG......GG....", "......GGGGGG......"],
    {"B": SKY, "G": LIME})}

def card(key, name, lines):
    W, H = 132, 40
    g = window(Grid(), W, H).text(36, 9, name, WHITE)
    for i, line in enumerate(lines): g.text(36, 20 + i * 7, line, SILVER, SMALL)
    rows, colours = ICONS[key]
    icon = Grid().art(10, 20 - len(rows) // 2, rows, colours).svg()
    style = ".i{animation:i 1.2s step-end infinite}@keyframes i{25%{transform:translateY(-1px)}50%{transform:translateY(-2px)}75%{transform:translateY(-1px)}}"
    return page(W, H, 6, f"{name.title()}: {' '.join(lines).lower()}", style, g.svg() + f'<g class="i">{icon}</g>')


out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "assets", "pixel")
files = {"drive": banner(),
    "costs": costs([("SERVER", 14), ("CLAUDE AND OTHER TOOLS", 210), ("APPLE DEVELOPER ACCOUNT", 8)]),
    "parts": parts(PARTS),
    "caruspex": card("caruspex", "CARUSPEX", ["CAR DIAGNOSIS", "FOR EVERY BRAND"]),
    "fude": card("fude", "FUDE", ["PAINTING APP", "FOR PEN TABLETS"]),
    "sensei": card("sensei", "SENSEI", ["SELF-HOSTED", "AI WORKSPACE"]),
    "odysync": card("odysync", "ODYSYNC", ["SOFTWARE AND", "DRIVER UPDATES"])}
for name, text in files.items():
    with open(os.path.join(out, name + ".svg"), "w", encoding="utf-8", newline="\n") as f: f.write(text)
    print(name, len(text))
