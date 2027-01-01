from gente2 import *
import leve, sys

PAL["aco"] = ("#8197b1", "#b4c6db", "#d4dfeb", "#f5f4e9")
PAL["acoesc"] = ("#273553", "#34476d", "#486188", "#6484ab")
PAL["ouro"] = ("#99521e", "#d98a27", "#efb745", "#ffe589")
PAL["creme"] = ("#acaac9", "#d5d6e7", "#f4efe0", "#fffdf5")


def asas(P, r=22, k=1, t=0, halo=1, pivo=(3, 23, -8)):
    # "asaD" e "asaE" são as juntas, sem desenho: é nelas que o jogo bate a asa. As penas ficam em "plumaD" e "plumaE", que deitam a asa.
    for s, l in [(-1, "D"), (1, "E")]:
        g = G(128, 112, 48, 48)
        for j in range(k):

            def b(x, y, w, h, z, d, c, m=0):
                a, u = sorted((s * x, s * (x + w)))
                g.caixa((a, y, z), (u, y + h, z + d), c, m, var=0.035)

            for i in range(0, r, 2):
                f = i / r
                x = i
                y = round((0.69 * i + 3 * np.sin(f * 4)) * (1 - j * 0.7) + 6 - j * 7 + f**3 * 9)
                z = -int(i * 0.22) + j * 3
                L = round((0.58 * r + 5) * (1 - f * 0.74))
                for a in range(L, 0, -1):
                    u = a / L
                    X = x + int(a * (0.24 + 0.64 * f))
                    c = (
                        ("#83b5e0", "#b7d6e6", "#f1f3ee", "#fffaf3")
                        if not t
                        else ("#364591", "#4175c1", "#80cbee", "#effcff")
                    )
                    b(X, y - a, 3, 2, z, 2, c[0 if i % 4 == 0 and u > 0.27 else 1 if u > 0.85 else 2 if u > 0.48 else 3])
                    if u < 0.55:
                        b(X, y - a, 3, 2, z + 2, 1, c[1 if i % 4 else 2])
                b(x, y, 3, 2, z - 1, 5, OURO)  # fosco: em metal, a asa batendo piscava no sol
                if i < r * 0.77:
                    b(x, y - 3, 3, 3, z + 2, 2, "#f7faf6")
            if k > 1:
                b(3, 2 - j * 7, 4, 5, j * 3 + 3, 2, "#75f3ff", LUZ)
        P["asa" + l] = (G(4, 4, 4, 2), (s * pivo[0], pivo[1], pivo[2]), "tronco")
        P["pluma" + l] = (g, (0, 0, 0), "asa" + l)
    if halo:
        h = G(60, 60, 60, 28)
        for a in np.arange(0, 6.29, 0.07):
            x, z = np.rint(np.array([np.cos(a), np.sin(a)]) * (9 + halo))
            y = round(-z * 0.25)
            h.caixa((x - 1, y, z - 1), (x + 1, y + 2, z + 1), "#ffcf48", LUZ)
        if halo >= 2:
            for i in range(-2, 3):
                x = i * 4
                h.caixa((x - 1, 2, -8), (x + 1, 10 - abs(i) * 2, -6), OURO, METAL)
        P["nimbo"] = (h, (0, 21 + (halo > 1) * 3, 0), "cabeca")


def voo(deita, abre, recua=26):
    """Giros das asas: deita = penas para trás (90 é a asa na horizontal), abre = asa acima do ombro, recua = desfaz a subida da asa para a ponta"""
    q = {}
    for s, l in [(-1, "D"), (1, "E")]:
        q["asa" + l] = (0, 0, s * abre)
        q["pluma" + l] = dict(R=golpes.giro(deita, 0, 0) @ golpes.giro(0, 0, -s * recua))
    return q


BATE = 0.55  # quanto a asa sobe e desce, em radianos (o comum do jogo é 0.22)


PAL["azul"] = ("#162c62", "#254693", "#345dba", "#4d81d2")
PAL["sombra"] = ("#111222", "#1a1b30", "#212539", "#313654")
PAL["jade"] = ("#124957", "#136978", "#248591", "#39a6a8")
PAL["vinho"] = ("#502133", "#7c2633", "#9f3d3b", "#c35644")
PAL["lilas"] = ("#282348", "#3f3774", "#57459a", "#7567bb")
au = "#e8ab46"
iv = "#f8ebbe"
no = "#080817"
cel = "#58ddff"
sol = "#ffb540"
lua = "#bf95ff"
es = "#4dfacb"


def joia(g, x, y, z, r, c):
    for i in range(-r, r + 1):
        w = max(1, round((r + 1 - abs(i)) * 0.5))
        g.caixa((x - w, y + i, z), (x + w, y + i + 1, z + 1), c, LUZ, var=0)


def rosto(m, c, kind):
    g = G(52, 58, 50, 12)
    for y in range(-2, 19):
        w = round(8.5 - max(0, y - 9) * 0.78 - max(0, 2 - y) * 0.3)
        z = round(7 + min(3, y * 0.33) - max(0, y - 15) * 0.8)
        mat(g, (-w, y, -9 + max(0, y - 10) // 2), (w, y + 1, z), m, y // 4, 0)
        a = round(min(6, 1.5 + (y + 2) * 1.15, 1 + (14 - y) * 0.68))
        if a >= 1:
            g.caixa((-a, y, z - 4), (a, y + 1, z + 1), no, 0, var=0)
            g.caixa((-a, y, z), (a, y + 1, z + 2), 0, 0, "-")
            for s in [-1, 1]:
                x = s * a
                g.caixa((x - (s < 0), y, z), (x + (s > 0), y + 1, z + 1), au, METAL)
    if kind in ("garde", "soleil", "trone"):
        for y in range(1, 14):
            w = min(5, 1 + y // 2)
            for s in (-1, 1):
                x1, x2 = sorted([s * 1, s * (w + 1)])
                mat(g, (x1, y, 8), (x2, y + 1, 10), "ouro" if kind != "garde" else "acoesc", 0, 0)
            g.caixa((-1, y, 8), (1, y + 1, 9), c, LUZ)
        for s in (-1, 1):
            for j in range(3):
                x = s * (7 + j)
                g.cap((x, 6 + j, 0), (x + s * (3 + j), 16 + j * 3, -4), 2, 0.7, iv if j == 1 else au, METAL)
    elif kind != "vide":
        joia(g, 0, 7, 10, 3 if kind != "myst" else 4, c)
        if kind == "myst":
            g.caixa((-4, 7, 10), (4, 8, 11), c, LUZ)
    if kind in ["myst", "trone", "roi", "soleil"]:
        for s in [-1, 1]:
            for i in range(7):
                x = s * (7 - i)
                g.caixa((x - 1, 11 + i, 9 - i // 3), (x + 1, 13 + i, 10 - i // 3), au, METAL)
        joia(g, 0, 16, 10, 2, c)
    return g


def nimbe(P, c, r, N):
    g = G(90, 90, 36, 40)
    for a in np.arange(0, 2 * np.pi, 0.03):
        if np.cos(a * N) > 0.88:
            continue
        x, y = round(np.sin(a) * r), round(np.cos(a) * r)
        g.caixa((x - 1, y - 1, 0), (x + 1, y + 1, 2), au, METAL)
        g.caixa((x, y, 2), (x + 1, y + 1, 3), c, LUZ)
    for a in np.arange(N) * 2 * np.pi / N:
        x, y = np.sin(a), np.cos(a)
        if y < -0.4:
            continue
        g.cap((x * (r + 2), y * (r + 2), 1), (x * (r + 7), y * (r + 7), 1), 1.5, 0.3, au, METAL)
        joia(g, round(x * r), round(y * r), 3, 1, c)
    P["nimbo"] = (g, (0, 35, -11), "tronco")


def rubans(P, c, mode):
    g = G(132, 116, 62, 50)
    for s in [-1, 1]:
        for j in range(3 if mode == "trone" else 1):
            for k in range(4):
                prev = None
                for t in np.linspace(0, 1, 36):
                    if mode == "trone":
                        x = 5 + (34 - k * 3) * np.sin(t * 1.72) + t * 7
                        y = 5 - j * 6 + (25 - j * 18 - k * 2) * t + 8 * np.sin(t * np.pi * 1.23)
                    else:
                        x = 6 + (18 - k * 2) * np.sin(t * 2.25) + t * (3 - k) + 2 * np.sin(t * 7)
                        y = 4 + 15 * np.sin(t * 4.25) - t * (12 + k * 2)
                    p = (s * x, y, -5 * np.sin(t * 3.14) - k)
                    if prev is not None:
                        w = (1.9 - 1.42 * t) if k != 0 else (2.2 - 1.6 * t)
                        g.cap(prev, p, w, w, au if k == 0 else c if k % 2 else "#eff9ff", METAL if k == 0 else LUZ, var=0.02)
                    prev = p
    P["filamentos"] = (g, (0, 24, -10), "tronco")


VIGIA = dict(
    HUM["recruta"],
    mo="acoesc",
    an="ouro",
    cinto=("acoesc", None),
    bo="acoesc",
    mg="sombra",
    pe="aco",
    om="aco",
    ta=None,
    sa=("azul", 6),
)
PALETA = PAL.copy()


def nova(n, m, tecido, c, kind, N=0, **kw):
    o = dict(VIGIA if n == "vigia" else HUM[m])
    o.update(dict(mo="acoesc", an="ouro", cinto=("acoesc", None), bo="acoesc", mg="sombra"))
    o.update(kw)
    P = pessoa2(o)
    P["cabeca"] = (rosto(tecido, c, kind), (0, 0, 0), "pescoco")
    if N:
        nimbe(P, c, 17 if N > 6 else 14, N)
    if n in ["miguel", "gabriel", "rafael", "serafim"]:
        rubans(P, c, kind)
    g = P["tronco"][0]
    for i in range(3):
        l = 6 - i
        mat(g, (-l, 24 - 2 * i, 5), (l, 26 - 2 * i, 7), "ouro" if i % 2 else tecido, 1, 0)
    joia(g, 0, 24, 7, 3, c)
    for s, l in [(-1, "D"), (1, "E")]:
        a = P["braco" + l][0]
        if n in ["miguel", "serafim", "vigia", "guardadivino", "pegaso"]:
            for j in range(3):
                x = s * (2 + j)
                mat(a, (x - 4, 1 - j * 2, -5), (x + 4, 4 - j * 2, 5), o.get("om", "ouro"), j, 0)
                ouro(a, (x - 4, 1 - j * 2, 4), (x + 4, 2 - j * 2, 6))
            joia(a, s * 3, 2, 6, 2, c)
        else:
            a.caixa((-1, 4, -1), (1, 5, 1), c, LUZ)

    finalizar(P, n, c)
    return P, o


F = 4


def estrela(g, x, y, z, r, c):
    for i in range(-r, r + 1):
        w = max(1, round(r * 0.52 * (1 - abs(i) / r) ** 2))
        if i == 0:
            w = r
        g.caixa((x - w, y + i, z), (x + w, y + i + 1, z + 1), c, F, var=0)


def rostoL(g, ar):
    for y in range(0, 15):
        a = round(min(6, 3 + y, 1 + (14 - y) * 0.68))
        z = round(7 + min(3, y * 0.33))
        cor = "#f78a21" if ar else "#227bbb"
        g.caixa((-a, y, z - 2), (a, y + 1, z), cor, LUZ)
        if 1 <= y <= 13:
            a = max(1, a - 1)
            g.caixa((-a, y, z), (a, y + 1, z + 1), "#ffcf72" if ar else "#40cbff", F)
        if 3 <= y <= 11:
            a = max(1, a - 2)
            g.caixa((-a, y, z + 1), (a, y + 1, z + 2), "#fff6d0" if ar else "#e0ffff", F)


def suave(g, ar):
    rostoL(g, ar)
    mask = g.t == 4
    g.c[mask] *= np.array([0.80, 0.75, 0.69] if ar else [0.63, 0.76, 0.81])
    g.t[mask] = 5


def selo(g, n):
    tinta = {"miguel": "#9b4c14", "gabriel": "#204d93", "rafael": "#12664d"}[n]

    def barra(x, y, w, h):
        g.caixa((x, y, 9), (x + w, y + h, 13), tinta, 0, var=0)

    if n == "miguel":
        barra(-1, 2, 2, 10)
        barra(-4, 5, 8, 1)
        for x in [-4, 3]:
            barra(x, 6, 1, 1)
        barra(-2, 2, 4, 1)
        g.caixa((-1, 6, 13), (1, 11, 14), "#ed952d", METAL)
    if n == "gabriel":
        asa = [".....#.", "...###.", "..##.#.", ".##.##.", ".####..", ".##....", ".#....."]
        for i, row in enumerate(asa):
            for j, v in enumerate(row):
                if v == "#":
                    g.caixa((j - 4, 9 - i, 11), (j - 3, 10 - i, 12), "#204d93", 0, var=0)
    if n == "rafael":
        for j in range(7):
            a = 3 - abs(3 - j)
            for x in [-a - 1, a]:
                barra(x, 4 + j, 1, 1)
        barra(-1, 2, 2, 2)
        barra(-1, 6, 2, 3)


def finalizar(P, n, c):
    for parte in ["filamentos", "nimbo", "armaD"]:
        if parte in P and n in ("miguel", "gabriel", "rafael", "serafim"):
            item = P[parte][0]
            item.t[item.t == LUZ] = 6
    g = P["cabeca"][0]
    suave(g, c == sol)
    if n == "rafael":
        mask = g.t == 5
        g.c[mask] = g.c[mask][:, [0, 2, 1]] * [0.85, 1, 0.88]

    if n in ("miguel", "gabriel", "rafael"):
        selo(g, n)


def espadão():
    def block(x, y, z, w, h, d, c, t=0):
        if c in PAL:
            mat(g, (x - w / 2, y, z - d / 2), (x + w / 2, y + h, z + d / 2), c, 0, 0)
        else:
            g.caixa((x - w / 2, y, z - d / 2), (x + w / 2, y + h, z + d / 2), c, t)

    def beam(a, b, r, c, t=0, r2=None):
        g.cap(a, b, r, r if r2 == None else r2, c, t)

    gold = "#efac36"
    wd = "#fff0ce"
    silver = "#d0e2f6"
    ink = "#17223b"
    steel = "#465d80"
    copper = "#a95f20"
    g = G(52, 98, 42, 16)

    def pos(u, v=0, z=14):
        return (v, u + 6, z - 14)

    beam(pos(-13), pos(10), 1.45, "#542c20")
    g.elip(pos(-13), (3, 3, 3), gold, METAL)
    g.elip(pos(-13, 0, 17), (1.6, 1.6, 1), cel, 6)
    for i in range(54):
        w = min(5.9, (54 - i) * 0.39, 4.5 + i * 0.22)
        for j in np.arange(-w, w + 0.2, 0.45):
            x, y, z = pos(i + 9, j)
            r = abs(j)
            c, t = (
                (gold, METAL) if r > w - 1 else (cel, 6) if r < 1.25 else ("#f2fbff", METAL) if j < 0 else ("#9bc6e3", METAL)
            )
            block(x, y - 0.7, z, 1.3, 1.4, 3, c, t)
    for s in [-1, 1]:
        beam(pos(9), pos(9, s * 8), 2, gold, METAL)
        beam(pos(9, s * 8), pos(11, s * 9), 2, gold, METAL, 0.45)
        beam(pos(10, s * 4, 16), pos(16, s * 5, 16), 1.6, gold, METAL, 0.4)
        beam(pos(9, s * 6, 16), pos(12, s * 7, 16), 1.5, wd, 0, 0.6)
    g.elip(pos(9, 0, 16), (3.6, 3.6, 2), gold, METAL)
    g.elip(pos(9, 0, 18), (2, 2, 1), cel, 6)
    return g


def centelha():
    A = "#eda632"
    C = "#ffd365"
    B = "#2f6ad9"
    L = "#60dbff"
    W = "#fff4d8"
    D = "#14142c"

    def ring(r, y, tilt=0):
        for a in np.arange(0, 6.29, 0.04):
            x, z = np.rint(np.array([np.cos(a), np.sin(a)]) * r)
            h = y - round(z * tilt)
            g.caixa((x - 1, h, z - 1), (x + 1, h + 2, z + 1), C, METAL)

    def wing(x, y, l):
        for s in [-1, 1]:
            for j in range(3):
                for i in range(l - j * 3):
                    X = s * (x + i)
                    h = y + round(i * 0.38 + i * i * 0.025) - j * 4
                    z = -round(i * 0.26)
                    g.caixa((X - 1, h - 3, z - 1), (X + 1, h + 2, z + 2), ["#9bc1e8", "#b0dcff", "#649dd3"][j])
                    g.caixa((X - 1, h - 1, z), (X + 1, h + 2, z + 3), W if j != 2 else "#c3ecff")
                    if j == 0:
                        g.caixa((X - 1, h + 2, z), (X + 1, h + 4, z + 3), A, METAL)

    def trail(c):
        for i in [-1, 0, 1]:
            for j in range(13 - 4 * abs(i)):
                x = round(i * (4 - j * 0.24) + 1.6 * np.sin(j * 0.45))
                y = -8 - j
                g.caixa((x - 1, y, -1), (x + 1, y + 1, 1), c, LUZ)
        for x, y, z in [(-13, -10, 2), (12, -14, -1), (17, 14, 3), (-16, 12, 0), (5, -22, 2)]:
            g.caixa((x, y, z), (x + 1.6, y + 1.6, z + 1.6), C if x > 0 else c, LUZ)

    g = G(72, 74, 64, 36)
    wing(6, 0, 14)
    g.elip(
        (0, 0, 0),
        (8, 8, 8),
        lambda X, Y, Z: mist("#e47313", "#ffec85", np.clip(0.4 + Y / 20 + acaso(X, Y, Z) * 0.25, 0, 1)),
        var=0,
    )
    g.elip((0, 1, 0), (6, 6, 8.3), "#ffcb65", LUZ)
    ring(8, 13, 0.28)
    ring(6, -6)
    g.caixa((-3, -9, -3), (3, -6, 3), B)
    trail("#ffc552")
    g.elip((0, 1, 1), (5, 5, 8), "#ccaa57", 5)
    estrela(g, 0, 1, 10, 5, "#d9ba7b")
    g.t[g.t == 4] = 5

    return {"tronco": (g, (0, 0, 0), None)}


def balista():
    g = G(104, 90, 118, 18)
    for i in range(48):
        x = round(15 * np.cos(i * np.pi / 24))
        y = round(15 * np.sin(i * np.pi / 24))
        g.caixa((x - 2, y + 18, -4), (x + 2, y + 22, 3), OURO, METAL)
    for i in range(-30, 31):
        g.caixa((-4, 16, i), (4, 24, i + 1), OURO if i % 10 < 2 else "#324771", METAL)
    g.caixa((-2, 18, 30), (2, 22, 46), "#63faff", LUZ)
    for s in [-1, 1]:
        for j in range(34):
            z = 19 - round(16 * (j / 34) ** 2)
            x = s * j
            g.caixa((x - 1, 18, z - 2), (x + 2, 22, z + 2), OURO if j % 9 < 3 else "#d2e4ff", METAL)
        g.cap((s * 34, 20, 3), (0, 20, -21), 0.7, 0.7, "#76feff", LUZ)
        g.caixa((s * 8 - 2, 4, -18), (s * 8 + 2, 16, 7), "#2e6dcc")
    for s in [-1, 1]:
        for z in [-12, 13]:
            for l in range(3):
                x = s * (14 + l)
                g.livre(
                    (x - 1, -1, z - 11),
                    (x + 1, 21, z + 11),
                    lambda X, Y, Z: np.hypot(Y - 10, Z - z) < 10,
                    lambda X, Y, Z: np.where((np.hypot(Y - 10, Z - z) > 8)[..., None], H(au), H("#273353")),
                    var=0.04,
                )
            for a in np.arange(4) * np.pi / 4:
                x = s * 17
                g.cap(
                    (x, 10 + 8 * np.cos(a), z + 8 * np.sin(a)), (x, 10 - 8 * np.cos(a), z - 8 * np.sin(a)), 1, 1, au, METAL
                )
            g.caixa((s * 18 - 1, 8, z - 2), (s * 18 + 1, 12, z + 2), cel, LUZ)
            g.caixa((-15, 8, z - 2), (15, 12, z + 2), "#483324")
    g.caixa((-11, 9, -19), (11, 16, 19), "#415581")
    P = {"tronco": (g, (0, 10, 0), None)}
    return P


PEGA = (11, 8)


def modelos(n):
    if n == "balista" or n == "centelha":
        p = balista() if n == "balista" else centelha()
        poses = {"parado": (0, 0, 0), "anda": (0, 10, 0), "golpe": (-8, 0, 0)}
        return leve.salva(n, [(p, {k: ({"tronco": a}, E2 * 0.8, (0, 0, 0)) for k, a in poses.items()})])
    if n == "vigia":
        P, o = nova("vigia", "recruta", "acoesc", cel, "garde")
    if n == "serafim":
        P, o = nova(
            "serafim",
            "titan",
            "sombra",
            sol,
            "trone",
            12,
            om="ouro",
            an="ouro",
            D="martelo_g",
            E=None,
            pe="acoesc",
            cp="vinho",
        )
    if n == "miguel":
        P, o = nova(
            "miguel",
            "marechal",
            "vinho",
            sol,
            "roi",
            8,
            pe="ouro",
            om="ouro",
            gola=None,
            cp="vinho",
            sa=("vinho", 7),
            D="espada",
            E="escudo_o",
            tipo="lamina",
        )
    if n == "gabriel":
        P, o = nova("gabriel", "clerigo", "creme", cel, "vide", 10, ma="aco", ro="azul", an="ouro", D="estandarte")
    if n == "rafael":
        P, o = nova(
            "rafael",
            "paladino",
            "jade",
            es,
            "myst",
            6,
            om="aco",
            ma="jade",
            cp="jade",
            sa=("jade", 8),
            D="cajado_sol",
            E=None,
            tipo="haste",
        )
    if n == "pegaso":
        P, o = nova("pegaso", "cavaleiro", "marinho", cel, "soleil", om="ouro", pe="aco")

    if n == "arqceleste":
        P, o = nova(n, "arqueiro", "creme", sol, "vide", ma="azul", tr="acoesc", cor=None, sa=("creme", 6), aljava=None)
        g = P["cabeca"][0]
        joia(g, 0, 15, 10, 2, sol)
        for a in np.arange(0, 6.29, 0.04):
            x, z = np.rint(np.array([np.cos(a), np.sin(a)]) * 9)
            h = 23 - round(z * 0.23)
            g.caixa((x - 1, h, z - 1), (x + 1, h + 2, z + 1), "#ffd365", METAL)
        asas(P, 24, 1, 0, 0)
        arco = P["armaE"][0]
        arco.c[arco.f] = H("#f5bd55")
        flecha = P["armaD"][0]
        flecha.c[flecha.f] = H(cel)
        flecha.t[flecha.f] = 6
    if n == "guardadivino":
        P, o = nova(n, "recruta", "creme", cel, "garde", pe="aco", om="aco", ta=None, sa=("azul", 6))
        c = cel
        g = G(44, 54, 30, 22)
        for y in range(-13, 16):
            w = min(10, 14 + y, 24 - y)
            mat(g, (-w, y, -2), (w, y + 1, 1), "azul", 0, 0)
            for s in [-1, 1]:
                ouro(g, (s * w - 1, y, 1), (s * w + 1, y + 1, 2))
        ouro(g, (-1, -9, 1), (1, 15, 2))
        ouro(g, (-9, 6, 1), (9, 8, 2))
        joia(g, 0, 6, 2, 4, c)

        P["armaE"] = (g, *P["armaE"][1:])
    if n == "salmista":
        P, o = nova(n, "clerigo", "creme", sol, "vide", ma="azul", ro="creme", es=("azul", "cruz"), D=None, tipo="magia")
        c = sol
        C = "#ffd365"
        A = "#eda632"
        g = G(84, 80, 46, 24)
        for s in [-1, 1]:
            for i in range(23):
                x = round(s * (4 + 8 * np.sin(i * 0.126)))
                g.caixa((x - 2, i, -2), (x + 2, i + 1, 2), A, METAL)
            joia(g, s * 7, 22, 0, 3, c)
        for i in range(-6, 7, 3):
            g.caixa((i, 2, 0), (i + 1, 20, 1), C, LUZ)
        ouro(g, (-8, 18, -1), (8, 20, 2))
        mat(g, (-8, 0, -2), (8, 5, 3), "ouro")
        joia(g, 0, 3, 3, 3, c)
        g.o = g.o + np.array([PEGA[0], PEGA[1], 0.0])  # a mão segura o braço de fora da harpa
        P["armaE"] = (g, (0, golpes.lim(P["anteE"][0], 1)[0] + 2.5, 0), "anteE")

    if n == "serafim":
        P["armaD"] = (espadão(), (0, -10, 0), "anteD")
    Q, ex = golpes.tudo(P, o)
    corpo = golpes.Corpo(P, o)
    if n == "salmista":  # a esquerda segura a harpa e a direita toca as cordas
        for k, base, tr, E, D in [
            ("parado", golpes.FIRME, (0, 0, 0), (0.95, -0.55, 0.72), (-0.35, -0.42, 0.78)),
            ("anda", Q["anda"], (6, 0, 0), (0.95, -0.55, 0.72), (-0.35, -0.42, 0.78)),
            ("prep", golpes.ATRAS, (-4, 8, 0), (0.95, -0.5, 0.72), (-1.0, -0.1, 0.5)),
            ("golpe", golpes.PASSO, (8, -6, 0), (0.95, -0.4, 0.95), (0.15, -0.35, 1.0)),
        ]:
            pernas = {p: v for p, v in base.items() if p[:5] in ("perna", "canel", "manto")}
            Q[k] = golpes.pose(corpo, pernas, tr, D=dict(m=D), E=dict(m=E, a=(4, -12, -6), fora=20))
    if n == "arqceleste":  # voa: corpo inclinado, pernas juntas para trás e asas batendo
        solta = {"pernaD": (16, 0, -3), "canelaD": (26, 0, 0), "pernaE": (8, 0, 3), "canelaE": (34, 0, 0)}
        junta = {"pernaD": (34, 0, -2), "canelaD": (20, 0, 0), "pernaE": (34, 0, 2), "canelaE": (20, 0, 0)}
        Q["anda"] = golpes.pose(
            corpo, junta, (34, 0, 0), D=dict(m=(-1.18, -0.7, 0.4), a=(70, 6, 0), fora=16), E=dict(m=(1.25, -0.6, 0.5), a=(40, 10, 0), fora=16)
        )
        golpes.cordas(P, o, Q["anda"])
        for k, q in Q.items():
            if k != "anda":
                q.update(solta)
            q.update(voo(42, 12) if k == "anda" else voo(38, 14))
        return leve.salva(n, [(P, {k: (q, E2, (0, 0, 0)) for k, q in Q.items()})], fixo=1, extra=dict(ex, bate=BATE))
    if n == "serafim":
        corpo.mao["E"] = np.array([0, -10, 0])
        for k, base in [("parado", golpes.FIRME), ("anda", Q["anda"])]:
            Q[k] = golpes.pose(corpo, base, D=dict(m=(-0.17, -0.62, 0.55), a=(8, 0, -45)), E=dict(v=8, fora=15))
        for k, base, tr, m, a in [
            ("prep", golpes.ATRAS, (-9, -22, 0), (-0.55, 0.32, 0.45), (-55, 0, 20)),
            ("golpe", golpes.PASSO, (15, 8, 0), (-0.3, -0.2, 0.8), (76, 0, 0)),
            ("fim", golpes.PASSO, (22, 12, 0), (-0.35, -0.36, 0.78), (96, 0, 0)),
        ]:
            Q[k] = golpes.pose(corpo, base, tr, D=dict(m=m, a=a), E=dict(v=8))
            Q[k]["armaD"]["R"] = Q[k]["armaD"]["R"] @ golpes.giro(0, 90, 0)  # vira o punho: bate com o fio, e não com o lado
    if n == "pegaso":
        B = cavalo2(("#97b6c9", "#cbdbea", "#f3f1e8", "#fff9ed"))
        asas(B, 35, 1, 0, 0, pivo=(6, 25, 6))
        patas = lambda f, t: {"pata0": (f, 0, 0), "pata1": (f, 0, 0), "pata2": (t, 0, 0), "pata3": (t, 0, 0)}  # iguais dos dois lados: não anda no ar
        galope = {
            "parado": dict(CAV["parado"], **patas(-24, 22), **voo(62, 14)),
            "anda": dict(CAV["anda"], **patas(-52, 50), **voo(72, 10)),
            "golpe": dict(CAV["golpe"], **patas(-66, 40), **voo(66, 4)),
        }
        return leve.salva(
            n,
            [
                (B, {k: (galope.get(k, galope["parado"]), E2 * 1.12, (0, 0, 0)) for k in Q}),
                (P, {k: (q, E2 * 0.92, (0, 15 * E2 * 1.12, -0.10)) for k, q in Q.items()}),
            ],
            fixo=1,
            extra=dict(ex, bate=BATE),
        )
    return leve.salva(n, [(P, {k: (q, E2 * o.get("grande", 1), (0, 0, 0)) for k, q in Q.items()})], extra=ex)


def classe(c, k):
    import r_jogos as rj

    o = rj.ficha("humano", c, k, base=VIGIA)
    o.update(
        pe="aco" if k < 3 else "ouro",
        mo="acoesc",
        an="ouro",
        bo="acoesc",
        ta=None,
        om="aco" if k == 2 else "ouro" if k == 3 else None,
    )
    tecido = dict(
        arqueiro="verdeesc",
        mago="marinho",
        invocador="roxo",
        ladino="preto",
        sacerdote="creme",
        engenheiro="couro",
        bombardeiro="vinho",
    ).get(c, "acoesc")
    P = pessoa2(o)
    P["cabeca"] = (rosto(tecido, cel, "garde"), (0, 0, 0), "pescoco")
    finalizar(P, "vigia", cel)
    if k == 3:
        nimbe(P, cel, 14, 6)
    if k == 2:
        joia(P["cabeca"][0], 0, 16, 9, 2, cel)
    Q, ex = golpes.tudo(P, o)
    return leve.salva(f"pm_anjo_{c}_{k}", [(P, {p: (q, E2, (0, 0, 0)) for p, q in Q.items()})], extra=ex)


if __name__ == "__main__":
    for n in (
        sys.argv[1:]
        or "centelha vigia arqceleste guardadivino salmista balista pegaso serafim miguel gabriel rafael".split()
    ):
        print(n, modelos(n)[0], flush=True)
