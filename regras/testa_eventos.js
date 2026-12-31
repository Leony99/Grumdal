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
console.log('OK: Bombardeiro, grupos, quatro auras, morte do chefe, baús, disputa, recompensa, HUD e rede.');
