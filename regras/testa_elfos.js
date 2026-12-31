// Percorre as duas perspectivas e os controles de Troll and Elves sem abrir o Godot.
const assert = require('node:assert/strict'), M = require('./motor.js'), C = require('./elfos.js'), G = require('./ponte_elfos.js');
for (const mapa of Object.keys(C.MAPAS)) for (const lado of [0, 1]) {
  const a = M({ t: 'abrir', jogo: 'elfos', mapa, lado, nome: 'Teste', elfos: 3, trolls: 1, dif: 1, semente: 7 });
  const v = a.mapa.vista, r = v.slice(0, 2), pede = m => M({ v, r, sob: [], sobre: '', ...m });
  const avanca = n => pede({ t: 'q', dt: n * C.DT, n });
  assert.equal(G.eu.papel, lado ? 'troll' : 'elfo');
  assert.equal(a.nev.t.length, a.nev.w * a.nev.h);
  assert.equal(a.mapa.alto.v.length, (a.nev.w + 1) * (a.nev.h + 1));
  assert.equal(a.nev.t.includes('0'), !!lado);
  assert.equal(pede({ t: 'placar', liga: true }).hud.pl.l.length, 4);
  assert.equal(pede({ t: 'olha', solta: true }).segue, -1);
  assert.equal(pede({ t: 'tecla', k: ' ' }).segue, a.segue);
  for (const g of a.hud.gr) for (const b of g.bt) {
    assert.ok(pede({ t: 'olha', sobre: 'c:' + b.id }).hud.ba, b.id);
  }
  if (!lado) {
    const q = pede({ t: 'cmd', k: 'casa' });
    assert.ok(q.guia.livres);
    if (mapa === 'clareira') {
      assert.ok(q.guia.ok);
      pede({ t: 'clique', b: 0 });
      avanca(35);
      assert.equal(G.eu.obras[0].k, 'casa');
      assert.ok(pede({ t: 'clique', b: 0 }).hud.fi);
    } else pede({ t: 'esc' });
  } else {
    avanca(800);
    pede({ t: 'cmd', k: 'lamina' });
    assert.equal(G.eu.itens.lamina, 1);
    pede({ t: 'cmd', k: 'faro' });
    assert.ok(avanca(1).fx.some(f => f[0] === 'msg' && f[1].includes('Faro')));
  }
  console.log('ok', mapa, G.eu.papel);
}
