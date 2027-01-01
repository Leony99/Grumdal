"""Desenha os mapas que aparecem na escolha da sala, a partir das regras: jogo/interface/mapa_<mapa>.png.
uso: python ferramentas/mapas.py   (precisa do Node.js, do numpy e do Pillow; depois, abrir o projeto no Godot para importar)"""
import json, pathlib, subprocess
import numpy as np
from PIL import Image
RAIZ = pathlib.Path(__file__).resolve().parent.parent
JS = """globalThis.Racas = require('./regras/racas.js'); const E = require('./regras/elfos.js'), S = require('./regras/pimpa.js');
const e = Object.keys(E.MAPAS).map(k => { const m = E.montarMapa(k); return { k, tema: m.D.tema, W: m.W, H: m.H, t: [...m.t] }; });
const p = Object.keys(S.MAPAS).map(k => { const J = S.novo({ mapa: k, n: S.BASES(k), semente: 7, humano: false }); return { k, LX: J.LX, LZ: J.LZ, bases: J.js.map(q => [q.x, q.z]), clareiras: J.clareiras, arv: J.ob.filter(o => o.tipo === 'arvore').map(o => [o.x, o.z]) }; });
console.log(JSON.stringify({ e, p }));"""
D = json.loads(subprocess.run(['node', '-e', JS], cwd=RAIZ, capture_output=True, text=True, encoding='utf8', check=True).stdout)
cor = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
# mata (dois tons), estrada, clareira, toca dos Trolls, árvore de colher
TEMAS = {'floresta': '#2c6b34 #3a8440 #c9a66f #7ccc58 #b0563c #1f4f28', 'neve': '#7d9fb6 #9dbccf #a5927c #f2f8fb #b0563c #4e7488', 'outono': '#b5622a #d07c30 #a88660 #d8c65a #8f3a2c #7a3a18', 'pantano': '#33472b #41592f #92805a #87a657 #7a3f34 #202e1c'}

def salva(k, im, lado):
    """Aumenta em blocos inteiros e centra num quadrado transparente."""
    h, w = im.shape[:2]; n = max(1, lado // max(h, w)); im = np.kron(im, np.ones((n, n, 1))); h, w = im.shape[:2]; m = max(h, w)
    q = np.zeros((m, m, 4), np.uint8); a, b = (m - h) // 2, (m - w) // 2; q[a:a + h, b:b + w, :3] = im.clip(0, 255); q[a:a + h, b:b + w, 3] = 255; Image.fromarray(q).save(RAIZ / f'jogo/interface/mapa_{k}.png')

for m in D['e']:
    c = np.array([cor(x) for x in TEMAS[m['tema']].split()]); t = np.array(m['t']).reshape(m['H'], m['W']); r = np.random.default_rng(3).random(t.shape)
    im = c[np.array([0, 2, 3, 4, 5, 2])[t]]; im[(t == 0) & (r > .55)] = c[1]; im *= (.95 + .1 * r)[..., None]; salva(m['k'], im, 180)
for m in D['p']:
    p = 2.0; w, h = int(m['LX'] * 2 / p), int(m['LZ'] * 2 / p); z, x = np.mgrid[0:h, 0:w]; x = (x + .5) * p - m['LX']; z = (z + .5) * p - m['LZ']; r = np.random.default_rng(3).random((h, w))
    im = np.where((r > .5)[..., None], cor('#6cc04a'), cor('#61b142')); terra = np.zeros((h, w), bool)
    for a, b in m['bases']: terra |= np.maximum(abs(x - a), abs(z - b)) + np.minimum(abs(x - a), abs(z - b)) * .18 < 10.5
    for a, b in m['clareiras']: terra |= np.hypot(x - a, z - b) < 4.5
    im[terra] = cor('#cfa768')
    for a, b in m['arv']:
        i, j = int((b + m['LZ']) / p), int((a + m['LX']) / p)
        if 0 <= i < h and 0 <= j < w and not terra[i, j]: im[i, j] = cor('#2f7a34')
    for a, b in m['bases']: im[(abs(x - a) < 3.2) & (abs(z - b) < 3.2)] = cor('#a8382a')
    im *= (.96 + .08 * r)[..., None]; salva(m['k'], im, 180)
