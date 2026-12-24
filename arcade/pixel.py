"""What every picture of the arcade is made of: a palette, two pixel fonts and a
grid that becomes SVG, one path per colour. Only the standard library.
Palette: Sweetie 16 by GrafxKid.
"""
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
"M":"10001 11011 10101 10001 10001","N":"1001 1101 1011 1001 1001","O":"010 101 101 101 010","P":"110 101 110 100 100","Q":"010 101 101 111 011","R":"110 101 110 101 101",
"S":"011 100 010 001 110","T":"111 010 010 010 010","U":"101 101 101 101 011","V":"101 101 101 101 010","W":"10001 10001 10101 10101 01010","X":"101 101 010 101 101",
"Y":"101 101 010 010 010","Z":"111 001 010 100 111","0":"111 101 101 101 111","1":"010 110 010 010 111","2":"110 001 010 100 111","3":"110 001 010 001 110",
"4":"101 101 111 001 001","5":"111 100 110 001 110","6":"011 100 110 101 010","7":"111 001 010 010 010","8":"111 101 111 101 111","9":"111 101 111 001 110",
" ":"000 000 000 000 000",".":"000 000 000 000 010","+":"000 010 111 010 000","-":"000 000 111 000 000","/":"001 001 010 100 100",",":"000 000 000 010 100"}

# The same letters in lower case, for the terminal. Two rows more for g, j, p, q and y.
BIG.update({"<":"00010 00100 01000 10000 01000 00100 00010",
"a":"00000 00000 01110 00001 01111 10001 01111","b":"10000 10000 11110 10001 10001 10001 11110","c":"00000 00000 01111 10000 10000 10000 01111",
"d":"00001 00001 01111 10001 10001 10001 01111","e":"00000 00000 01110 10001 11111 10000 01110","f":"00110 01000 11100 01000 01000 01000 01000",
"g":"00000 00000 01111 10001 10001 01111 00001 01110","h":"10000 10000 11110 10001 10001 10001 10001","i":"00100 00000 01100 00100 00100 00100 01110",
"j":"00010 00000 00110 00010 00010 00010 10010 01100","k":"10000 10000 10010 10100 11000 10100 10010","l":"01100 00100 00100 00100 00100 00100 01110",
"m":"00000 00000 11010 10101 10101 10101 10101","n":"00000 00000 11110 10001 10001 10001 10001","o":"00000 00000 01110 10001 10001 10001 01110",
"p":"00000 00000 11110 10001 10001 11110 10000 10000","q":"00000 00000 01111 10001 10001 01111 00001 00001","r":"00000 00000 10110 11000 10000 10000 10000",
"s":"00000 00000 01111 10000 01110 00001 11110","t":"01000 01000 11100 01000 01000 01000 00110","u":"00000 00000 10001 10001 10001 10001 01111",
"v":"00000 00000 10001 10001 10001 01010 00100","w":"00000 00000 10001 10101 10101 10101 01010","x":"00000 00000 10001 01010 00100 01010 10001",
"y":"00000 00000 10001 10001 10001 01111 00001 01110","z":"00000 00000 11111 00010 00100 01000 11111",
"@":"01110 10001 10111 10101 10111 10000 01111","~":"00000 00000 01000 10101 00010 00000 00000","$":"00100 01111 10100 01110 00101 11110 00100",
",":"00000 00000 00000 00000 00000 00100 00100 01000","#":"01010 01010 11111 01010 11111 01010 01010","%":"11001 11010 00010 00100 01000 01011 10011",
"[":"01110 01000 01000 01000 01000 01000 01110","]":"01110 00010 00010 00010 00010 00010 01110","_":"00000 00000 00000 00000 00000 00000 11111"})
for k, rows in {"#": "01010 11111 01010 11111 01010", "%": "101 001 010 100 101", ",": "000 000 000 010 100", "/": "001 001 010 100 100", "&": "010 101 010 101 011", ":": "000 010 000 010 000"}.items(): SMALL.setdefault(k, rows)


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
    def sprite(self, x, y, rows, colours, scale=1.0):
        """Like art(), but any size. x is the middle, y the lower edge."""
        w, h = len(rows[0]), len(rows)
        W, H = max(1, round(w * scale)), max(1, round(h * scale))
        for j in range(H):
            for i in range(W):
                k = rows[int(j * h / H)][int(i * w / W)]
                if k in colours: self.px[x - W // 2 + i, y - H + j] = colours[k]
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

def flip(name, pictures, seconds):
    """Shows pictures one after the other. Returns the style and the body."""
    n, total = len(pictures), len(pictures) * seconds
    style = f".{name}{{opacity:0;animation:{name} {total:g}s step-end infinite}}@keyframes {name}{{0%{{opacity:1}}{100/n:.2f}%{{opacity:0}}}}"
    return style, "".join(f'<g class="{name}" style="animation-delay:{i*seconds-total:g}s">{p}</g>' for i, p in enumerate(pictures))

def spans(name, total, on):
    """Visible only in the given spans of seconds."""
    return (f".{name}{{opacity:0;animation:{name} {total:g}s step-end infinite}}@keyframes {name}{{0%{{opacity:0}}"
            + "".join(f"{a/total*100:.2f}%{{opacity:1}}{b/total*100:.2f}%{{opacity:0}}" for a, b in on) + "}")

def moves(name, total, steps):
    """Jumps from place to place: (second, x, y)."""
    return f".{name}{{animation:{name} {total:g}s step-end infinite}}@keyframes {name}{{" + "".join(f"{t/total*100:.2f}%{{transform:translate({x}px,{y}px)}}" for t, x, y in steps) + "}"

def loop(name, body, distance):
    """A picture and its copy right behind it, for scroll()."""
    return f'<g class="{name}">{body}<g transform="translate({distance})">{body}</g></g>'
