// Confere o online: as salas (regras de quem pode o quê), o servidor pela rede e a ponte de cada jogo do lado do jogador.
//   node servidor/testa.js            sobe um servidor de teste numa porta livre
//   node servidor/testa.js https://…  usa um servidor que já está no ar (só a parte da rede)
const assert = require('node:assert/strict'), path = require('node:path'), { spawn } = require('node:child_process'), { Mesa, MARCA, limparNome, Regras } = require('./salas.js');
const dorme = ms => new Promise(r => setTimeout(r, ms)), ok = t => console.log('ok  ' + t); let base = process.argv[2];
const con = () => { const c = { l: [], enviar: d => { if (typeof d === 'string') c.l.push(JSON.parse(d)); else c.pac = d; }, fechar: () => { c.fechado = true; }, ult: t => c.l.findLast(m => m.t === t) }; return c; };
let hora = 0; const manda = (s, g, m) => s.receber(g, JSON.stringify(m), hora += 1000);
function salas() {
  assert.equal(limparNome('<img src=x>\u0000\u202e'), 'img src=x'); assert.equal(limparNome('  '), 'Peão'); assert.ok(limparNome('a'.repeat(99)).length <= 14);
  const m = new Mesa('pimpa', 'TESTE2'), a = con(), b = con(), A = m.entrar(a, { nome: 'Ana', raca: 'troll', classe: 'mago' }), B = m.entrar(b, { nome: 'Ana', raca: '__proto__' }); assert.equal(B.nome, 'Ana 2'); assert.equal(B.raca, 'orc');
  for (const q of [{ t: 'cfg', n: 8 }, { t: 'comecar' }, { t: 'jogo', jogo: 'castelo' }, { t: 'ordem', x: 1, z: 1 }, { t: 'pausa', v: true }]) assert.equal(manda(m, B, q), false); assert.equal(m.receber(B, '{', hora), false); assert.equal(m.receber(B, 'x'.repeat(3000), hora), false); ok('só quem criou a sala mexe nela');
  for (const [n, q] of [[2, 'x1'], [3, '2x2'], [9, '3x3'], [16, '4x4'], [99, '4x4'], [1, 'x1']]) { manda(m, A, { t: 'cfg', n }); assert.equal(m.sala.n, Math.max(2, Math.min(16, n))); assert.equal(m.sala.mapa, q); }
  manda(m, A, { t: 'cfg', times: true, dif: 2 }); assert.deepEqual(m.gente.map(g => g.time), [0, 1]); manda(m, B, { t: 'perfil', time: 0 }); manda(m, A, { t: 'cfg', lugares: [0, 2], bots: false }); assert.equal(manda(m, B, { t: 'perfil', time: 0 }), true); assert.equal(B.time, 0); assert.equal(a.ult('sala').pode, false, 'todos no mesmo time, sem computador'); manda(m, B, { t: 'pronto', v: true }); assert.equal(manda(m, A, { t: 'comecar' }), false); manda(m, A, { t: 'cfg', times: false }); assert.equal(a.ult('sala').pode, true); ok('times, mapa e quantidade');
  for (const jogo of ['constructor', '', null, 7]) assert.equal(manda(m, A, { t: 'jogo', jogo }), false); assert.equal(manda(m, A, { t: 'jogo', jogo: 'castelo' }), true); assert.equal(b.ult('sala').jogo, 'castelo'); assert.equal(m.gente.length, 2); assert.equal(A.raca, 'troll'); assert.equal(m.sala.dif, 2); assert.deepEqual(m.gente.map(g => g.lado), [0, 1]); assert.equal(B.pronto, false);
  assert.equal(manda(m, A, { t: 'jogo', jogo: 'elfos' }), true); assert.equal(a.ult('sala').pode, false, 'ainda não abre'); assert.equal(manda(m, A, { t: 'jogo', jogo: 'pimpa' }), true); assert.equal(A.raca, 'troll'); assert.equal(A.classe, 'mago'); ok('trocar de jogo não tira ninguém da sala');
  const g = Array.from({ length: 6 }, (_, i) => m.entrar(con(), { nome: 'P' + i })); assert.equal(manda(m, A, { t: 'jogo', jogo: 'castelo' }), false); assert.equal(a.ult('nao').q, 'cheia'); g.forEach(q => m.sair(q, q.con)); assert.equal(m.gente.length, 2);
  manda(m, B, { t: 'pronto', v: true }); manda(m, A, { t: 'longe', v: true }); assert.equal(manda(m, A, { t: 'comecar' }), false); manda(m, A, { t: 'longe', v: false }); assert.equal(manda(m, A, { t: 'comecar' }), true); assert.ok(b.ult('inicio')); const c = con(); assert.equal(m.entrar(c, { nome: 'C' }), null); assert.equal(c.ult('erro').q, 'andamento');
  m.sair(B, b); assert.equal(B.p.bot, true); const d = con(); assert.equal(m.entrar(d, { chave: B.chave }), B); assert.equal(B.p.bot, false); assert.ok(d.ult('inicio')); manda(m, B, { t: 'desistir' }); manda(m, A, { t: 'desistir' }); m.passo(); assert.equal(m.J, null); ok('pronto, queda, volta e desistência');
}
// uma pessoa de verdade: o WebSocket mais o motor do jogo, como o Godot faz
class Pessoa {
  constructor(codigo, nome, mais = {}) { this.l = []; this.fila = []; this.nome = nome; this.codigo = codigo; this.mais = mais; this.r = []; this.falta = 0; this.abriu = null; this.ligar(); }
  ligar() { const w = this.ws = new WebSocket(base.replace('http', 'ws') + '/api/sala/' + this.codigo); w.binaryType = 'arraybuffer'; w.onopen = () => this.manda({ t: 'entrar', marca: MARCA, nome: this.nome, chave: this.chave, ...this.mais }); w.onclose = () => { if (w === this.ws) this.fechou = true; }; w.onerror = () => { };
    w.onmessage = e => { if (typeof e.data !== 'string') { this.fila.push({ t: 'p', b: Buffer.from(e.data).toString('base64') }); return; } const m = JSON.parse(e.data); if (m.t === 'q' || m.t === 'nao') { this.fila.push(m); return; } this.l.push(m); if (m.t === 'voce') this.chave = m.chave; if (m.t === 'inicio') { this.fila = []; this.abrir(m); } }; }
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
  const velho = new Pessoa(await cria('pimpa'), 'Velho', { marca: 'antiga' }); await velho.espera(() => velho.ult('erro'), 'recusa'); assert.equal(velho.ult('erro').q, 'versao'); const nada = new Pessoa('AAAAAA', 'Nada'); await nada.espera(() => nada.ult('erro'), 'recusa'); assert.equal(nada.ult('erro').q, 'nao-existe'); ok('versão antiga e código errado são recusados');
  await Promise.all(['pimpa', 'castelo'].map(async jogo => {   // os dois ao mesmo tempo: também confere que uma sala não atrapalha a outra
    const cod = await cria(jogo), a = new Pessoa(cod, 'Ana', { raca: 'humano', classe: 'mago' }); await a.espera(() => a.ult('sala'), 'sala'); const b = new Pessoa(cod, 'Beto', { raca: 'orc', classe: 'arqueiro' }), c = new Pessoa(cod, 'Caio', { raca: 'elfo' }), T = [a, b, c]; await a.espera(() => a.ult('sala').lista.length === 3, 'três na sala');
    const relogio = setInterval(() => T.forEach(p => p.quadro()), 15); a.manda({ t: 'cfg', n: jogo === 'pimpa' ? 6 : 2 }); b.manda({ t: 'pronto', v: true }); c.manda({ t: 'pronto', v: true }); await a.espera(() => a.ult('sala').lista.every(q => q.pronto), 'prontos'); a.manda({ t: 'comecar' });
    for (const p of T) await p.espera(() => p.passos > 10, 'partida andando'); assert.equal(new Set(T.map(p => p.ult('inicio').meu)).size, 3); assert.equal(a.abriu.cores.length, jogo === 'pimpa' ? 6 : 6);
    if (jogo === 'castelo') { const votou = c.hud.vo; assert.ok(votou, 'Ana e Caio têm raças diferentes e votam'); for (const p of [a, c]) { p.pede({ t: 'cmd', k: 'voto:castelo:elfo' }); p.pede({ t: 'cmd', k: 'voto:torres:humano' }); } await a.espera(() => !a.hud.vo && !c.hud.vo, 'fim da votação'); a.pede({ t: 'cmd', k: 'wisp' }); await c.espera(() => a.hud.rec[2][1] !== '1' || a.hud.rec[1], 'wisp'); }
    else { const antes = a.u.length; a.pede({ t: 'cmd', k: 's-raca' }); a.pede({ t: 'clique', b: 2, x: 0, z: 0 }); assert.ok(antes > 0); await a.espera(() => a.u.some(u => u[7] === 1), 'tropa andando'); }
    a.manda({ t: 'pausa', v: true }); await b.espera(() => b.ult('pausa') && b.ult('pausa').v, 'pausa'); await dorme(300); const p0 = b.passos; await dorme(700); assert.equal(b.passos, p0); c.manda({ t: 'pausa', v: false }); await b.espera(() => b.passos > p0 + 5, 'volta da pausa');
    b.ws.close(); await a.espera(() => a.ult('sala').lista.find(q => q.nome === 'Beto').on === false, 'queda'); await dorme(1500); b.passos = 0; b.fechou = false; b.ligar(); await b.espera(() => b.l.filter(m => m.t === 'inicio').length === 2 && b.passos > 25, 'volta de quem caiu'); await dorme(6000);
    if (jogo === 'castelo') for (const p of T) assert.ok(!p.torto, p.nome + ' ficou com a conta diferente'); assert.ok(b.hud.mm.length && a.ob.length); T.forEach(p => p.manda({ t: 'desistir' })); await a.espera(() => a.ult('sala').jogando === false, 'volta à sala'); assert.equal(a.ult('sala').lista.length, 3); clearInterval(relogio); T.forEach(p => p.fim()); ok(jogo + ': três pessoas, pausa, queda e volta pela rede');
  }));
}
(async () => {
  let s = null; if (!base) { salas(); const porta = 18000 + Math.floor(Math.random() * 2000); base = 'http://127.0.0.1:' + porta; s = spawn(process.execPath, [path.join(__dirname, 'servidor.js')], { env: { ...process.env, PORT: porta }, stdio: ['ignore', 'pipe', 'inherit'] }); await new Promise(r => s.stdout.once('data', r)); }
  try { await rede(); } catch (e) { console.error(e); process.exitCode = 1; } if (s) s.kill(); process.exit();
})();
