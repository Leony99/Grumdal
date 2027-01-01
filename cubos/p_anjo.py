from obra import *
import sys

iv = ped(("#b4becf", "#cdd4de", "#e4e6ea", "#faf7e9"), "#919eb4")
dk = ped(("#364269", "#465780", "#536a98", "#687ead"), "#293854")
au = "#efb43e"
cyan = "#58e9ff"
sky = ("#48b6ef", "#60daff", "#9defff")
EMB["anjo"] = ["...#...", "#..#..#", "##.#.##", ".#####.", "..###..", "...#...", "...#..."]


def gema(x, y, z, r):
    for d in [-1, 1]:
        s.c(x, z, 0.5 if d < 0 else r, y - (r * 1.65 if d < 0 else 0), r * 1.65, cyan, LUZ, r2=r if d < 0 else 0.5, p=1)


iv = ped(("#cccfdf", "#dddfec", "#f2f2ee", "#fff8e4"), "#b3b6c8")
stone = "#f9f2dd"
edge = "#a8b6ce"
au = "#e7a234"
cy = "#56cbf2"
ice = "#a1efff"
sun = "#ffd77b"
shade = "#223456"
blue = "#315dbc"


def disc(x, z, r, y, h, m, p=2):
    s.c(x, z, r, y, h, m, METAL if m == au else 0, p=p)


def line(a, b, w, m=au, t=METAL, end=None):
    s.g.cap(a, b, w, w if end == None else end, m, t)


def ring(x, y, z, r, angle=0, th=1.4, tilt=0):
    prev = None
    for a in np.linspace(0, 2 * np.pi, 49):
        X = r * np.cos(a)
        Y = r * np.sin(a) * np.sin(angle)
        Z = r * np.sin(a) * np.cos(angle)
        pt = (x + X * np.cos(tilt) - Y * np.sin(tilt), y + Y * np.cos(tilt) + X * np.sin(tilt), z + Z)
        if prev:
            line(prev, pt, th)
        prev = pt


def star(x, y, z, r, c=sun):
    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        line((x, y, z), (x + dx * r * 0.68, y + dy * r, z), r * 0.27, c, 6, 0.55)


def wing(x, y, z, L, H, feathers=6):
    for t in [-1, 1]:
        for j in range(feathers):
            u = (j + 1) / feathers
            a = (x + t * (L * 0.18 * u), y - (1 - u) * H * 0.22, z + j)
            b = (x + t * L * (0.48 + 0.52 * u), y + H * (u - 0.18), z + j - 6)
            v = (b[0] + t * 4, b[1] + H * 0.21, b[2] - 2)
            line(a, b, 4.3, edge, 0, 3.1)
            line(b, v, 3.2, edge, 0, 0.7)
            line((a[0], a[1] + 1, a[2] + 1), (b[0], b[1] + 1, b[2] + 1), 3.7, stone, 0, 2.6)
            line((b[0], b[1] + 1, b[2] + 1), v, 2.7, stone, 0, 0.7)
            if j == feathers - 1:
                line((a[0], a[1] + 3, a[2] + 1), (b[0], b[1] + 3, b[2] + 1), 1.7)
                line((b[0], b[1] + 3, b[2] + 1), v, 1.7, au, METAL, 0.8)


def arc(x, y, z, r, h, w=3, m=iv, window=None, side=0):
    for a in range(h):
        d = round(r * (1 - max(0, (a / h - 0.54) / 0.46) ** 1.7))
        if window:
            s.b(
                x,
                z,
                3 if side else 2 * d + 1,
                2 * d + 1 if side else 3,
                y + a,
                1,
                window,
                6 if window in [cy, sun, ice] else 0,
            )
        for t in [-1, 1]:
            X = x + t * d * (1 - side)
            Z = z + t * d * side
            s.b(X, Z, w + 2, w + 2, y + a, 1, m)
            s.b(X + side * (w * 0.5 + 1), Z + (1 - side) * (w * 0.5 + 1), 2, 2, y + a, 1, au, METAL)
    if window:
        s.b(x + side * 2, z + (1 - side) * 2, 1.6, 1.6, y, h * 0.72, au, METAL)
        star(x + side * 3, y + h * 0.65, z + (1 - side) * 3, min(5, r * 0.67))


def tip(x, z, y, r, h):
    s.c(x, z, r, y, h * 0.66, iv, r2=r * 0.36, p=1.45)
    s.c(x, z, r * 0.43, y + h * 0.65, h * 0.35, au, METAL, r2=0.45, p=1.45)
    for t in [-1, 1]:
        line((x + t * r * 0.76, y, z), (x, y + h * 0.95, z), 1.2)


def pier(x, z, y, h, r=6, cap=1):
    disc(x, z, r + 2, y, 5, iv, 4)
    disc(x, z, r + 2, y + 5, 2, au, 4)
    s.c(x, z, r, y + 7, h - 8, iv, r2=r * 0.75, p=4)
    for a in [0, np.pi / 2, np.pi, 1.5 * np.pi]:
        u, v = np.cos(a), np.sin(a)
        line((x + r * u, y + 8, z + r * v), (x + r * 0.75 * u, y + h, z + r * 0.75 * v), 1.25)
    disc(x, z, r + 1, y + h - 3, 3, au, 4)
    disc(x, z, r + 2, y + h, 3, iv, 4)
    if cap:
        tip(x, z, y + h + 3, r + 2, 3.9 * r)


def dome(x, z, y, r, h, m=iv):
    for j in range(h):
        k = r * np.sqrt(max(0, 1 - (j / h) ** 2))
        disc(x, z, k, y + j, 1, m)
    for a in np.arange(8) * np.pi / 4:
        pp = None
        for j in range(13):
            f = np.pi / 2 * j / 12
            k = (r + 1) * np.cos(f)
            p = (x + np.cos(a) * k, y + (h + 1) * np.sin(f), z + np.sin(a) * k)
            if pp:
                line(pp, p, 1.15)
            pp = p
    disc(x, z, r + 1, y, 3, au)
    disc(x, z, 4, y + h, 4, au)


def base(r, p=3):
    for y, h, t, m in [(0, 4, 0, dk), (4, 2, 0, au), (6, 4, 2, iv), (10, 1, 4, au), (11, 2, 5, iv)]:
        disc(0, 0, r - t, y, h, m, p)
    s.esc(0, r - 7, 30, 5, 2.6, 3.6, iv)


def nave(x, z, y, r, h, closed=True):
    if closed:
        disc(x, z, r - 2, y, h, iv, 3)
    for i in range(8):
        a = i * np.pi / 4
        pier(x + r * np.cos(a + np.pi / 8), z + r * np.sin(a + np.pi / 8), y, h, 3, 0)
    for i in [-1, 1]:
        arc(x + i * r * 0.87, y + 3, z, r * 0.26, h - 5, 2, iv, cy if closed else None, 1)
    arc(x, y, z + r * 0.96, r * 0.34, h - 2, 3, iv, shade if closed else None)
    disc(x, z, r + 3, y + h, 3, au)
    disc(x, z, r + 4, y + h + 3, 4, iv)


def tree(x, z):
    disc(x, z, 7, 13, 4, au)
    s.c(x, z, 6, 17, 28, "#287677", r2=0.5)
    s.c(x, z, 5, 22, 28, "#70ae99", r2=0.3)


def braz(x, z, y):
    disc(x, z, 6, y, 3, au)
    s.c(x, z, 3, y + 3, 9, iv, r2=5)
    disc(x, z, 7, y + 12, 2, au)
    s.c(x, z, 5, y + 14, 12, sun, 6, r2=0.4)


EDIFICIOS = dict(
    sede="sede",
    torre="torre",
    muralha="muro",
    lar="lar",
    garimpo="mina",
    loja="loja",
    quartel="quartel",
    arcano="arcano",
    arsenal="arsenal",
    altarh="altar",
    colosso="colosso",
    portalluz="portal",
    farol="farol",
)


def construir(chave):
    global s
    n = EDIFICIOS[chave]
    s = Obra(164, 180, 160, raca="anjo")
    if n == "muro":
        for y, w, h, m in [(0, 36, 5, dk), (5, 33, 3, au), (8, 28, 32, iv), (40, 31, 3, au), (43, 32, 4, iv)]:
            s.b(0, 0, 136, w, y, h, m)
        s.n(2)
        for x in [-48, -24, 0, 24, 48]:
            s.n(2)
            arc(x, 10, 14, 8, 27, 2, iv, edge)
            s.b(x, 16, 4, 2, 17, 13, shade)
            s.b(x, 18, 2, 2, 18, 10, cy, 6)
            s.n(3)
            s.b(x, 0, 11, 31, 47, 7, iv)
            s.b(x, 0, 12, 32, 54, 2, au, METAL)
        for x in [-60, -36, -12, 12, 36, 60]:
            s.n(3)
            pier(x, 13, 6, 43, 5, 0)
            s.b(x, 1, 11, 30, 47, 10, iv)
            s.b(x, 1, 12, 31, 57, 2, au, METAL)
            s.n(4)
            if abs(x) == 60:
                tip(x, 1, 59, 7, 17)
            else:
                s.b(x, 1, 9, 27, 59, 3, iv)
        s.n(5)
        s.ban("f", 0, 15, 20, 14, 26)
    else:
        base(35 if n == "torre" else 55)
    if n == "sede":
        nave(0, -10, 13, 33, 52)
        s.n(2)
        nave(0, -10, 72, 21, 29)
        s.n(3)
        dome(0, -10, 108, 24, 23)
        s.n(4)
        tip(0, -10, 132, 10, 36)
        s.n(5)
        ring(0, 153, -10, 23)
        ring(0, 157, -10, 18, 0, 1)
        for t in [-1, 1]:
            s.n(2)
            pier(t * 37, -20, 13, 74, 8)
            s.n(3)
            pier(t * 33, 18, 13, 53, 7)
            s.ban("f", t * 32, 28, 26, 10, 26)
            line((t * 43, 19, -17), (t * 22, 90, -10), 4, iv, 0)
        s.n(1)
        arc(0, 13, 33, 13, 50, 5, iv, shade)
        s.n(5)
        wing(0, 64, 34, 23, 26)
        star(0, 66, 42, 11)
    if n == "torre":
        s.c(0, 0, 21, 13, 59, iv, r2=10)
        disc(0, 0, 23, 14, 4, au)
        for i in range(4):
            a = i * np.pi / 2 + np.pi / 4
            u, v = np.cos(a), np.sin(a)
            s.n(2)
            line((u * 26, 13, v * 26), (u * 12, 69, v * 12), 4, iv, 0)
            s.n(3)
            line((u * 12, 69, v * 12), (u * 28, 119, v * 28), 4, au, METAL, 0.7)
        s.n(1)
        s.ban("f", 0, 23, 18, 13, 29)
        s.n(3)
        for y, r in [(67, 17), (73, 19), (110, 21)]:
            ring(0, y, 0, r, 0, 1.9)
        s.n(4)
        wing(0, 81, 1, 30, 39)
        s.n(5)
        gema(0, 104, 0, 12)
        star(0, 104, 12, 7)
    if n == "lar":
        nave(0, -9, 13, 24, 29)
        dome(0, -9, 49, 28, 19)
        s.n(5)
        ring(0, 76, -9, 11)
        star(0, 79, -9, 9)
        for t in [-1, 1]:
            s.n(2)
            tree(t * 36, -9)
            tree(t * 32, 9)
            s.n(3)
            braz(t * 19, 28, 13)
        s.n(4)
        wing(0, 38, 17, 17, 16, 4)
    if n == "mina":
        for i in range(3):
            disc(0, 0, 36 - i * 5, 13 + i * 4, 4, iv if i != 1 else au)
        for a in np.arange(7) * 2 * np.pi / 7:
            x, z = 33 * np.sin(a), -33 * np.cos(a)
            s.n(2)
            pier(x, z, 13, 24, 4, 0)
            s.n(3)
            line((x, 40, z), (x * 0.47, 70, z * 0.47), 2)
            s.ouro(x * 0.7, z * 0.7, 25, 9, 10)
        for t in [-1, 1]:
            for j in range(3):
                s.ouro(t * (18 + 7 * j), 33 - j * 6, 13, 8, 8)
            line((t * 7, 13, 22), (t * 7, 13, 49), 1.5)
        s.n(5)
        for y, r in [(65, 25), (76, 20)]:
            ring(0, y, 0, r)
        s.n(1)
        for t in [-1, 1]:
            s.c(0, 0, 14 if t > 0 else 0.5, 51 if t > 0 else 28, 23, au, METAL, r2=0.5 if t > 0 else 14, p=1)
        s.n(4)
        star(0, 52, 13, 8)
    if n == "loja":
        for x in [-32, 32]:
            for z in [-18, 16]:
                pier(x, z, 13, 31, 4)
        for x in [-16, 16]:
            arc(x, 13, 16, 15, 37, 2)
        s.b(0, 0, 69, 40, 47, 3, au, METAL)
        for x in [-18, 18]:
            s.n(2)
            dome(x, 0, 50, 17, 12)
        for i in range(-4, 5):
            for j in range(6):
                s.b(i * 7, 18 + j * 3, 7, 4, 46 - j * 2, 3, AZP if i % 2 else iv)
        s.n(3)
        s.b(0, 30, 58, 11, 13, 9, iv)
        s.b(0, 30, 59, 12, 22, 2, au, METAL)
        for j in range(-2, 3):
            s.ouro(j * 11, 30, 24, 5, 5)
        s.n(4)
        line((0, 49, 0), (0, 90, 0), 2)
        line((-22, 83, 0), (22, 83, 0), 1.6)
        for t in [-1, 1]:
            for a in [-1, 1]:
                line((t * 21, 83, 0), (t * 21 + a * 7, 68, 0), 0.8)
            disc(21 * t, 0, 8, 67, 2, au)
        s.n(5)
        star(0, 88, 0, 7)
    if n == "quartel":
        for i in [-1, 0, 1]:
            x = i * 25
            s.b(x, -5, 25, 45, 13, 39, iv)
            arc(x, 13, 18, 9, 36, 3, iv, shade)
            for j in range(21):
                s.b(x, -6, 28 - j, 49, 52 + j, 1, iv)
                for t in [-1, 1]:
                    s.b(x + t * (14 - j * 0.5), 19, 2, 3, 52 + j, 1, au, METAL)
            s.b(x, -6, 7, 49, 73, 3, au, METAL)
        for t in [-1, 1]:
            s.n(2)
            pier(t * 38, 17, 13, 51, 6)
            s.ban("f", t * 38, 29, 24, 11, 25)
            s.n(3)
            line((t * 21, 63, 24), (-t * 21, 106, 24), 2.8, edge, 0)
            s.n(3)
            line((t * 21, 63, 25), (-t * 21, 106, 25), 1.4, stone, 0)
            s.n(4)
            line((t * 22, 77, 26), (t * 8, 63, 26), 2)
            line((t * 26, 58, 24), (t * 15, 69, 24), 2)
        s.n(5)
        s.b(0, 30, 15, 4, 72, 17, blue)
        gema(0, 80, 34, 5)
    if n == "arcano":
        nave(0, 0, 13, 30, 32)
        s.n(2)
        disc(0, 0, 27, 52, 5, dk)
        disc(0, 0, 20, 57, 3, au)
        for a in range(8):
            q = a * np.pi / 4
            s.n(3)
            star(40 * np.sin(q), 34 + 12 * (a % 2), 40 * np.cos(q), 4, ice)
        s.n(4)
        for r, q, t in [(33, 1.57, 0), (37, 0.55, 0.6), (39, 0.41, -0.7)]:
            ring(0, 94, 0, r, q, 1.55, t)
        s.n(4)
        s.bola(0, 94, 0, 13, "#387bd1", 6)
        star(0, 94, 13, 11)
        s.n(5)
        ring(0, 94, 0, 15, 0, 1.1)
        for i in [-1, 1]:
            s.bola(i * 31, 94, 0, 4, ice, 6)
    if n == "arsenal":
        for i in range(4):
            disc(0, 0, 38 - i * 4, 13 + i * 4, 4, iv if i != 2 else au)
        for t in [-1, 1]:
            s.n(2)
            pier(t * 29, -20, 13, 52, 8, 0)
            braz(t * 29, -20, 68)
            s.n(3)
            arc(t * 29, 22, -12, 5, 32, 2, iv, sun)
            braz(t * 29, 19, 13)
        s.n(1)
        s.c(0, 0, 14, 29, 19, dk, r2=9)
        disc(0, 0, 18, 48, 4, au)
        s.n(4)
        wing(0, 50, 0, 27, 27, 5)
        line((-11, 51, 9), (13, 93, 9), 3)
        line((-12, 52, 12), (12, 94, 12), 1.3, shade, 0)
        for j in range(-17, 18):
            m = au if abs(j) > 12 or abs(j) < 4 else dk
            s.b(12 + j, 8, 2, 16, 86 - j * 0.46, 16, m, METAL)
        s.n(5)
        star(13, 94, 17, 7)
        for x in [-12, 12]:
            s.ban("f", x, 18, 28, 11, 17)
    if n == "altar":
        for i in range(4):
            disc(0, 0, 36 - i * 6, 13 + i * 4, 4, au if i == 2 else iv)
        for i, c in enumerate([sun, cy, "#55e7b7"]):
            x = (i - 1) * 32
            h = 64 if i == 1 else 42
            z = -21 if i == 1 else -4
            s.n(2)
            pier(x, z, 13, h, 7, 0)
            s.n(3)
            ring(x, 40 + h, z, 16, 1.57, 1.7)
            star(x, 40 + h, z, 12, c)
            s.ban("f", x, 29, z + 7, 11, h - 26)
            s.bola(x, 40 + h, z, 4, c, 6)
        s.n(1)
        disc(0, 12, 11, 29, 8, iv)
        disc(0, 12, 13, 37, 2, au)
        s.n(4)
        wing(0, 46, 13, 15, 16, 4)
        s.n(5)
        star(0, 50, 22, 9)
        for t in [-1, 1]:
            braz(27 * t, 26, 13)
    if n == "colosso":
        for i in range(3):
            disc(0, 0, 42 - i * 6, 13 + i * 6, 6, au if i == 1 else iv)
        for t in [-1, 1]:
            s.n(2)
            pier(t * 33, -11, 13, 55, 6)
        s.b(0, -9, 21, 13, 31, 66, dk)
        for i in range(3):
            s.n(3)
            wing(0, 50 + 19 * i, -8 + i * 3, 46 - i * 6, 24 + i * 10, 6)
        s.n(4)
        ring(0, 107, -16, 36, 1.57, 2)
        for t in [-1, 1]:
            line((t * 5, 42, 9), (t * 4, 106, 9), 2)
        s.n(1)
        s.b(0, 9, 7, 6, 43, 64, ice, 6)
        line((-22, 104, 9), (22, 104, 9), 3)
        line((0, 104, 9), (0, 130, 9), 3)
        star(0, 104, 15, 9)
        gema(0, 130, 9, 5)
        s.n(5)
        ring(0, 137, -1, 21)
        for t in [-1, 1]:
            braz(t * 23, 26, 13)
    if n == "portal":
        for i in range(3):
            disc(0, 0, 42 - i * 4, 13 + i * 4, 4, iv)
        for t in [-1, 1]:
            s.n(2)
            pier(36 * t, -6, 13, 61, 6)
            tree(t * 39, 12)
        s.n(1)
        arc(0, 25, 0, 26, 90, 10, iv)
        s.n(3)
        arc(0, 25, 3, 21, 80, 2, au)
        s.n(1)
        for j in range(78):
            w = 19 * (1 - max(0, (j / 78 - 0.54) / 0.46) ** 1.7)
            for i, c in enumerate(["#3255a4", "#3288dc", "#54b7ea", "#77def4", "#b1f4fc"]):
                if w - i * 4 > 0:
                    s.b(0, -4 + i, 2 * (w - i * 4), 1, 25 + j, 1, c, 6)
        s.n(4)
        wing(0, 92, 7, 29, 33)
        star(0, 98, 16, 12)
        s.n(5)
        ring(0, 126, 2, 17)
        for t in [-1, 1]:
            braz(t * 27, 25, 13)

    if n == "farol":
        nave(0, 0, 13, 20, 32)
        s.n(2)
        dome(0, 0, 52, 23, 19)
        s.n(3)
        star(0, 85, 0, 16)
        s.n(4)
        ring(0, 85, 0, 21, 1.57)
        s.n(5)
        for d in [-1, 1]:
            braz(30 * d, 14, 13)
    print(chave, s.salva("anjo_" + chave, 3 / 136 if n == "muro" else EB), flush=True)


if __name__ == "__main__":
    for chave in sys.argv[1:] or EDIFICIOS:
        construir(chave)
