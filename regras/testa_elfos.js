// Confere as regras do Troll and Elves com os números da tabela e percorre as duas perspectivas sem abrir o Godot.
const assert = require('node:assert/strict'), M = require('./motor.js'), C = require('./elfos.js'), G = require('./ponte_elfos.js'), Itens = require('./itens.js'), T = require('./elfos_tabela.js');
const perto = (a, b, e = .01) => assert.ok(Math.abs(a - b) <= e, `${a} não é ${b}`);

/* ---- a tabela: tudo o que um nível pede ou vira existe ---- */
for (const k in C.OBRAS) C.OBRAS[k].nv.forEach((n, i) => {
  for (const v of n.vai || []) assert.ok(C.OBRAS[k].nv[v - 1], `${n.n} vira ${v}`); for (const r in n.pede || {}) assert.ok(C.OBRAS[r].nv.some(q => q.nv >= n.pede[r][0]), `${n.n} pede ${r}`);
  const [m, v] = C.modelo(k, i + 1); assert.ok(m && v >= 1 && v <= 5); C.dadosDe(k, n); C.poderes(n);
});
for (const k in C.LOJAS) for (const i of C.LOJAS[k].itens) { assert.ok(C.ITENS[i], i); assert.ok(C.dadosItem(i).length, i); assert.ok(C.ITENS[i].frase && C.ITENS[i].rar, i); assert.ok(require('node:fs').existsSync(require('node:path').join(__dirname, `../jogo/miniaturas/${C.ITENS[i].img}.webp`)), i); }

/* ---- os 6 espaços ---- */
{ const b = Itens.nova(), I = { a: { dano: 2 }, u: { dano: 1, unico: 'x' } }; assert.equal(b.length, 6); assert.equal(Itens.poe(b, 'u'), 0); assert.equal(Itens.recusa(b, I, 'u'), 'unico'); for (let i = 0; i < 5; i++) Itens.poe(b, 'a'); assert.equal(Itens.recusa(b, I, 'a'), 'cheia'); assert.equal(Itens.soma(b, I, 'dano'), 11);
  assert.ok(Itens.troca(b, 0, 5)); assert.equal(b[5].k, 'u'); assert.equal(Itens.tira(b, 5).k, 'u'); assert.equal(Itens.tira(b, 9), null); assert.equal(Itens.troca(b, 0, 'x'), false); }

/* ---- uma partida arrumada à mão ---- */
const jogo = (mapa = 'atenas') => C.novo({ mapa, elfos: 1, trolls: 1, semente: 3, bots: false, jogadores: [{ nome: 'E', lado: 'elfo' }, { nome: 'T', lado: 'troll' }] }), anda = (J, s) => { for (let i = 0; i < Math.round(s / C.DT); i++) J.passo(); };
const poe = (J, p, x, z) => { p.u.x = p.u.px = x; p.u.z = p.u.pz = z; p.u.rota = null; p.u.ordem = null; };
{
  const J = jogo(), [e, t] = J.js, c = J.M.clareiras[0], [i, j] = c.muros[0]; assert.equal(e.ouro, 30); assert.equal(t.ouro, 0); assert.equal(t.st.vida, 500); assert.equal(t.st.dano, 5); assert.equal(e.st.vida, 1);
  poe(J, e, ...c.dentro); assert.ok(J.ordem(0, { t: 'constroi', k: 'muro', i, j })); assert.equal(e.ouro, 26); const m = e.obras[0]; perto(m.hp, 12); anda(J, 2.1); assert.equal(m.obra, 0); perto(m.hp, 30);
  // a muralha fecha a base: o Troll não chega dentro, o Elfo passa
  const r = J.rota(2, ...c.porta, ...c.dentro), f = r[r.length - 1] || c.porta; assert.ok((f[0] - c.dentro[0]) ** 2 + (f[1] - c.dentro[1]) ** 2 > 4); const q = J.rota(3, ...c.porta, ...c.dentro).pop(); perto(q[0], c.dentro[0], 1.7); perto(q[1], c.dentro[1], 1.7);
  assert.ok(!J.ordem(0, { t: 'evolui', id: m.id, v: 3 })); assert.ok(J.ordem(0, { t: 'evolui', id: m.id, v: 2 })); anda(J, 2.1); assert.equal(m.nv, 2); assert.equal(m.vida, 60); assert.equal(J.ordem(0, { t: 'evolui', id: 1e9, v: 2 }), false); assert.equal(J.ordem(0, { t: 'evolui', id: m.id, v: '__proto__' }), false);
  // casa, torre e o que elas pedem
  const livre = (k, n) => { for (const v of c.chao) { const a = v % J.M.W, b = Math.floor(v / J.M.W); if (J.cabe(k, a, b, n, e) && Math.hypot(a - c.frente[0], b - c.frente[1]) > 4) return [a, b]; } }; const ergue = (k, nv = 1) => { const [a, b] = livre(k, C.OBRAS[k].tam); poe(J, e, (a - 1) * 1.6, (b - 1) * 1.6); e.u.ordem = null; const n = e.obras.length; J.ordem(0, { t: 'constroi', k, i: a, j: b }); if (e.obras.length === n) { poe(J, e, a * 1.6, b * 1.6); J.ordem(0, { t: 'constroi', k, i: a, j: b }); } assert.equal(e.obras.length, n + 1, k); const o = e.obras[n]; o.obra = .01; J.passo(); o.hp = o.vida; return o; };
  e.ouro = 1e6; e.madeira = 1e6; assert.equal(J.porqueErguer(e, 'natureza'), 'pede'); const casa = ergue('casa'); perto(e.renda, 1); assert.equal(J.porqueErguer(e, 'casa'), 'max'); ergue('mercador'); ergue('natureza'); ergue('guilda'); ergue('bandeira');
  // o mercado: 10 de madeira por 150; depois, 155
  e.ouro = 1000; e.madeira = 0; assert.ok(J.ordem(0, { t: 'madeira', q: 10 })); assert.equal(e.ouro, 850); assert.equal(J.preco, 155); assert.ok(J.ordem(0, { t: 'madeira', q: -10 })); assert.ok(e.ouro > 850 && e.ouro < 1000); assert.ok(J.preco < 155); assert.ok(!J.ordem(0, { t: 'madeira', q: 7 }));
  // wisps, minas e trabalhador
  e.ouro = 1e5; e.madeira = 1000; assert.ok(J.ordem(0, { t: 'wisp', nv: 1 })); assert.equal(e.ouro, 1e5 - 512); anda(J, 30); perto(e.rendaM, .125); assert.ok(J.ordem(0, { t: 'dourado' })); const l = livre('mina', 2); assert.ok(J.ordem(0, { t: 'mina', nv: 1, i: l[0], j: l[1] })); assert.equal(e.dourados.length, 0); assert.ok(!J.minaLivre(e, 1)); anda(J, 3.2); perto(e.renda, 2);
  assert.ok(J.ordem(0, { t: 'treina', nv: 1 })); anda(J, 4.2); assert.ok(e.trab); m.hp = 10; anda(J, 20); assert.ok(m.hp > 50, 'o trabalhador conserta'); assert.equal(casa.gasto, 0);
  // a marca diz se duas telas estão iguais
  assert.ok(Number.isInteger(J.marca()));
}
{ // o Troll: dano vira ouro, a loja devolve tudo, a barra antifeed
  const J = jogo(), [e, t] = J.js, c = J.M.clareiras[0], [i, j] = c.muros[0]; assert.ok(J.naToca(t)); t.ouro = 300; assert.ok(!J.ordem(1, { t: 'item', k: 'constructor' })); assert.ok(J.ordem(1, { t: 'item', k: 'dmg_1' })); assert.equal(t.st.dano, 7); assert.equal(t.ouro, 200); assert.ok(J.ordem(1, { t: 'vendeItem', v: 0 })); assert.equal(t.ouro, 300); assert.equal(t.st.dano, 5); assert.ok(!J.ordem(0, { t: 'item', k: 'dmg_1' }));
  poe(J, e, ...c.dentro); J.ordem(0, { t: 'constroi', k: 'muro', i, j }); anda(J, 31); const m = e.obras[0]; m.vida = m.hp = 1e4; m.semReparo = 99; poe(J, t, ...c.porta); t.ouro = t.ganho = 0; J.passo(); assert.ok(J.ordem(1, { t: 'bater', id: m.id })); const antes = m.hp; anda(J, 17.2); const tirou = antes - m.hp; assert.ok(tirou > 40 && tirou < 60, `bateu ${tirou}`); assert.ok(m.seco > J.t); assert.ok(t.ganho <= tirou + 30); const g = t.ganho; anda(J, 5); perto(t.ganho, g + 5, 1.5);
  // as Raízes perdem força no mesmo alvo
  poe(J, e, t.u.x + 3, t.u.z); const raiz = { t: 'magia', k: 'raiz', x: t.u.x, z: t.u.z }; if (J.ve('elfo', t.u)) { assert.ok(J.ordem(0, raiz)); perto(t.u.preso, 4.5); e.u.cds.raiz = 0; t.u.preso = 0; assert.ok(J.ordem(0, raiz)); perto(t.u.preso, 2.5); }
  e.u.hp = 0; t.u.preso = 0;
}
/* ---- a velocidade: multiplica o que se ganha, sem mexer no relógio ---- */
for (const [vel, ouro, teto, revela] of [[1, 0, 1e6, 60], [2, 300, 1e6, 30], [4, 800, 2e6, 21], [3, 0, 1e6, 60], ['constructor', 0, 1e6, 60]]) {
  const J = C.novo({ mapa: 'atenas', elfos: 1, trolls: 1, vel, semente: 3, bots: false, jogadores: [{ nome: 'E', lado: 'elfo' }, { nome: 'T', lado: 'troll' }] }), [e, t] = J.js, v = J.vel, c = J.M.clareiras[0], [i, j] = c.muros[0]; assert.equal(v, [2, 4].includes(vel) ? vel : 1); assert.equal(t.ouro, ouro); assert.equal(e.ouro, 30);
  perto(t.renda, C.CABANA[0].ganha * v); assert.ok(J.ordem(1, { t: 'magia', k: 'revela', x: 20, z: 20 })); perto(t.u.cargas.revela.t, revela);
  poe(J, e, ...c.dentro); J.ordem(0, { t: 'constroi', k: 'muro', i, j }); anda(J, 31); perto(J.t, 31); const m = e.obras[0]; m.vida = m.hp = 1e4; poe(J, t, ...c.porta); t.ouro = t.ganho = 0; assert.ok(J.ordem(1, { t: 'bater', id: m.id })); const h = m.hp; for (let k = 0; k < 40 && m.hp === h; k++) { t.ouro = 0; J.passo(); } assert.ok(m.hp < h); perto(t.ouro, Math.floor(h - m.hp) * v + t.renda * C.DT, .5);
  t.ouro = 1e9; J.passo(); assert.equal(t.ouro, teto);
}
perto(C.armadura(0), 1); perto(C.armadura(10), 1 / 1.6); perto(C.armadura(-10), 2 - 1 / 1.6);

/* ---- a mesma semente dá a mesma partida ---- */
{ const f = () => { const J = C.novo({ mapa: 'vila', elfos: 4, trolls: 2, dif: 2, semente: 11, humano: false }); for (let i = 0; i < 4000 && !J.fim; i++) { J.passo(); J.ev.length = 0; } return J.marca(); }; assert.equal(f(), f()); }

/* ---- a tela, dos dois lados, em todos os mapas ---- */
for (const mapa of Object.keys(C.MAPAS)) for (const lado of [0, 1]) {
  const duelo = C.MAPAS[mapa].duelo, a = M({ t: 'abrir', jogo: 'elfos', mapa, lado, nome: 'Teste', elfos: duelo ? 1 : 3, trolls: 1, dif: 1, semente: 7 }); assert.ok(!a.erro, a.erro);
  const v = a.mapa.vista, pede = m => M({ v, r: v.slice(0, 2), sob: [], sobre: '', ...m }), avanca = n => pede({ t: 'q', dt: n * C.DT, n });
  const passeia = h => { for (const g of h.gr) for (const b of g.bt) assert.ok(pede({ t: 'olha', sobre: 'c:' + b.id }).hud.ba, b.id); for (const b of [...(h.fi ? h.fi.bt : []), ...(h.loja ? [...h.loja.bt, ...h.loja.abas] : []), ...h.so]) assert.ok(pede({ t: 'olha', sobre: 'c:' + b.id }).hud.ba, b.id); };
  assert.equal(G.eu.papel, lado ? 'troll' : 'elfo'); assert.equal(a.nev.t.length, a.nev.w * a.nev.h); assert.equal(a.nev.t.includes('0'), !!lado); assert.equal(pede({ t: 'placar', liga: true }).hud.pl.l.length, duelo ? 2 : 4); pede({ t: 'placar', liga: false }); assert.equal(pede({ t: 'olha', solta: true }).segue, -1); assert.equal(pede({ t: 'tecla', k: ' ' }).segue, a.segue);
  for (const q of ['ouro', 'madeira', 'vida', 'outra', 'tempo']) assert.ok(pede({ t: 'olha', sobre: 'd:' + q }).hud.ba, q); passeia(pede({ t: 'olha' }).hud);
  const J = G.J, eu = G.eu;
  if (!lado) {
    const c = J.M.clareiras[0], [i, j] = c.muros[0]; poe(J, eu, ...c.dentro); let q = pede({ t: 'cmd', k: 'muro', r: [(i + 1) * 1.6, (j + 1) * 1.6] }); assert.ok(q.guia.livres && q.guia.ok); pede({ t: 'clique', b: 0, r: [(i + 1) * 1.6, (j + 1) * 1.6] }); avanca(25); assert.equal(eu.obras[0].k, 'muro');
    q = pede({ t: 'clique', b: 0, r: [(i + 1) * 1.6, (j + 1) * 1.6] }); assert.ok(q.hud.fi); passeia(q.hud); pede({ t: 'tecla', k: 'G' }); avanca(25); assert.equal(eu.obras[0].nv, 2); pede({ t: 'esc' }); passeia(pede({ t: 'cmd', k: 'mina' }).hud); pede({ t: 'esc' });
  } else {
    let q = avanca(5); assert.ok(q.hud.loja || pede({ t: 'olha' }).hud.loja, 'a loja abre na base'); eu.ouro = 1000; for (const l of Object.keys(C.LOJAS)) passeia(pede({ t: 'cmd', k: 'loja:' + l }).hud); pede({ t: 'cmd', k: 'it:dmg_2' }); pede({ t: 'cmd', k: 'it:hp_1' }); assert.equal(eu.bolsa[0].k, 'dmg_2'); pede({ t: 'cmd', k: 's:0' }); pede({ t: 'cmd', k: 's:3' }); assert.equal(eu.bolsa[3].k, 'dmg_2');
    q = pede({ t: 'cmd', k: 's:3' }); passeia(q.hud); pede({ t: 'cmd', k: 'vender' }); assert.equal(eu.bolsa[3], null); assert.equal(eu.ouro > 890, true); pede({ t: 'tecla', k: 'Z' }); assert.equal(G.plano, 'revela'); pede({ t: 'clique', b: 0 }); assert.equal(J.luz.length, 1); avanca(3);
  }
  console.log('ok', mapa, eu.papel);
}
