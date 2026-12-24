"""Draws the pixel art of my GitHub Sponsors page as animated SVG files.

    py -I draw.py [folder]

Every picture is a small grid of pixels, written as one path per colour, so the
files stay small and sharp at any size. Only the standard library, no fonts:
the letters are pixels too. Palette: Sweetie 16 by GrafxKid.
"""
import os, random, sys

INK, WINE, RED, ORANGE, YELLOW, LIME, GREEN, TEAL = "#1a1c2c", "#5d275d", "#b13e53", "#ef7d57", "#ffcd75", "#a7f070", "#38b764", "#257179"
NAVY, BLUE, SKY, CYAN, WHITE, SILVER, STEEL, SLATE = "#29366f", "#3b5dc9", "#41a6f6", "#73eff7", "#f4f4f4", "#94b0c2", "#566c86", "#333c57"

BIG = {
"A":"01110 10001 10001 11111 10001 10001 10001","B":"11110 10001 10001 11110 10001 10001 11110","C":"01110 10001 10000 10000 10000 10001 01110",
"D":"11110 10001 10001 10001 10001 10001 11110","E":"11111 10000 10000 11110 10000 10000 11111","F":"11111 10000 10000 11110 10000 10000 10000",
"G":"01110 10001 10000 10111 10001 10001 01110","H":"10001 10001 10001 11111 10001 10001 10001","I":"01110 00100 00100 00100 00100 00100 01110",
"J":"00111 00010 00010 00010 00010 10010 01100","K":"10001 10010 10100 11000 10100 10010 10001","L":"10000 10000 10000 10000 10000 10000 11111",
"M":"10001 11011 10101 10101 10001 10001 10001","N":"10001 11001 10101 10011 10001 10001 10001","O":"01110 10001 10001 10001 10001 10001 01110",
"P":"11110 10001 10001 11110 10000 10000 10000","Q":"01110 10001 10001 10001 10101 10010 01101","R":"11110 10001 10001 11110 10100 10010 10001",
"S":"01111 10000 10000 01110 00001 00001 11110","T":"11111 00100 00100 00100 00100 00100 00100","U":"10001 10001 10001 10001 10001 10001 01110",
"V":"10001 10001 10001 10001 10001 01010 00100","W":"10001 10001 10001 10101 10101 11011 10001","X":"10001 10001 01010 00100 01010 10001 10001",
"Y":"10001 10001 01010 00100 00100 00100 00100","Z":"11111 00001 00010 00100 01000 10000 11111",
"0":"01110 10001 10011 10101 11001 10001 01110","1":"00100 01100 00100 00100 00100 00100 01110","2":"01110 10001 00001 00110 01000 10000 11111",
"3":"11110 00001 00001 01110 00001 00001 11110","4":"00010 00110 01010 10010 11111 00010 00010","5":"11111 10000 11110 00001 00001 10001 01110",
"6":"01110 10000 10000 11110 10001 10001 01110","7":"11111 00001 00010 00100 01000 01000 01000","8":"01110 10001 10001 01110 10001 10001 01110",
"9":"01110 10001 10001 01111 00001 00001 01110"," ":"00000 00000 00000 00000 00000 00000 00000",".":"00000 00000 00000 00000 00000 01100 01100",
"\u20ac":"00110 01001 11100 01000 11100 01001 00110","/":"00001 00001 00010 00100 01000 10000 10000","+":"00000 00100 00100 11111 00100 00100 00000",
"-":"00000 00000 00000 11111 00000 00000 00000",">":"10000 01000 00100 00010 00100 01000 10000",":":"00000 01100 01100 00000 01100 01100 00000"}
SMALL = {
"A":"010 101 111 101 101","B":"110 101 110 101 110","C":"011 100 100 100 011","D":"110 101 101 101 110","E":"111 100 110 100 111","F":"111 100 110 100 100",
"G":"011 100 101 101 011","H":"101 101 111 101 101","I":"111 010 010 010 111","J":"001 001 001 101 010","K":"101 101 110 101 101","L":"100 100 100 100 111",
"M":"101 111 111 101 101","N":"110 101 101 101 101","O":"010 101 101 101 010","P":"110 101 110 100 100","Q":"010 101 101 111 011","R":"110 101 110 101 101",
"S":"011 100 010 001 110","T":"111 010 010 010 010","U":"101 101 101 101 011","V":"101 101 101 101 010","W":"101 101 111 111 101","X":"101 101 010 101 101",
"Y":"101 101 010 010 010","Z":"111 001 010 100 111","0":"111 101 101 101 111","1":"010 110 010 010 111","2":"110 001 010 100 111","3":"110 001 010 001 110",
"4":"101 101 111 001 001","5":"111 100 110 001 110","6":"011 100 110 101 010","7":"111 001 010 010 010","8":"111 101 111 101 111","9":"111 101 111 001 110",
" ":"000 000 000 000 000",".":"000 000 000 000 010","+":"000 010 111 010 000","-":"000 000 111 000 000","/":"001 001 010 100 100",",":"000 000 000 010 100"}


class Grid:
    def __init__(self): self.px = {}
    def rect(self, x, y, w, h, c):
        for j in range(y, y + h):
            for i in range(x, x + w): self.px[i, j] = c
        return self
    def art(self, x, y, rows, colours):
        for j, row in enumerate(rows):
            for i, k in enumerate(row):
                if k in colours: self.px[x + i, y + j] = colours[k]
        return self
    def text(self, x, y, s, c, font=BIG, shadow=None):
        for k in s:
            rows = font[k].split()
            for j, row in enumerate(rows):
                for i, on in enumerate(row):
                    if on == "1":
                        if shadow and (x + i + 1, y + j + 1) not in self.px: self.px[x + i + 1, y + j + 1] = shadow
                        self.px[x + i, y + j] = c
            x += len(rows[0]) + 1
        return self
    def svg(self):
        runs = {}
        for (x, y) in sorted(self.px, key=lambda p: (p[1], p[0])):
            c = self.px[x, y]; line = runs.setdefault(c, [])
            if line and line[-1][1] == y and line[-1][0] + line[-1][2] == x: line[-1][2] += 1
            else: line.append([x, y, 1])
        return "".join(f'<path fill="{c}" d="' + "".join(f"M{x} {y}h{w}v1h-{w}z" for x, y, w in r) + '"/>' for c, r in runs.items())


def width(s, font=BIG): return sum(len(font[k].split()[0]) + 1 for k in s) - 1

def page(w, h, scale, title, style, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*scale}" height="{h*scale}" viewBox="0 0 {w} {h}" shape-rendering="crispEdges" role="img">'
            f'<title>{title}</title><style>{style}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>\n')

def scroll(name, distance, speed):
    return f".{name}{{animation:{name} {distance/speed:g}s steps({distance}) infinite}}@keyframes {name}{{to{{transform:translateX(-{distance}px)}}}}"

def window(g, w, h):
    g.rect(1, 0, w - 2, h, SILVER).rect(0, 1, w, h - 2, SILVER).rect(1, 1, w - 2, h - 2, INK).rect(3, 2, w - 6, h - 4, STEEL).rect(2, 3, w - 4, h - 6, STEEL).rect(3, 3, w - 6, h - 6, INK)
    return g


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


out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
files = {"drive": banner(),
    "costs": costs([("SERVER", 14), ("CLAUDE AND OTHER TOOLS", 210), ("APPLE DEVELOPER ACCOUNT", 8)]),
    "caruspex": card("caruspex", "CARUSPEX", ["CAR DIAGNOSIS", "FOR EVERY BRAND"]),
    "fude": card("fude", "FUDE", ["PAINTING APP", "FOR PEN TABLETS"]),
    "sensei": card("sensei", "SENSEI", ["SELF-HOSTED", "AI WORKSPACE"]),
    "odysync": card("odysync", "ODYSYNC", ["SOFTWARE AND", "DRIVER UPDATES"])}
for name, text in files.items():
    with open(os.path.join(out, name + ".svg"), "w", encoding="utf-8", newline="\n") as f: f.write(text)
    print(name, len(text))
