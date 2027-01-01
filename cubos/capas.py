# As ilustrações dos três jogos e o fundo do menu, montados com os modelos do próprio jogo: python capas.py [pimpa castelo elfos menu] → provas/capas/<jogo>.png
# python capas.py aplica [nomes] → grava em jogo/interface/capa_<jogo>.webp e menu.webp
import json, math, os, random, sys
import numpy as np
from PIL import Image, ImageFilter
import fotos

W, H, SAI = 1672, 941, '../provas/capas'
GRAMA = ['#4f8f34', '#5a9c3a', '#67aa42', '#78b94c']


def cubo(x, y, z, l, cor, brilho=0, giro=None): return [[x, y, z], list(l) if isinstance(l, (tuple, list)) else [l] * 3, cor, brilho, giro or [0, 0, 0]]


def moedas(R, n, c, abre, sobe):
    """Moedas saltando do baú, em leque"""
    r = []
    for _ in range(n):
        a, d = R.uniform(-1, 1), R.random() ** .6
        r.append(cubo(c[0] + a * abre * d, c[1] + sobe * d * (1 - .5 * a * a), c[2] + R.uniform(-.9, 1.1), (.26, .26, .07), R.choice(['#ffb81e', '#ffc93a', '#f0a010']), .35, [R.uniform(-60, 60), R.uniform(0, 180), R.uniform(0, 90)]))
    return r


def espalha(R, n, c, raio, cores, tam=(.05, .14), brilho=3.0):
    """Faíscas, brasas, poeira ou lascas em volta de um ponto"""
    return [cubo(c[0] + R.gauss(0, raio[0]), max(.05, c[1] + R.gauss(0, raio[1])), c[2] + R.gauss(0, raio[2]), R.uniform(*tam), R.choice(cores), brilho, [R.uniform(0, 90) for _ in range(3)]) for _ in range(n)]


def disco(x, y, z, r, cor, brilho):
    """Sol ou lua em blocos"""
    return [cubo(x, y, z - i * .3, (r * a, r * b, 1), cor, brilho) for i, (a, b) in enumerate(((1.5, 1.5), (2, 1), (1, 2)))]


def serra(R, z, x0, x1, passo, alto, cores):
    """Montanhas de blocos no horizonte"""
    r, x, fase = [], x0, R.uniform(0, 6)
    while x < x1:
        h = alto * (.45 + .3 * math.sin(x * .05 + fase) + .25 * math.sin(x * .13 + fase * 2)) + R.uniform(0, alto * .18)
        r.append(cubo(x, h / 2, z + R.uniform(-3, 3), (passo * 1.05, max(1, h), passo), R.choice(cores)))
        x += passo
    return r


def mata(R, n, x0, x1, z0, z1, L=('cena_arvore1', 'cena_arvore2', 'cena_pinho'), e=1.1):
    return [[R.choice(L), R.uniform(x0, x1), R.uniform(z0, z1), R.uniform(0, 360), 0, 0, e * R.uniform(.8, 1.3)] for _ in range(n)]


def moitas(R, n, x0, x1, z0, z1, e=.7):
    return [['cena_moita', R.uniform(x0, x1), R.uniform(z0, z1), R.uniform(0, 360), 0, 0, e * R.uniform(.7, 1.3)] for _ in range(n)]


def pimpa():
    """A tropa de luxo sai correndo pela entrada da muralha, com a base dos Orcs atrás"""
    R = random.Random(3)
    return dict(fov=32, de=[0, 1.5, 15], para=[0, 3.0, 0], ceu='#8fb4cc', chao=GRAMA, nevoa=.001, itens=[
        ['pm_orc_guerreiro_3', 0, 4.2, 0, 'anda@0', 0, 1.55, .2], ['pm_orc_guardiao_3', -2.5, 2.0, 8, 'anda@0.45', 0, 1.4, .3], ['pm_orc_arqueiro_3', 2.6, 2.0, -8, 'anda@0.45', 0, 1.4, .3],
        ['pm_orc_mago_3', -5.5, .2, 12, 'anda@0', 0, 1.35, .15], ['pm_orc_bombardeiro_3', 5.3, .2, -12, 'anda@0', 0, 1.35, .15],
        *[['orc_muralha', x, -6, 0, 5, 0, 2.5] for x in (-11.2, 11.2)], ['orc_sede', 0, -25, 0, 5, 0, 2.0], *mata(R, 10, -44, -18, -46, -34), *mata(R, 10, 18, 44, -46, -34)],
        cine=dict(sol=[-38, 32, '#ffe2b0', 2.0], enche=[-20, -150, '#a9d0ff', .9], ambiente=['#c4d4f0', .55], ceu=['#2f86d6', '#5fb4ec', '#c8ecfa'], nevoa=[.0008, '#ffffff', .0], foco=[4, 24, .05], corre=17, cubos=[]))


def castelo():
    """Um castelo de cada lado e três duelos no meio do campo, azul contra vermelho"""
    R = random.Random(8)
    return dict(fov=30, de=[0, 2.5, 19], para=[0, 4.15, 0], ceu='#9cc4e4', chao=GRAMA, nevoa=.001, itens=[
        ['paladino', -2.5, 4.4, 42, 'golpe@0.45', 0, 1.75], ['guarda', 2.6, 4.4, -42, 'golpe@0.7', 1, 1.75],
        ['recruta', -8.3, -1.2, 44, 'golpe@0.45', 0, 1.35], ['diabrete', -5.7, -1.2, -40, 'golpe@0.45', 1, 1.4], ['recruta', 6.4, -1.5, 44, 'golpe@0.45', 0, 1.35], ['guarda', 9.0, -1.5, -30, 'golpe@0.45', 1, 1.35],
        ['humano_sede', -11.5, -19, 26, 5, 0, 1.55], ['demonio_sede', 11.5, -19, -26, 5, 1, 1.55], *mata(R, 9, -6, 6, -62, -46, ('cena_pinho',), 1.3)],
        cine=dict(sol=[-30, 24, '#ffd9a0', 2.0], enche=[-20, -155, '#ffb070', 1.1], ambiente=['#c8c8ec', .55], ceu=['#2f78d0', '#6cb4ea', '#ffe6b8'], nevoa=[.0008, '#ffd0a0', .0], foco=[4, 32, .06], cubos=[
            *disco(0, 17, -150, 15, '#fff0c0', 1.0), *serra(R, -125, -150, 150, 8, 13, ['#8d7f9c', '#9787a4', '#837592'])]))


def elfos():
    """À direita a floresta, com o druida no meio das árvores; à esquerda o Troll chega atacando"""
    R = random.Random(5)
    return dict(fov=32, de=[0, 1.9, 16.5], para=[0, 3.8, 0], ceu='#1d4560', noite=True, chao=['#33482c', '#3c5433', '#466039', '#516d42'], nevoa=.004, itens=[
        ['brigao', -3.5, 1.2, 38, 'golpe@0.8', 1, 2.6], ['druida', 4.1, 3.0, -34, 'golpe@0.6', 0, 1.4], ['luz', 3.0, 6.6, '#ffe9c8', 3.4, 3.5, 7], ['luz', -2.5, 6.5, '#dcecff', 6.5, 5, 11], ['luz', -8.5, -1, '#ff7a3a', 6, 6, 10],
        ['wisp', 6.4, 3.4, 0, 'parado', 0, .5, 2.6], ['wisp', 2.6, 2.2, 0, 'parado', 0, .45, 3.0],
        *[[m, x, z, g, 0, 0, e] for m, x, z, g, e in (('cena_arvore1', 2.3, -2.6, 20, 1.6), ('cena_arvore2', 6.6, -2.0, 80, 1.8), ('cena_arvore1', 9.4, .6, 140, 1.8), ('cena_pinho', 4.6, -6.0, 0, 2.2), ('cena_pinho', 8.6, -5.5, 40, 2.4), ('cena_arvore1', 7.3, 3.2, 200, 1.5), ('cena_arvore2', 1.3, -7.5, 60, 1.7), ('cena_arvore2', 11.5, -3, 20, 2.0))],
        *mata(R, 26, 3, 40, -34, -10, e=2.0), *mata(R, 16, -46, 2, -60, -46, e=1.6), *moitas(R, 5, 2, 8, 4.5, 6.5, .5)],
        cine=dict(sol=[-35, 28, '#a8ccff', 1.5], enche=[-25, 160, '#7fb8ff', 1.3], ambiente=['#6f92c4', .55], ceu=['#071426', '#123a58', '#1f5570'], nevoa=[.003, '#5f9cc0', .0], foco=[4, 24, .06], cubos=disco(-58, 50, -150, 10, '#cfe4f5', .6)))


def menu():
    """Fundo do menu: heróis de várias raças correm para a tela, com o castelo atrás. A esquerda fica sob os botões"""
    R = random.Random(11)
    return dict(w=2560, h=1440, fov=32, de=[-3.6, 1.6, 20], para=[-3.6, 3.7, 0], ceu='#9cc4e4', chao=GRAMA, nevoa=.001, itens=[
        ['paladino', -1.0, 5.2, -4, 'anda@0', 0, 1.6, .2], ['bruto', -3.6, 3.0, 6, 'anda@0.45', 0, 1.5, .3], ['arqueira', 1.8, 3.0, -12, 'anda@0.45', 0, 1.5, .3],
        ['guardiao', -6.1, .6, 10, 'anda@0', 0, 1.5, .15], ['touro', 4.9, .4, -16, 'anda@0', 0, 1.45, .15], ['pegaso', 6.0, -4.5, -28, 'anda@0.2', 0, 1.15, 6.9],
        ['humano_sede', 2.2, -21, -4, 5, 0, 1.75], *mata(R, 16, -48, -16, -46, -28), *mata(R, 14, 17, 44, -46, -28), *moitas(R, 4, -6, 3, 8, 9.5, .45),
        ['cena_nuvem1', -16, -90, 0, 0, 0, 2.0, 40], ['cena_nuvem2', 24, -95, 0, 0, 0, 2.0, 46]],
        cine=dict(sol=[-34, 30, '#ffdca6', 2.0], enche=[-20, -150, '#ffc890', 1.0], ambiente=['#c4d0f0', .55], ceu=['#2f78d0', '#6cb4ea', '#ffe6b8'], nevoa=[.0008, '#ffe0b0', .0], foco=[4, 30, .05], corre=15, cubos=[]))


CENAS = dict(pimpa=pimpa, castelo=castelo, elfos=elfos, menu=menu)
TOM = dict(menu=((.97, .99, 1.07), (1.05, 1.01, .94)), pimpa=((.98, 1.0, 1.06), (1.05, 1.01, .93)), castelo=((.95, .96, 1.10), (1.06, 1.0, .92)), elfos=((.92, 1.01, 1.10), (1.04, 1.02, .97)))   # sombras, luzes


def revela(n):
    """Acabamento de cinema: brilho espalhado, contraste, sombra fria e luz quente, cantos escuros"""
    im = Image.open(f'{SAI}/{n}.png').convert('RGB')
    W, H = im.width // 2, im.height // 2
    im = im.resize((W, H), Image.LANCZOS)
    a = np.asarray(im, float) / 255
    claro = Image.fromarray((np.clip((a - .72) / .28, 0, 1) * 255).astype('uint8'))
    for r, f in ((10, .16), (45, .20)): a = 1 - (1 - a) * (1 - f * np.asarray(claro.filter(ImageFilter.GaussianBlur(r)), float) / 255)
    l = a.mean(2, keepdims=True)
    s, q = (np.array(x) for x in TOM[n])
    a = a * (s * (1 - l) + q * l)
    a = a * .72 + .28 * (a * a * (3 - 2 * np.clip(a, 0, 1)))
    y, x = np.mgrid[-1:1:H * 1j, -1:1:W * 1j]
    a = a * (1 - .42 * np.clip((x * x * .75 + y * y * .6) - .35, 0, 1))[..., None]
    Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).save(f'{SAI}/{n}.png')


def faz(nomes):
    os.makedirs(SAI, exist_ok=True)
    p = f'{SAI}/_{nomes[0]}.json'
    with open(p, 'w') as f: json.dump([dict(c, nome=n, w=c.get('w', W) * 2, h=c.get('h', H) * 2) for n, c in ((n, CENAS[n]()) for n in nomes)], f)
    s = fotos.godot('res://telas/cena.tscn', '--windowed', '--resolution', '320x200', '--position', '20,20', '--', os.path.abspath(p), os.path.abspath(SAI))
    print('\n'.join(l[:300] for l in s.splitlines() if 'rror' in l or 'ERROR' in l or 'falta' in l or '  at' in l))
    os.remove(p)
    for n in nomes: revela(n)


if __name__ == '__main__':
    if sys.argv[1:2] == ['aplica']:
        for n in sys.argv[2:] or CENAS: Image.open(f'{SAI}/{n}.png').convert('RGB').save('../jogo/interface/' + ('menu' if n == 'menu' else 'capa_' + n) + '.webp', quality=92, method=6)
    else: faz(sys.argv[1:] or list(CENAS))
