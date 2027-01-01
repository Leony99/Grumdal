// Eventos do Pimp My Peon, incluindo o que o cliente recebe pela rede.
const assert = require('node:assert/strict'), S = require('./pimpa'), P = require('./protocolo');
const enviar = (j, cliente, completo) => P.aplicar(cliente, P.abrir(P.empacotar(j, 1, completo)), completo);
const tamanhos = new Set(), auras = new Set();
for (let semente = 1; semente <= 200 && (tamanhos.size < 3 || auras.size < 4); semente++) {
  const j = S.novo({ semente }), cliente = S.novo({ semente });
  j.t = 190; j.passo(.05);
  const b = j.un.find(u => u.p.chefe);
  tamanhos.add(j.un.filter(u => u.p === j.selva).length);
  if (!b) continue;
  auras.add(b.raridade);
  enviar(j, cliente, true);
  const visto = cliente.un.find(u => u.p.chefe);
  assert.equal(visto.raridade, b.raridade); assert.equal(visto.max, b.max);
  j.forca(j.chefao, 2);
  assert.equal(b.max, Math.round(j.chefao.st.vida * S.AURAS[b.raridade].vida));
  const p = j.js[0], u = j.un.find(u => u.p === p);
  b.x = u.x + 1; b.z = u.z; b.hp = .01;
  for (let i = 0; i < 80 && !b.morto; i++) j.passo(.05);
  assert(b.morto);
  assert.equal(new Set(p.ofertas[0]).size, 3);
  assert(p.ofertas[0].every(k => S.CARTAS[k].r === b.raridade));
}
assert.deepEqual([...tamanhos].sort(), [3, 5, 7]);
assert.equal(auras.size, 4);
const M = require('./motor'), ponte = require('./ponte_pimpa');
const inicio = M({ t: 'abrir', jogo: 'pimpa', nome: 'Eu', raca: 'orc', classe: 'guerreiro', n: 4, dif: 1, semente: 7 });
const j = ponte.J, p = ponte.eu, u = j.un.find(u => u.p === p), cliente = S.novo({ semente: 7 });
const b = { id: 900, raro: true, x: u.x, z: u.z, progresso: 0 };
j.baus.push(b, { id: 901, x: u.x, z: u.z, o: 35, m: 15 });
const passo = n => { for (let i = 0; i < n; i++) j.passo(.05); };
const ouro = p.ouro;
passo(20); assert(p.ouro >= ouro + 35); assert.equal(j.baus.length, 1);
enviar(j, cliente, true);
const v = j.un.find(u => u.p === j.js[1]), x = v.x, z = v.z, progresso = b.progresso;
v.x = b.x; v.z = b.z; passo(2); assert(b.disputa); assert.equal(b.progresso, progresso);
v.x = x; v.z = z; passo(5); j.ev.length = 0; enviar(j, cliente, false);
assert(cliente.baus[0].progresso > progresso);
const bx = b.x; b.x += 17; passo(1); assert.equal(b.progresso, 0); b.x = bx;
passo(101);
assert.equal(j.baus.length, 0); assert.equal(new Set(p.ofertas[0]).size, 3);
enviar(j, cliente, false); assert.deepEqual(cliente.js[0].ofertas, p.ofertas);
const k = p.ofertas[0][0], item = k.slice(3), antes = [p.ouro, p.madeira];
const hud = M({ t: 'q', dt: .2, n: 0, v: inicio.mapa.vista, sob: [], sobre: '' }).hud;
assert.equal(hud.ca.l.length, 3); assert(hud.ca.l.every(a => a.ic && a.n));
assert(!j.escolher(p, 'gigante')); assert(j.escolher(p, k)); assert(!j.escolher(p, k));
assert.deepEqual([p.ouro, p.madeira], antes); assert.equal(p.up[item], 1);
// Mede o primeiro impacto com a mesma semente e sem interferência das outras tropas.
function bomba(tipo, nivel, cartas = 0) {
  const cfg = { n: 2, semente: 42, jogadores: [{ raca: 'humano', classe: 'bombardeiro' }, { raca: 'humano', classe: 'arqueiro' }] };
  const j = S.novo(cfg), [p, q] = j.js, u = j.un.find(o => o.p === p);
  const alvo = tipo ? q.predios.find(o => o.tipo === tipo) : j.un.find(o => o.p === q);
  for (const o of [...j.un, ...p.predios, ...q.predios]) o.cd = 10;
  p.pontos = nivel; p.cartas.demolidor = cartas; j.recalc(p);
  while (p.pontos) assert(j.talento(p, 'classe'));
  Object.assign(u, { x: alvo.x + 4, z: alvo.z, foco: alvo, cd: 0 });
  const hp = alvo.hp;
  for (let i = 0; i < 30 && !j.voo.some(f => f.u === u); i++) j.passo(.05);
  const f = j.voo.find(f => f.u === u);
  assert.equal(f.t, 'bomba'); assert.equal(f.v, alvo);
  const cliente = S.novo(cfg); enviar(j, cliente, true);
  assert(cliente.voo.some(f => f.t === 'bomba'));
  for (let i = 0; i < 15 && hp === alvo.hp; i++) j.passo(.05);
  assert(hp > alvo.hp);
  return (hp - alvo.hp) / f.d * (tipo ? q.def / .9 : 1);
}
for (const tipo of ['torre', 'garagem']) {
  assert(Math.abs(bomba(tipo, 0) - 1.70) < 1e-6);
  assert(Math.abs(bomba(tipo, S.MAX_TAL) - 2.45) < 1e-6);
  assert(Math.abs(bomba(tipo, 0, 1) - 2.05) < 1e-6);
}
assert.equal(bomba(null, 0), bomba(null, S.MAX_TAL, 1));
// Os espíritos valem ouro apenas se o inimigo os abater.
{
  const j = S.novo({ n: 2, semente: 9, jogadores: [{ raca: 'humano', classe: 'invocador' }, { raca: 'humano', classe: 'arqueiro' }] });
  const [p, q] = j.js, u = j.un.find(a => a.p === p);
  assert.equal(q.st.tc, 15);
  u.alvo = q.gar; p.cdChama = 0; j.passo(.05);
  const [a, b] = j.un.filter(a => a.alma);
  assert.equal(a.max, u.max / 2);
  function premio(v, expirar) {
    const ouro = q.ouro;
    if (expirar) v.vive = .01;
    else j.voo.push({ t: 'tiro', p: q, v, d: 1000, k: 0, dur: .01 });
    j.passo(.05); assert(v.morto);
    return q.ouro - ouro - .05 * q.st.renda;
  }
  assert(Math.abs(premio(b, true)) < 1e-6);
  const metade = premio(a), inteiro = premio(u);
  assert(inteiro > 0 && Math.abs(metade * 2 - inteiro) < 1e-6);
}
for (const nivel of [0, S.MAX_TAL]) {
  const j = S.novo({ n: 2, semente: 5, jogadores: [{ raca: 'humano', classe: 'guardiao' }, { raca: 'humano', classe: 'ladino' }] });
  const [p, q] = j.js, v = j.un.find(a => a.p === p), u = j.un.find(a => a.p === q);
  p.tal.classe = nivel; j.recalc(p); p.st.cura = 0; // isola os golpes da cura na base
  const fator = nivel ? .57 : .82, dano = 10 * fator / (1 + p.st.arm * .06);
  const hp = v.hp;
  j.voo.push({ t: 'tiro', p: q, v, d: 10, k: 0, dur: .01 });
  j.passo(.05); assert(Math.abs(hp - v.hp - dano) < 1e-6);
  Object.assign(u, { x: v.x + .5, z: v.z, foco: v, alvo: v, golpe: .01 });
  j.passo(.05);
  const golpe = j.ev.find(e => e.t === 'golpe' && e.u === u);
  assert(Math.abs(hp - v.hp - dano * (1 + golpe.d / 10)) < 1e-6);
}
// Dois times dividem o mapa de duas bases, inclusive quando a ordem da sala intercala os times.
{
  const cfg = { n: 8, mapa: 'x1', unificado: true, times: [1, 0, 1, 0, 1, 0, 1, 0], semente: 24 };
  const j = S.novo(cfg), [a, inimigo, b] = j.js;
  assert.equal(j.bases.length, 2); assert.equal(a.gar, b.gar); assert.notEqual(a.gar, inimigo.gar);
  assert.equal(a.predios.length, 5); assert.equal(a.grupo.length, 4);
  b.ouro = b.madeira = 500;
  for (const k of ['mina', 'torre', 'comida', 'fogueira', 'arma', 'elmo', 'luvas', 'escudo', 'costas']) {
    assert(j.comprar(b, k)); assert.equal(inimigo.up[k], 0);
    for (const q of a.grupo) assert.equal(q.up[k], q === b || S.LOJA[k].grupo === 'base' ? 1 : 0);
  }
  assert.equal(a.ouro, 50); assert.equal(a.madeira, 25); assert(b.ouro < 500);
  b.ofertas.push(['up:torre']); assert(j.escolher(b, 'up:torre')); assert.equal(a.up.torre, 2);
  const t = a.predios[1]; t.cd = 1; j.passo(.05); assert.equal(t.cd, .95);
  const cliente = S.novo(cfg); enviar(j, cliente, true);
  assert.equal(cliente.js[2].gar, cliente.js[0].gar); assert.equal(cliente.js[0].up.torre, 2);
  assert.equal(cliente.js[2].up.arma, 1); assert.equal(cliente.js[0].up.arma, 0);
  j.voo.push({ t: 'tiro', p: inimigo, v: a.gar, d: 1e6, k: 0, dur: .01 });
  j.passo(.05); assert(a.grupo.every(q => !q.vivo && q.lugar === 2));
  assert(j.un.every(u => u.p.time !== a.time || u.morto)); assert.equal(j.fim.time, inimigo.time);
  const normal = S.novo({ ...cfg, mapa: '3x3', unificado: false });
  assert.equal(normal.bases.length, 8); assert(normal.comprar(normal.js[2], 'mina')); assert.equal(normal.js[0].up.mina, 0);
  assert.throws(() => S.novo({ ...cfg, times: [0, 0, 0, 0, 0, 1, 1, 1] }), /Times inválidos/);
  const cheio = S.novo({ n: 64, mapa: '4x4', unificado: true, times: Array.from({ length: 64 }, (_, i) => i % 16), semente: 7 });
  assert.equal(cheio.bases.length, 16); assert.equal(cheio.un.length, 384);
  assert(cheio.js.every(p => p.nome && p.K && p.R && p.grupo.length === 4));
}
// Diagonais nas quinas das estacas. O destino efetivo é o quadrado livre escolhido pela ordem.
for (const nivel of [5, 10, 20]) {
  const j = S.novo({ mapa: '2x2', n: 2, unificado: true, times: [0, 1], semente: 4, jogadores: [{ raca: 'mino', classe: 'guerreiro' }, { raca: 'orc', classe: 'guerreiro' }] });
  const p = j.js[0], u = j.tropa(p)[0];
  j.un = [u]; p.up.torre = nivel; j.recalc(p);
  for (const q of j.js) q.nasc = 1000;
  j.passo(.05);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
    u.x = p.x + sx * 5 / Math.SQRT2; u.z = p.z + sz * 5 / Math.SQRT2;
    j.ordenar([u], p.x + sx * 18 / Math.SQRT2, p.z + sz * 18 / Math.SQRT2, 'mov');
    const alvo = u.ordem;
    for (let i = 0; i < 240 && u.ordem; i++) j.passo(.05);
    assert(Math.hypot(u.x - alvo.x, u.z - alvo.z) < 1.5, 'Minotauro contorna as estacas de nível ' + nivel);
  }
}
{
  const j = S.novo({ n: 2, semente: 9, jogadores: [{ raca: 'anjo', classe: 'guerreiro' }, { raca: 'humano', classe: 'guerreiro' }] });
  const [p, outro] = j.js, u = j.tropa(p)[0], v = j.tropa(outro)[0];
  assert.equal(p.raca, 'anjo');
  assert(u.max > v.max);
  u.hp = u.max * .25;
  p.cdPoder = 0;
  assert(j.poder(p));
  assert(Math.abs(u.hp / u.max - .49) < .001);
  assert.equal(p.fx.grito, 4);
  assert(!outro.fx.grito && !j.poder(p));
}
console.log('OK: caminhos, Unificado, Invocador, Arqueiro, Guardião, Bombardeiro, grupos, quatro auras, morte do chefe, baús, disputa, recompensa, HUD e rede.');
