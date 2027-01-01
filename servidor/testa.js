// Confere o online: as salas (regras de quem pode o quê), o servidor pela rede e a ponte de cada jogo do lado do jogador.
//   node servidor/testa.js            sobe um servidor de teste numa porta livre
//   node servidor/testa.js https://…  usa um servidor que já está no ar (só a parte da rede)
const assert = require('node:assert/strict'), path = require('node:path'), { spawn } = require('node:child_process'), { Mesa, MARCA, limparNome, Regras } = require('./salas.js');
const dorme = ms => new Promise(r => setTimeout(r, ms)), ok = t => console.log('ok  ' + t); let base = process.argv[2];
const con = () => { const c = { l: [], enviar: d => { if (typeof d === 'string') c.l.push(JSON.parse(d)); else c.pac = d; }, fechar: () => { c.fechado = true; }, ult: t => c.l.findLast(m => m.t === t) }; return c; };
let hora = 0; const manda = (s, g, m) => s.receber(g, JSON.stringify(m), hora += 1000);
function salas() {
  assert.equal(limparNome('<img src=x>\u0000\u202e'), 'img src=x'); assert.equal(limparNome('  '), 'Peão'); assert.ok(limparNome('a'.repeat(99)).length <= 14);
  const sala = new Mesa('elfos', 'TESTE4'), dono = sala.entrar(con(), { nome: 'Dono' });
  manda(sala, dono, { t: 'cfg', bots: false });
  assert.equal(sala.sala.pode(), false);
  const amigo = sala.entrar(con(), { nome: 'Amigo' });
  for (const g of [dono, amigo]) manda(sala, g, { t: 'perfil', lado: 'elfo' });
  assert.equal(sala.sala.pode(), true, 'o lado só se decide depois do Começar');
  manda(sala, amigo, { t: 'perfil', lado: 'sorte' });
  manda(sala, amigo, { t: 'pronto', v: true });
  assert.ok(manda(sala, dono, { t: 'comecar' }));
  assert.ok(sala.sala.selecao);
  assert.equal(manda(sala, dono, { t: 'cfg', bots: true }), false);
  manda(sala, dono, { t: 'confirmar' });
  assert.ok(!sala.J);
  assert.equal(manda(sala, dono, { t: 'perfil', lado: 'troll' }), false);
  manda(sala, amigo, { t: 'confirmar' });
  assert.deepEqual(sala.sala.J.js.map(p => p.papel), ['elfo', 'troll']);
  ok('Troll and Elves sem computador, sorteio e lados completos');
  // pedidos de cada um → quantos Trolls saem, e de que pedidos. Repete para conferir que o sorteio não escolhe sempre a mesma pessoa
  const sorteia = (pedidos, cfg = {}) => {
    const S = new Mesa('elfos', 'TESTE5'), G = pedidos.map((_, i) => S.entrar(con(), { nome: 'P' + i })); manda(S, G[0], { t: 'cfg', ...cfg }); G.forEach((g, i) => manda(S, g, { t: 'perfil', lado: pedidos[i] }));
    const vezes = pedidos.map(() => 0); let trolls = 0;
    for (let k = 0; k < 40; k++) { S.sala.comecar(k + 1); trolls = S.sala.J.js.filter(p => p.lado === 'troll').length; assert.ok(G.every(g => g.p), 'todo mundo joga'); assert.ok(S.sala.J.js.some(p => p.lado === 'elfo')); G.forEach((g, i) => { if (g.p.lado === 'troll') vezes[i]++; assert.equal(g.lado, pedidos[i], 'o pedido continua valendo na próxima'); }); S.sala.encerrar(); }
    return { vezes, trolls };
  };
  let q = sorteia(['elfo', 'troll', 'troll', 'troll', 'sorte']); assert.equal(q.trolls, 1); assert.ok(q.vezes.slice(1, 4).every(v => v > 0)); assert.equal(q.vezes[0] + q.vezes[4], 0); assert.equal(q.vezes[1] + q.vezes[2] + q.vezes[3], 40);
  q = sorteia(['troll', 'troll', 'troll', 'elfo'], { trolls: 2 }); assert.equal(q.trolls, 2); assert.equal(q.vezes[0] + q.vezes[1] + q.vezes[2], 80); assert.ok(q.vezes.slice(0, 3).every(v => v > 0 && v < 40));
  q = sorteia(['troll', 'troll'], { bots: false }); assert.ok(q.vezes[0] > 0 && q.vezes[1] > 0 && q.vezes[0] + q.vezes[1] === 40);
  q = sorteia(['elfo', 'elfo', 'elfo'], { bots: false }); assert.equal(q.trolls, 1); assert.ok(q.vezes.every(v => v > 0));
  q = sorteia(['elfo', 'sorte', 'elfo'], { bots: false }); assert.deepEqual(q.vezes, [0, 40, 0]);
  q = sorteia(['elfo', 'elfo']); assert.deepEqual(q.vezes, [0, 0]); assert.equal(q.trolls, 1);
  q = sorteia(Array(12).fill('elfo'), { mapa: 'atenas' }); assert.equal(q.trolls, 1); assert.equal(q.vezes.reduce((x, y) => x + y), 40);
  ok('Troll sorteado entre quem marcou, com e sem computador');
  const m = new Mesa('pimpa', 'TESTE2'), a = con(), b = con(), A = m.entrar(a, { nome: 'Ana', raca: 'troll', classe: 'mago' }), B = m.entrar(b, { nome: 'Ana', raca: '__proto__' }); assert.equal(B.nome, 'Ana 2'); assert.equal(B.raca, 'orc');
  for (const q of [{ t: 'cfg', n: 8 }, { t: 'comecar' }, { t: 'jogo', jogo: 'castelo' }, { t: 'ordem', x: 1, z: 1 }, { t: 'pausa', v: true }]) assert.equal(manda(m, B, q), false); assert.equal(m.receber(B, '{', hora), false); assert.equal(m.receber(B, 'x'.repeat(3000), hora), false); ok('só quem criou a sala mexe nela');
  for (const [n, q] of [[2, '2x2'], [3, '2x2'], [9, '3x3'], [16, '4x4'], [99, '4x4'], [1, '4x4']]) { manda(m, A, { t: 'cfg', n }); assert.equal(m.sala.n, Math.max(2, Math.min(16, n))); assert.equal(m.sala.mapa, q); }
  for (const [mapa, q, n] of [['3x3', '3x3', 9], ['x1', 'x1', 2], ['__proto__', 'x1', 2], ['2x2', '2x2', 4]]) { manda(m, A, { t: 'cfg', mapa }); assert.equal(m.sala.mapa, q); assert.equal(m.sala.n, n); }
  manda(m, A, { t: 'cfg', times: true }); manda(m, A, { t: 'cfg', mapa: 'x1' }); assert.equal(m.sala.mapa, '2x2', 'os times não cabem'); manda(m, A, { t: 'cfg', mapa: '4x4' }); assert.equal(m.sala.mapa, '4x4'); assert.equal(m.sala.n, 4); manda(m, A, { t: 'cfg', times: false }); manda(m, A, { t: 'cfg', n: 2 }); ok('mapa do Pimp My Peon')
  {
    const { SalaPimpa, Regras: { Equipes } } = require('./salas');
    const s = new SalaPimpa();
    const cfg = m => { s.configurar(m); s.ajustar(); };
    cfg({ unificado: true, tamanho: 3 }); cfg({ lugares: [0, 2] }); cfg({ cria: true });
    assert.deepEqual(s.equipes, [2, 3, 3]);
    cfg({ botTime: 1, completa: false }); cfg({ tamanho: 4 });
    assert.deepEqual(Equipes.escalar(s), [0, 0, 0, 0, 2, 2, 2, 2]);
    s.gente = [{ time: 1 }, { time: 1 }]; cfg({ tamanho: 1 });
    assert.deepEqual(s.equipes, [4, 4, 4], 'preserva quem já está no time');
    cfg({ tira: 0 }); assert.deepEqual(Equipes.escalar(s), [0, 0, 1, 1, 1, 1]);
    cfg({ botTime: 0, completa: true }); assert.equal(Equipes.escalar(s).length, 8);
    cfg({ unificado: false, tamanho: 6 }); assert.deepEqual(s.equipes, [6, 6]);
    cfg({ tamanho: 9 }); assert.deepEqual(s.equipes, [6, 6]);
    ok('tamanho geral, ajustes individuais e bots por time');
  }
  manda(m, A, { t: 'cfg', times: true, dif: 2 }); assert.deepEqual(m.gente.map(g => g.time), [0, 1]); manda(m, B, { t: 'perfil', time: 0 }); manda(m, A, { t: 'cfg', lugares: [0, 2], bots: false }); assert.equal(manda(m, B, { t: 'perfil', time: 0 }), true); assert.equal(B.time, 0); assert.equal(a.ult('sala').pode, false, 'todos no mesmo time, sem computador'); manda(m, B, { t: 'pronto', v: true }); assert.equal(manda(m, A, { t: 'comecar' }), false); manda(m, A, { t: 'cfg', times: false }); assert.equal(a.ult('sala').pode, true); ok('times, mapa e quantidade');
  for (const jogo of ['constructor', '', null, 7]) assert.equal(manda(m, A, { t: 'jogo', jogo }), false); assert.equal(manda(m, A, { t: 'jogo', jogo: 'castelo' }), true); assert.equal(b.ult('sala').jogo, 'castelo'); assert.equal(m.gente.length, 2); assert.equal(A.raca, 'troll'); assert.equal(m.sala.dif, 2); assert.deepEqual(m.gente.map(g => g.lado), [0, 1]); assert.equal(B.pronto, false);
  assert.equal(manda(m, A, { t: 'jogo', jogo: 'elfos' }), true); assert.equal(a.ult('sala').pode, true, 'Troll and Elves disponível'); assert.equal(manda(m, A, { t: 'jogo', jogo: 'pimpa' }), true); assert.equal(A.raca, 'troll'); assert.equal(A.classe, 'mago'); ok('trocar de jogo não tira ninguém da sala');
  const g = Array.from({ length: 6 }, (_, i) => m.entrar(con(), { nome: 'P' + i })); assert.equal(manda(m, A, { t: 'jogo', jogo: 'castelo' }), false); assert.equal(a.ult('nao').q, 'cheia'); g.forEach(q => m.sair(q, q.con)); assert.equal(m.gente.length, 2);
  manda(m, B, { t: 'pronto', v: true }); manda(m, A, { t: 'longe', v: true }); assert.equal(manda(m, A, { t: 'comecar' }), false); manda(m, A, { t: 'longe', v: false }); assert.equal(manda(m, A, { t: 'comecar' }), true); m.sala.concluirSelecao(); assert.ok(b.ult('inicio')); const c = con(); assert.equal(m.entrar(c, { nome: 'C' }), null); assert.equal(c.ult('erro').q, 'andamento');
  const z = new Mesa('castelo', 'TESTE3'), z1 = z.entrar(con(), { nome: 'Ana' }), z2 = z.entrar(con(), { nome: 'Beto', chave: z1.chave, nova: true }); assert.notEqual(z1, z2); assert.equal(z.gente.length, 2); z.sair(z1, z1.con); assert.equal(z.entrar(con(), { chave: z1.chave, nova: true }).chave === z1.chave, z.gente.includes(z1)); ok('duas janelas no mesmo computador são duas pessoas');
  m.sair(B, b); assert.equal(B.p.bot, true); const d = con(); assert.equal(m.entrar(d, { chave: B.chave }), B); assert.equal(B.p.bot, false); assert.ok(d.ult('inicio')); manda(m, B, { t: 'desistir' }); manda(m, A, { t: 'desistir' }); m.passo(); assert.equal(m.J, null); ok('pronto, queda, volta e desistência');
}
// uma pessoa de verdade: o WebSocket mais o motor do jogo, como o Godot faz
class Pessoa {
  constructor(codigo, nome, mais = {}) { this.l = []; this.fila = []; this.nome = nome; this.codigo = codigo; this.mais = mais; this.r = []; this.falta = 0; this.abriu = null; this.ligar(); }
  ligar() { const w = this.ws = new WebSocket(base.replace('http', 'ws') + '/api/sala/' + this.codigo); w.binaryType = 'arraybuffer'; w.onopen = () => this.manda({ t: 'entrar', marca: MARCA, nome: this.nome, chave: this.chave, ...this.mais }); w.onclose = e => { if (w === this.ws) { this.fechou = true; this.motivo = e.code + e.reason; } }; w.onerror = () => { };
    w.onmessage = e => { if (typeof e.data !== 'string') { this.fila.push({ t: 'p', b: Buffer.from(e.data).toString('base64') }); return; } const m = JSON.parse(e.data); if (m.t === 'q' || m.t === 'nao') { if (m.o) (this.ordens ||= []).push(...m.o); this.fila.push(m); return; } this.l.push(m); if (m.t === 'voce') this.chave = m.chave; if (m.t === 'inicio') { this.fila = []; this.abrir(m); } }; }
  ult(t) { return this.l.findLast(m => m.t === t); } manda(m) { this.ws.send(JSON.stringify(m)); }
  abrir(net) { if (this.motor) this.motor.kill(); this.abriu = null; this.falta = 0; const p = this.motor = spawn(process.execPath, [path.join(__dirname, '../regras/motor.js')]); let b = Buffer.alloc(0); this.r = []; p.stderr.on('data', d => console.error(String(d)));
    p.stdout.on('data', d => { b = Buffer.concat([b, d]); while (b.length > 8) { const n = +b.subarray(0, 8); if (b.length < 8 + n) break; const r = JSON.parse(b.subarray(8, 8 + n)); b = b.subarray(8 + n); this.falta--; if (r.t === 'erro') throw new Error(r.erro); if (r.t === 'abriu') this.abriu = r; if (r.hud) this.hud = r.hud; if (r.u) this.u = r.u; if (r.ob) this.ob = r.ob; for (const q of r.sai || []) { if (q.t === 'repetir') this.torto = (this.torto || 0) + 1; this.manda(q); } this.r.push(r.t); } });
    this.pede({ t: 'abrir', jogo: this.ult('sala').jogo, net }); }
  pede(m) { this.falta++; this.motor.stdin.write(JSON.stringify(m) + '\n'); }
  quadro() { if (this.abriu && this.falta < 2 && this.fila.length) { this.passos = (this.passos || 0) + this.fila.length; this.pede({ t: 'q', dt: this.abriu.dt, n: 1, net: this.fila.splice(0), v: [0, 0, 60], sobre: '', r: null, sob: [] }); } }
  async espera(f, q) { for (let i = 0; i < 300; i++) { if (f()) return; await dorme(40); } throw new Error(`${this.nome}: não chegou ${q}; último: ${JSON.stringify(this.l.at(-1)).slice(0, 300)}`); }
  fim() { this.ws.close(); if (this.motor) this.motor.kill(); }
}
async function rede() {
  const cria = async j => { const r = await fetch(base + '/api/sala?jogo=' + j, { method: 'POST' }); assert.equal(r.status, 200); return (await r.json()).codigo; };
  assert.equal((await fetch(base + '/api/sala', { method: 'POST', headers: { origin: 'https://outro.site' } })).status, 403); assert.equal((await fetch(base + '/api/outra')).status, 404);
  const velho = new Pessoa(await cria('pimpa'), 'Velho', { marca: 'antiga' }); await velho.espera(() => velho.ult('erro'), 'recusa'); assert.equal(velho.ult('erro').q, 'versao'); const nada = new Pessoa('AAAAAA', 'Nada'); await nada.espera(() => nada.ult('erro'), 'recusa'); assert.equal(nada.ult('erro').q, 'nao-existe'); await nada.espera(() => nada.fechou && velho.fechou, 'fecho'); assert.deepEqual([velho.motivo, nada.motivo], ['4000versao', '4000nao-existe']); ok('versão antiga e código errado são recusados');
  await Promise.all(['pimpa', 'castelo', 'elfos'].map(async jogo => {   // os três ao mesmo tempo: também confere que uma sala não atrapalha a outra
    const cod = await cria(jogo), a = new Pessoa(cod, 'Ana', { raca: 'humano', classe: 'mago' }); await a.espera(() => a.ult('sala'), 'sala'); const b = new Pessoa(cod, 'Beto', { raca: 'orc', classe: 'bombardeiro' }); await b.espera(() => b.ult('sala'), 'sala'); const c = new Pessoa(cod, 'Caio', { raca: 'elfo' }), T = [a, b, c]; await a.espera(() => a.ult('sala').lista.length === 3, 'três na sala');
    if (jogo === 'elfos') {
      a.manda({ t: 'cfg', vel: 3 }); a.manda({ t: 'cfg', vel: 4 }); await b.espera(() => b.ult('sala').vel === 4, 'velocidade');
      a.manda({ t: 'perfil', lado: 'elfo' }); b.manda({ t: 'perfil', lado: 'troll' });
      await a.espera(() => a.ult('sala').lista[1].lado === 'troll', 'escolha do Troll');
    }
    if (jogo === 'pimpa') {
      a.manda({ t: 'cfg', unificado: true, mapa: 'x1', tamanho: 4 });
      await a.espera(() => a.ult('sala').n === 8, 'quatro lugares por time');
      a.manda({ t: 'cfg', tamanho: 3 });
      await b.espera(() => b.ult('sala').equipes.join() === '3,3', 'tamanho para todos');
      a.manda({ t: 'cfg', lugares: [0, 2] });
      await b.espera(() => b.ult('sala').equipes.join() === '2,3', 'ajuste de um só time');
      a.manda({ t: 'cfg', tamanho: 3 });
      await a.espera(() => a.ult('sala').unificado && a.ult('sala').n === 6, 'seis jogadores em duas bases');
    }
    const relogio = setInterval(() => T.forEach(p => p.quadro()), 15); a.manda({ t: 'cfg', dif: 3, n: jogo === 'pimpa' ? 6 : jogo === 'castelo' ? 3 : 2 }); b.manda({ t: 'pronto', v: true }); c.manda({ t: 'pronto', v: true }); await a.espera(() => a.ult('sala').lista.every(q => q.pronto), 'prontos'); a.manda({ t: 'comecar' });
    await a.espera(() => a.ult('sala').escolha > 0, 'escolha');
    for (const pessoa of [a,b,c]) pessoa.manda({ t: 'confirmar' });
    for (const p of T) await p.espera(() => p.passos > 10, 'partida andando'); assert.equal(new Set(T.map(p => p.ult('inicio').meu)).size, 3); if (jogo !== 'elfos') assert.equal(a.abriu.cores.length, jogo === 'castelo' ? 8 : 6);
    for (const p of T) assert.equal(p.ult('inicio').dif, 3); if (jogo === 'elfos') for (const p of T) assert.equal(p.ult('inicio').vel, 4);
    if (jogo === 'pimpa') for (const p of T) {
      const cfg = p.ult('inicio');
      assert.equal(cfg.jogadores[b.ult('inicio').meu].classe, 'bombardeiro');
      assert(cfg.unificado); assert.equal(cfg.mapa, 'x1'); assert.equal(new Set(cfg.times).size, 2);
    }
    if (jogo === 'castelo') {
      assert.ok(c.hud.vo, 'Ana e Caio têm raças diferentes e votam');
      for (const p of T) for (const q of ['castelo', 'torres']) p.pede({ t: 'cmd', k: 'voto:' + q + ':' + p.mais.raca });
      await a.espera(() => T.every(p => !p.hud.vo), 'fim da votação');
      for (const [p,k] of [[a,'recruta'],[b,'bruto']]) {
        p.pede({ t: 'cmd', k }); p.pede({ t: 'cmd', k });
        await c.espera(() => c.ordens?.some(([i,o]) => i === p.ult('inicio').meu && o.t === 'constroi' && o.k === k), 'construção de ' + k + ' no 3x3');
      }
      ok('3x3 aceita construções humanas de ambos os lados');
    }
    else if (jogo === 'elfos') {
      assert.ok(a.abriu.nev && b.abriu.nev && a.abriu.nev.t !== b.abriu.nev.t);
      const [x,z] = a.abriu.mapa.vista;
      a.pede({ t: 'clique', b: 2, r: [x + 8, z + 8], sob: [] });
      await a.espera(() => a.u.some(u => u[0] === a.abriu.segue && u[7] === 1), 'Elfo andando');
    }
    else { const antes = a.u.length; a.pede({ t: 'cmd', k: 's-raca' }); a.pede({ t: 'clique', b: 2, x: 0, z: 0 }); assert.ok(antes > 0); await a.espera(() => a.u.some(u => u[7] === 1), 'tropa andando'); }
    a.manda({ t: 'pausa', v: true }); await b.espera(() => b.ult('pausa') && b.ult('pausa').v, 'pausa'); await dorme(300); const p0 = b.passos; await dorme(700); assert.equal(b.passos, p0); c.manda({ t: 'pausa', v: false }); await b.espera(() => b.passos > p0 + 5, 'volta da pausa');
    b.ws.close(); await a.espera(() => a.ult('sala').lista.find(q => q.nome === 'Beto').on === false, 'queda'); await dorme(1500); b.passos = 0; b.fechou = false; b.ligar(); await b.espera(() => b.l.filter(m => m.t === 'inicio').length === 2 && b.passos > 25, 'volta de quem caiu'); await dorme(6000);
    if (jogo !== 'pimpa') for (const p of T) assert.ok(!p.torto, p.nome + ' ficou com a conta diferente'); assert.ok(b.hud.mm.length && a.ob.length); T.forEach(p => p.manda({ t: 'desistir' })); await a.espera(() => a.ult('sala').jogando === false, 'volta à sala'); assert.equal(a.ult('sala').lista.length, 3); clearInterval(relogio); T.forEach(p => p.fim()); ok(jogo + ': três pessoas, pausa, queda e volta pela rede');
  }));
}
(async () => {
  let s = null; if (!base) { salas(); const porta = 18000 + Math.floor(Math.random() * 2000); base = 'http://127.0.0.1:' + porta; s = spawn(process.execPath, [path.join(__dirname, 'servidor.js')], { env: { ...process.env, PORT: porta }, stdio: ['ignore', 'pipe', 'inherit'] }); await new Promise(r => s.stdout.once('data', r)); }
  try { await rede(); } catch (e) { console.error(e); process.exitCode = 1; } if (s) s.kill(); process.exit();
})();
