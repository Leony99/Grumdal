// Confere o Castle Wars sem tela: ordens do painel, votação e o efeito dos diferenciais de cada raça: node regras/testa_castelo.js
const motor = require('./motor.js'), C = require('./castelo.js'), ponte = require('./ponte_castelo.js'); let ruim = 0;
const ok = (n, v, d = '') => { if (!v) ruim++; console.log(v ? 'ok  ' : 'RUIM', n, d); };
const base = { t: 'abrir', jogo: 'castelo', nome: 'Eu', raca: 'orc', n: 1, dif: 1, semente: 7, lado: 0 };
let v, a; const abre = o => { a = motor({ ...base, ...o }); if (a.t === 'erro') throw Error(a.erro); v = a.mapa.vista; return a; };
const q = (m, x = v[0], z = 0) => { const r = motor({ v, r: [x, z], sob: [], sobre: '', ...m }); if (r.t === 'erro') throw Error(r.erro); return r; };
const anda = s => { let r; for (let t = 0; t < s; t += a.dt) r = q({ t: 'q', dt: a.dt, n: 1 }); return r; };
// ---- ordens
abre({}); const eu = () => ponte.eu, J = () => ponte.J; const casas = () => eu().casas.filter(Boolean);
eu().ouro = 20000; eu().madeira = 5000; let r = q({ t: 'cmd', k: 'bruto' }); ok('escolher a tropa mostra onde construir', r.guia && r.guia.livres && r.guia.livres.t.includes('1'), r.guia.livres.t.split('1').length - 1 + ' quadradinhos');
const [lx, lz] = eu().lugares[J().lugarPara(eu(), 'bruto')[0]]; r = q({ t: 'olha' }, lx, lz); ok('o alvo cobre 2x2 debaixo do mouse', r.guia && r.guia.ok === 1 && r.guia.alvo[2] - r.guia.alvo[0] === 2 && Math.abs(r.guia.x - lx) < .01 && Math.abs(r.guia.z - lz) < .01); q({ t: 'clique', b: 0, x: lx, z: lz }, lx, lz); const feito = casas().length; ok('clique constrói', feito === 1);
q({ t: 'cmd', k: 'bruto' }); r = q({ t: 'olha' }, lx + 1.6, lz); ok('meio quadrado em cima de outra fica vermelho', r.guia.ok === 0); q({ t: 'clique', b: 0 }, lx + 1.6, lz); ok('e não constrói', casas().length === 1);
const c0 = casas()[0]; q({ t: 'esc' }); anda(8); ok('a tropa sai da casa', J().tropas ? J().tropas.length : anda(8).u.length > 0);
r = q({ t: 'clique', b: 0, x: c0.x, z: c0.z }, c0.x, c0.z); ok('clicar na casa abre a ficha', !!r.hud.fi, r.hud.fi && r.hud.fi.t); q({ t: 'cmd', k: 'evoluir' }); anda(1); ok('evoluir', c0.nv === 2, 'nível ' + c0.nv);
const ouro = eu().ouro; q({ t: 'cmd', k: 'vender' }); ok('vender pede confirmação', casas().includes(c0)); q({ t: 'cmd', k: 'vender' }); ok('vender devolve ouro', !casas().includes(c0) && eu().ouro > ouro);
const p0 = eu().pesq.armas; q({ t: 'cmd', k: 'armas' }); ok('pesquisa', eu().pesq.armas === p0 + 1); q({ t: 'cmd', k: 'wisp' }); anda(1); ok('wisp', eu().wisps === 2);
eu().ouro = 0; q({ t: 'cmd', k: 'armas' }); ok('sem ouro não compra', eu().pesq.armas === p0 + 1);
r = q({ t: 'tecla', k: 'F' }); ok('todo botão tem balão', a.hud.gr.every(g => g.bt.every(b => { const h = q({ t: 'olha', sobre: 'c:' + b.id }); return h.hud.ba && h.hud.ba[0]; })));
J().castelos[1].hp = 1; eu().ouro = 1e5; eu().madeira = 1e5; for (let k = 0; k < 40; k++) { q({ t: 'cmd', k: 'bruto' }); const [x, z] = eu().lugares[J().lugarPara(eu(), 'bruto')[0]]; q({ t: 'clique', b: 0 }, x, z); q({ t: 'esc' }); } r = null; for (let i = 0; i < 6000 && !(r && r.hud && r.hud.fim); i++) r = q({ t: 'q', dt: a.dt, n: 1 }); ok('o castelo cai e aparece o fim', r.hud && r.hud.fim, r.hud && r.hud.fim ? r.hud.fim.t : '');
// ---- votação
function aposVotos(cfg) {
  const j = C.novo(cfg);
  for (let i = 0; j.votando() && i < C.VOTO / C.DT + 2; i++) j.passo();
  if (j.votando()) throw Error('votação sem fim');
  return j;
}
{
  const j = C.novo({ n: 3, semente: 5, jogadores: [{ nome: 'a', raca: 'orc', lado: 0 }, { nome: 'b', raca: 'elfo', lado: 0 }] });
  const saldo = j.js.map(p => [p.ouro, p.madeira]), cmd = { t: 'constroi', k: 'bruto', c: j.lugarPara(j.js[0], 'bruto')[0] };
  let parado = j.votando() && !j.ordem(0, cmd) && !j.ordem(0, { t: 'wisp' });
  for (let k = 0; k < C.VOTO / C.DT + 2 && j.votando(); k++) {
    j.passo();
    parado &&= !j.t && !j.predios.length && !j.un.length && j.js.every((p, i) => p.ouro === saldo[i][0] && p.madeira === saldo[i][1]);
  }
  ok('3x3 aguarda ambas as votações, sem tropas, construções ou renda', parado && !j.votando() && j.passos > 0);
  ok('3x3 libera a construção humana ao terminar', j.ordem(0, cmd));
  j.passo(); ok('o relógio começa no primeiro passo jogável', j.t === C.DT);
}
abre({ n: 2 }); const c = J().castelos[0]; ok('2x2 abre a votação', c.falta > 0 || c.racas.length < 2, c.racas.join(' ou ')); r = anda(.4); const vo = q({ t: 'olha' }).hud.vo; ok('só as raças do time aparecem', vo && vo.c.length === c.racas.length && vo.t.length === c.racas.length);
q({ t: 'cmd', k: 'voto:castelo:mino' }); ok('raça de fora é recusada', !c.voto.castelo[eu().i]); q({ t: 'cmd', k: 'voto:castelo:' + c.racas[1] }); ok('voto entra', c.voto.castelo[eu().i] === c.racas[1]);
anda(C.VOTO + 1); ok('votação termina', c.falta === 0 && c.raca.castelo && c.raca.torres, JSON.stringify(c.raca));
{ const n = { [c.racas[0]]: 0, [c.racas[1]]: 0 }; let maioria = 0; for (let s = 1; s <= 60; s++) { const j = C.novo({ jogadores: [{ nome: 'a', raca: 'orc', lado: 0 }, { nome: 'b', raca: 'elfo', lado: 0 }, { nome: 'c', raca: 'orc', lado: 0 }], n: 3, dif: 1, semente: s }), k = j.castelos[0]; k.voto.castelo = { 0: 'orc', 1: 'elfo' }; k.voto.torres = { 0: 'elfo', 1: 'elfo', 2: 'orc' }; k.voto.castelo[2] = s % 2 ? 'elfo' : 'orc'; for (let t = 0; t < 3; t += C.DT) j.passo(); if (k.falta === 0 && k.raca.torres === 'elfo' && k.raca.castelo === (s % 2 ? 'elfo' : 'orc')) maioria++; } ok('a maioria ganha', maioria === 60, maioria + ' de 60');
  let o = 0; for (let s = 1; s <= 200; s++) { const j = C.novo({ jogadores: [{ nome: 'a', raca: 'orc', lado: 0 }, { nome: 'b', raca: 'elfo', lado: 0 }], n: 2, dif: 1, semente: s }), k = j.castelos[0]; k.voto.castelo = { 0: 'orc', 1: 'elfo' }; k.voto.torres = { 0: 'orc', 1: 'orc' }; for (let t = 0; t < 3; t += C.DT) j.passo(); if (k.raca.castelo === 'orc') o++; } ok('empate vai para o sorteio', o > 70 && o < 130, `orc ${o}, elfo ${200 - o}`); }
// ---- diferenciais, no 1x1
for (const raca of Object.keys(C.BONUS)) { const B = C.BONUS[raca], j = C.novo({ jogadores: [{ nome: 'a', raca, lado: 0 }], n: 1, dif: 1, semente: 3 }), k = j.castelos[0]; const g = j.guardas.find(g => g.lado === 0); ok(raca, k.falta === 0 && k.raca.castelo === raca && k.raca.torres === raca && Object.entries(B.torres.d).every(([x, y]) => g.D[x] === y) && Object.keys(B.castelo.b).every(x => x in B.castelo.b && B.castelo.b[x] > 0), `${B.castelo.nome}: ${B.castelo.curto} | ${B.torres.nome}: ${B.torres.curto}`); }
// ---- território: encher tudo, dos dois lados, sem uma pisar na outra nem sair dele
for (const n of [1, 2, 3]) for (const lado of [0, 1]) {
  const j = C.novo({ jogadores: [{ nome: 'a', raca: 'orc', lado }], n, dif: 1, semente: 5, bots: false }), p = j.js[j.meu], T = j.terra; let k = 0; while (!j.cheia(lado) && k++ < 900) { p.ouro = p.madeira = 1e6; if (!j.ordem(j.meu, { t: 'constroi', k: 'bruto', c: j.lugarPara(p, 'bruto')[0] })) break; }
  const b = j.predios.filter(b => b.lado === lado), junto = b.some((a, i) => b.some((d, m) => m > i && Math.abs(a.x - d.x) < 3.19 && Math.abs(a.z - d.z) < 3.19)); ok(`${n}x${n} lado ${lado}: enche sem sobrepor`, j.cheia(lado) && !junto && b.length >= T.tropa.length, `${b.length} construções em ${T.cel.reduce((a, b) => a + b)} quadradinhos`);
  const u = b[3]; j.ordem(j.meu, { t: 'vende', c: u.c }); ok('  vender libera o lugar', !j.cheia(lado) && j.livreEm(lado, u.c));
}
{ const j = C.novo({ n: 1, dif: 1, semente: 8 }); while (j.t < 150) j.passo(); ok('o computador constrói', j.predios.filter(b => b.lado !== j.js[j.meu].lado).length > 2, j.predios.length + ''); }
{ abre({ n: 1, raca: 'demonio' }); ok('1x1 já abre com o chão da raça', a.mapa.tons[2][5] === 3); let s = 1, tem = null; for (; s < 9 && !tem; s++) { abre({ n: 2, semente: s }); if (J().castelos[0].falta > 0) for (let t = 0; t < C.VOTO + 2; t += a.dt) { const r = q({ t: 'q', dt: a.dt, n: 1 }); if (r.tema) tem = r.tema; } } ok('depois da votação o chão muda', tem && tem.tons.length === 6 && tem.itens.length > 10, tem && tem.itens.length + ' enfeites'); }
// ---- Erguer os Mortos: a tropa volta em frente ao castelo, dos dois lados
for (const lado of [0, 1]) { const j = C.novo({ jogadores: [{ nome: 'a', raca: 'morto', lado }], n: 1, dif: 1, semente: 4, bots: false }), p = j.js.find(q => q.lado === lado), c = j.castelos[lado], D = C.defDe('morto', 'esqueleto'); p.skill = 0; for (let i = 0; i < 17; i++) p.caidos.push({ D, nv: 1, x: 0, z: 0 }); j.ordem(p.i, { t: 'skill' }); j.passo();
  const l = j.un.filter(u => u.lado === lado), d = Math.max(...l.map(u => Math.hypot(u.x - c.x, u.z - c.z))); ok(`lado ${lado}: os 17 revivem junto do castelo`, l.length === 17 && d < 12, `no máximo a ${d.toFixed(1)} passos`); }
{ const j = C.novo({ jogadores: [{ nome: 'a', raca: 'orc', lado: 0 }], n: 1, dif: 1, semente: 4 }); while (j.t < 200) j.passo(); ok('as cartas ficam na ordem em que foram pegas', j.js.some(p => p.pegou.length > 0) && j.js.every(p => p.pegou.length === p.pegas && p.pegou.every(k => p.cartas[k]))); }
for (const n of [1, 2, 3]) for (const lado of [0, 1]) for (let extras = 1; extras <= 4; extras++) {
  const j = aposVotos({ n, semente: 17 }), c = j.castelos[lado], p = j.js.find(a => a.lado === lado);
  const torres = () => j.guardas.filter(g => g.lado === lado);
  let certo = torres().length === 2 && c.muros.length > 0 && c.postos.length === 8;
  p.ouro = p.madeira = 50000;
  for (let nv = 1; nv <= 10; nv++) {
    certo &&= j.ordem(p.i, { t: 'pesquisa', k: 'muralha' });
    if (nv === 5) {
      const k = 'sentinela' + extras;
      p.ofertas.push([k, 'bolsa', 'pele']);
      certo &&= C.CARTAS[k].r === extras - 1 && j.ordem(p.i, { t: 'carta', i: 0, q: 0 });
    }
    const visual = [1,1,2,2,3,3,4,4,4,5][nv-1];
    certo &&= torres().length === (nv < 5 ? 2 : 2 + extras) &&
      torres().every(g => g.nv === visual && g.dano === g.D.dano * (1 + .4 * nv));
  }
  ok('muralha e níveis', certo, [n, lado, extras]);
}
{
  const j = aposVotos({ n: 2, semente: 7 }), [p, q] = j.js.filter(p => !p.lado);
  for (const a of [p,q]) a.ofertas.push(['sentinela4', 'sentinela2', 'bolsa']);
  j.ordem(p.i, { t: 'carta', i: 0, q: 0 });
  ok('simultâneas', !j.ordem(q.i, { t: 'carta', i: 0, q: 0 }) && q.pegas === 0 &&
    q.ofertas[0][1] === 'sentinela2' && new Set(q.ofertas[0]).size === 3);
  j.ordem(q.i, { t: 'carta', i: 1, q: q.revisao });
  ok('limite por time', j.castelos[0].torres === 8 && j.castelos[1].torres === 2);
}
for (const n of [1,2,3]) {
  const j = aposVotos({ n, semente: 31 });
  const area = j.terra.cel.reduce((a,v) => a + v, 0);
  ok('área útil por jogador', n === 1 ? area === 648 : Math.abs(area / n - (n === 2 ? 600 : 550)) <= 10, area / n);
  for (const c of j.castelos) {
    const p = j.js.find(q => q.lado === c.lado);
    for (let i = 0; i < 6; i++) {
      p.ofertas.push(['sentinela1','bolsa','lenha']);
      j.ordem(p.i, {t:'carta',i:0,q:i});
    }
    const torres = j.guardas.filter(g => g.lado === c.lado);
    ok('oito torres distintas na muralha', torres.length === 8 && torres.every((g,i) =>
      torres.slice(i+1).every(h => Math.hypot(g.x-h.x,g.z-h.z) > 4.3)), [n,c.lado]);
  }
}
// O inicial conta para o limite individual, os prêmios das cartas não.
for (const n of [1,2,3]) {
  const j = aposVotos({ n, semente: 14 });
  for (const p of j.js) {
    p.ouro = 50000;
    p.ofertas.push(['wisp','bolsa','lenha']);
    let certo = j.ordem(p.i, { t: 'carta', i: 0, q: 0 });
    for (let i = 1; i < C.WISP.max; i++) certo &&= j.ordem(p.i, { t: 'wisp' });
    const saldo = p.ouro;
    certo &&= !j.ordem(p.i, { t: 'wisp' }) && p.ouro === saldo && p.wisps === C.WISP.max + 3;
    ok('limite individual de wisps e extras das cartas', certo, [n, p.i]);
  }
}
// As duas enciclopédias e os dois motores devem usar o mesmo modelo.
{
  const fs = require('node:fs'), jogos = require('../jogo/dados/jogos.json');
  const modelos = new Set();
  for (const jogo of ['castelo','pimpa']) for (const raca of Object.keys(C.BONUS)) {
    const r = jogos.find(j => j.id === jogo).racas.find(r => r.id === raca);
    const ficha = r.grupos.flatMap(g => g.itens).find(i => i.id === 'muro');
    const modelo = raca === 'elfo' ? 'te_muro' : raca + '_muralha';
    modelos.add(modelo);
    const a = abre({ jogo, raca, n: jogo === 'castelo' ? 1 : 2, classe: 'guerreiro' });
    const ponteJogo = require('./ponte_' + jogo), p = ponteJogo.eu;
    const visuais = jogo === 'castelo' ? [0,3,5,7,10] : [0,5,10,15,20];
    const nomes = a.m.slice();
    let certo = ficha.mods.length === 5;
    for (const [i, nv] of visuais.entries()) {
      p.ouro = p.madeira = 100000;
      if (jogo === 'pimpa') p.up.torre = nv;
      else while (p.pesq.muralha < nv) {
        if (!ponteJogo.J.ordem(p.i, { t: 'pesquisa', k: 'muralha' })) throw Error('pesquisa');
      }
      const quadro = i ? q({t:'q',dt:a.dt,n:1}) : a;
      if (i) nomes.push(...quadro.m);
      const [id, fase] = ficha.mods[i];
      certo &&= id === modelo && fase === i+1 &&
        fs.existsSync(__dirname + '/../jogo/miniaturas/' + id + '_' + fase + '.webp') &&
        quadro.ob.some(o => nomes[o[1]] === id+'@'+fase && o[9] === (jogo === 'castelo' ? 2 : p.i));
    }
    ok('cinco visuais da muralha', certo, jogo + ' ' + raca);
  }
  ok('uma muralha por raça', modelos.size === Object.keys(C.RACAS).length);
}
{
  abre({ raca: 'anjo' });
  const p = eu(), j = J();
  p.ouro = p.madeira = 1000;
  const [x, z] = p.lugares[j.lugarPara(p, 'vigia')[0]];
  q({ t: 'cmd', k: 'vigia' });
  q({ t: 'clique', b: 0, x, z }, x, z);
  anda(12);
  const tropas = j.un.filter(u => u.p === p);
  ok('um Vigia por leva', tropas.length === 1 && tropas[0].D.k === 'vigia', tropas.length);
}
console.log('RUINS:', ruim); process.exit(ruim ? 1 : 0);
