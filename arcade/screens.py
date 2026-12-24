"""The terminal, the languages as a party and the coin slot."""
from hero import TUX, TUX_C
from pixel import *  # noqa: F403

BLACK = "#0b0c14"
W = 240


def terminal():
    H, T = 118, 24
    g = Grid().rect(1, 0, W - 2, H, SLATE).rect(0, 1, W, H - 2, SLATE).rect(1, 11, W - 2, H - 12, BLACK).rect(1, 1, W - 2, 10, "#262b44")
    for i, c in enumerate((RED, YELLOW, GREEN)): g.rect(5 + i * 8, 4, 5, 4, c).rect(6 + i * 8, 3, 3, 6, c)
    title = "tty1"; g.text(W // 2 - width(title) // 2, 3, title, SILVER)
    def prompt(y, text):
        a = Grid().text(6, y, "jakob@github", LIME); x = 6 + width("jakob@github") + 1
        a.text(x, y, ":", WHITE).text(x + 6, y, "~", SKY).text(x + 12, y, "$", WHITE)
        return a, x + 24, Grid().text(x + 24, y, text, WHITE)
    a, x, first = prompt(16, "fetch")
    b, x2, second = prompt(104, "coffee")
    g.px.update(a.px)
    tux = Grid().sprite(33, 92, TUX, {**TUX_C, "K": "#2b3150"}, 3)
    info = Grid().text(72, 31, "jakob", LIME).text(72 + 30, 31, "@", WHITE).text(72 + 36, 31, "senseiissei", LIME).rect(72, 40, width("jakob@senseiissei"), 1, STEEL)
    rows = [("OS", "Linux"), ("Day", "C++, machine vision"), ("Night", "Rust, open source"), ("Uptime", "since I was 16"), ("Memory", "as little as I can")]
    for i, (k, v) in enumerate(rows): info.text(72, 45 + i * 9, k, YELLOW).text(114, 45 + i * 9, v, WHITE)
    for i, c in enumerate((RED, ORANGE, YELLOW, LIME, GREEN, SKY, BLUE, WINE)): info.rect(72 + i * 9, 92, 8, 5, c)
    def typed(name, x, y, text, t0, each=.12):
        n = len(text); stops = "".join(f"{(t0 + k*each)/T*100:.2f}%{{width:{k*6}px}}" for k in range(n + 1))
        return f".{name}{{animation:{name} {T}s step-end infinite}}@keyframes {name}{{0%{{width:0}}{stops}}}", f'<clipPath id="c{name}"><rect class="{name}" x="{x}" y="{y-1}" width="{n*6}" height="10"/></clipPath>'
    s1, c1 = typed("ta", x, 16, "fetch", 1); s2, c2 = typed("tb", x2, 104, "coffee", 5)
    end = 5 + 6 * .12
    style = (s1 + s2 + spans("on", T, [(2, T)]) + spans("pr", T, [(2.3, T)])
             + moves("cu", T, [(0, x, 16)] + [(1 + k * .12, x + k * 6, 16) for k in range(6)] + [(2, -20, 0), (2.3, x2, 104)] + [(5 + k * .12, x2 + k * 6, 104) for k in range(7)])
             + ".bl{animation:bl 1s step-end infinite}@keyframes bl{50%{opacity:0}}"
             + "@media (prefers-reduced-motion:reduce){.on,.pr{opacity:1}.cu{transform:translate(%dpx,104px)}}" % (x2 + 36))
    done = Grid().text(W - 6 - width("still brewing"), 104, "still brewing", ORANGE)
    style += spans("dn", T, [(end + .8, T)])
    return page(W, H, 5, "Terminal. OS: Linux. Day: C++, machine vision. Night: Rust, open source. Uptime: coding since I was 16. Memory: as little as I can.", style,
        g.svg() + c1 + c2 + f'<g clip-path="url(#cta)">{first.svg()}</g><g class="on">{tux.svg()}{info.svg()}</g><g class="pr">{b.svg()}</g><g clip-path="url(#ctb)">{second.svg()}</g>'
        f'<g class="cu"><g class="bl">{Grid().rect(0, 0, 5, 7, WHITE).svg()}</g></g><g class="dn">{done.svg()}</g>')


COLOURS = {"Rust": ORANGE, "TypeScript": SKY, "Python": YELLOW, "JavaScript": LIME, "C++": "#e07ab5", "C": SILVER, "Java": RED, "Swift": "#ff9b71", "C#": GREEN, "HTML": CYAN, "CSS": "#8a63d2"}

def languages(share, counted):
    """share: (name, 0..1), biggest first."""
    rows = (len(share) + 1) // 2; H = 29 + rows * 19
    g = Grid().rect(1, 0, W - 2, H, WHITE).rect(0, 1, W, H - 2, WHITE).rect(1, 1, W - 2, H - 2, SILVER)
    blue = ["#1f2f7a", "#1d2b70", "#1a2766", "#18235b", "#151f51", "#131b47"]
    for y in range(2, H - 2): g.rect(2, y, W - 4, 1, blue[min(5, (y - 2) * 6 // (H - 4))])
    g.text(9, 8, "PARTY", YELLOW, BIG, BLACK).text(47, 9, "LANGUAGES BY BYTES", SILVER, SMALL, BLACK)
    note = f"{counted} REPOSITORIES"; g.text(W - 9 - width(note, SMALL), 9, note, SILVER, SMALL, BLACK).rect(8, 19, W - 16, 1, SILVER)
    style, body = "", ""
    for i, (name, part) in enumerate(share):
        x, y = 9 + i // rows * 116, 25 + i % rows * 19; c = COLOURS.get(name, SILVER); v = f"{part*100:.1f}%"
        g.text(x, y, name.upper(), WHITE, BIG, BLACK).text(x + 106 - width(v), y, v, WHITE, BIG, BLACK).rect(x, y + 10, 106, 4, BLACK)
        n = max(2, round(104 * part / share[0][1]))
        style += f".l{i}{{animation:l{i} 1.6s steps({min(n, 26)}) {i*.12:.2f}s backwards}}@keyframes l{i}{{from{{width:0}}}}"
        body += f'<rect class="l{i}" x="{x+1}" y="{y+11}" width="{n}" height="1" fill="{WHITE}"/><rect class="l{i}" x="{x+1}" y="{y+12}" width="{n}" height="1" fill="{c}"/>'
    return page(W, H, 5, "Languages by bytes: " + ", ".join(f"{n} {p*100:.1f}%" for n, p in share), style, g.svg() + body)


def coin():
    H = 34
    g = Grid().rect(0, 0, W, H, BLACK).rect(0, 0, W, 1, STEEL).rect(0, H - 1, W, 1, STEEL)
    label = "INSERT COIN"; x = W // 2 - width(label) // 2
    faces = [["..YYYY..", ".YWWYYO.", "YWYOOYYO", "YWYOOYYO", "YWYOOYYO", "YYYOOYYO", ".YYYYYO.", "..OOOO.."],
             ["..YYY...", ".YWYYO..", ".YWOYO..", ".YWOYO..", ".YWOYO..", ".YYOYO..", ".YYYYO..", "..OOO..."],
             ["...YY...", "...WO...", "...WO...", "...WO...", "...WO...", "...YO...", "...YO...", "...OO..."]]
    order = [faces[0], faces[1], faces[2], [r[::-1] for r in faces[1]]]
    spin = flip("co", ["".join(Grid().art(a, 13, f, {"Y": YELLOW, "W": WHITE, "O": ORANGE}).svg() for a in (x - 20, x + width(label) + 12)) for f in order], .15)
    blink = Grid().text(x, 13, label, YELLOW).svg()
    g.text(8, 24, "CREDITS 00", SILVER, SMALL).text(W - 8 - width("THE GAMES STAY FREE", SMALL), 24, "THE GAMES STAY FREE", SILVER, SMALL)
    return page(W, H, 5, "Insert coin: my GitHub Sponsors page", spin[0] + ".in{animation:in 1.2s step-end infinite}@keyframes in{70%{opacity:0}}", g.svg() + spin[1] + f'<g class="in">{blink}</g>')


def select():
    H = 22
    g = Grid().rect(0, 0, W, H, BLACK).rect(0, 0, W, 1, STEEL).rect(0, H - 1, W, 1, STEEL)
    label = "SELECT A GAME"; x = W // 2 - width(label) // 2; g.text(x, 8, label, WHITE)
    g.text(8, 9, "1 PLAYER", SILVER, SMALL).text(W - 8 - width("6 GAMES", SMALL), 9, "6 GAMES", SILVER, SMALL)
    hand = "".join(Grid().text(a, 8, k, YELLOW).svg() for a, k in ((x - 12, ">"), (x + width(label) + 7, "<")))
    return page(W, H, 5, "Select a game", moves("ha", .8, [(0, 0, 0), (.4, 0, 1)]), g.svg() + f'<g class="ha">{hand}</g>')
