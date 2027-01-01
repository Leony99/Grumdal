// O que as três pontes usam: faz o papel da tela para a lógica original das partidas e junta o que o Godot precisa desenhar.
// Cada pedido do Godot recebe uma resposta só, numa linha de JSON.
const P = module.exports = { req: {}, relogio: 0, fx: [], F: new Proxy({}, { get: (_, k) => k }) };
class El {
  constructor() { this.hidden = false; this.textContent = ''; this._h = ''; this.dataset = {}; this.filhos = {}; this.cls = new Set(); this.attr = {}; const v = this.vars = {}; this.style = { setProperty: (k, x) => { v[k] = x; } }; const c = this.cls; this.classList = { toggle: (k, s = !c.has(k)) => { s ? c.add(k) : c.delete(k); }, add: k => c.add(k), remove: k => c.delete(k), contains: k => c.has(k) }; }
  get innerHTML() { return this._h; } set innerHTML(v) { this._h = String(v); }
  querySelector(s) { return this.filhos[s] || (this.filhos[s] = new El()); }
  get firstChild() { return this.querySelector(':1'); } get parentNode() { return this.querySelector(':pai'); }
  setAttribute(k, v) { this.attr[k] = v; } focus() { }
}
let els = {}, fila = [];
P.$ = i => els[i] || (els[i] = new El());
P.limpa = () => { els = {}; fila = []; P.fx.length = 0; P.relogio = 0; for (const i of ['cartas', 'fim', 'pausa', 'caiu', 'balao', 'ficha', 'placar', 'guia']) P.$(i).hidden = true; };
P.performance = { now: () => P.relogio };
P.setTimeout = (f, ms) => fila.push([P.relogio + ms, f]);
P.passa = dt => { P.relogio += dt * 1000; for (let i = fila.length - 1; i >= 0; i--) if (fila[i][0] <= P.relogio) fila.splice(i, 1)[0][1](); };
const c2 = v => Math.round(v * 100) / 100, c3 = v => Math.round(v * 1000) / 1000; P.c2 = c2; P.c3 = c3;
P.som = (q, v = 1) => { if (v > .03) P.fx.push(['som', q, c2(v)]); };
P.msg = (t, c = '') => P.fx.push(['msg', t, c]);
P.flutua = (x, z, t, cor, y = 2) => P.fx.push(['flut', c2(x), c2(z), String(t), cor || '#ffd84a', y]);
P.mundo = () => ({ vista: { x: 0, z: 0, d: 34, vd: 34 }, F: P.F, po: (x, y, z, n, t) => { if (P.fx.length < 700) P.fx.push(['po', c2(x), c2(y), c2(z), n, t]); }, onda: (x, z, r, cor, dur = .5) => P.fx.push(['onda', c2(x), c2(z), c2(r), cor, dur]), marca: (x, z, cor, a) => P.fx.push(['marca', c2(x), c2(z), cor, a ? P.id(a) : 0, a ? c2(a.r + (a.tipo ? .5 : .25)) : .85]), raio: (a, b) => P.fx.push(['raio', c2(a[0]), c2(a[1]), c2(b[0]), c2(b[1])]), clarao: cor => P.fx.push(['clarao', cor]), predio() { }, tirar() { }, equipar() { }, castelo() { }, refazer() { } });
P.Rede = { ativa: false };
// online: P.sai junta o que vai para o servidor (o Godot envia) e m.net traz o que chegou dele
P.sai = [];
// jogos em que todas as telas calculam a mesma partida: a ordem da tela vai para o servidor, e volta dizendo em que passo vale
P.passos = (J, net) => {
  const vale = J.ordem; J.meu = net.meu; J.ordem = (i, o) => { P.sai.push(o); return true; }; let pos = 0, pediu = -1e9; const d = net.diario || [];
  while (J.passos < net.passo) { while (pos < d.length && d[pos][0] === J.passos) { vale(d[pos][1], d[pos][2]); pos++; } J.passo(); J.ev.length = 0; }   // quem volta refaz a partida até aqui
  const torta = () => { if (P.relogio - pediu > 11000) { pediu = P.relogio; P.sai.push({ t: 'repetir' }); } };   // a conta daqui ficou diferente: pede tudo de novo
  return l => { for (const m of l) { if (m.t !== 'q' || m.n < J.passos) continue; if (m.n > J.passos) { torta(); continue; } for (const [i, o] of m.o || []) vale(i, o); if (m.c !== undefined && m.c !== J.marca()) torta(); J.passo(); } };
}; P.toque = () => false; P.esc = String;
// número de cada coisa em cena
let prox = 1; const ids = new WeakMap(); P.id = o => { let i = ids.get(o); if (!i) ids.set(o, i = prox++); return i; };
P.cena = new Map(); P.nota = o => { const i = P.id(o); P.cena.set(i, o); return i; };
// modelos: o nome só viaja na primeira vez
let mods, novos; P.zera = () => { mods = new Map(); novos = []; P.cena.clear(); }; P.mod = (n, nv = 0) => { const k = nv ? n + '@' + nv : n; let i = mods.get(k); if (i === undefined) { mods.set(k, i = mods.size); novos.push(k); } return i; }; P.novos = () => novos.splice(0);
// o que está debaixo do mouse, já com a distância em pontos na tela
P.sob = (serve, max) => { let m = null, md = 1e9; for (const [i, d] of P.req.sob || []) { const o = P.cena.get(i); if (!o || !serve(o)) continue; const l = typeof max === 'function' ? max(o) : max; if (d < l && d < md) { md = d; m = o; } } return m; };
P.cartao = (...a) => JSON.stringify(a);
P.rico = s => String(s).replace(/<b>/g, '[b]').replace(/<\/b>/g, '[/b]').replace(/<[^>]*>/g, '');
P.balao = ex => { const h = $b.hidden ? '' : $b.innerHTML; if (!h) return null; const [t, k, x, l = [], r = ''] = JSON.parse(h); return [P.rico(t), k || '', P.rico(x), l.filter(Boolean).map(q => q.map(v => P.rico(String(v)))), P.rico(r), $b.deTela ? 1 : 0, JSON.parse(h)[5] || 0]; };
Object.defineProperty(globalThis, '$b', { get: () => P.$('balao'), configurable: true });
const preco = h => { const m = /^(.*?)\s*<u>\+?(.*?)<\/u>/.exec(h); return m ? [m[1], m[2]] : [P.rico(h), '']; }; P.preco = preco;
P.bt = (c, o = {}) => { const b = P.$('c-' + (c.id || c.k)), h = b.querySelector('small'), t = h.innerHTML || h.textContent, [a, m] = preco(t); return { id: c.id || c.k, t: c.t || '', n: c.nome, ic: c.ic, img: c.img, cor: c.cor, a, m, nv: b.querySelector('em').textContent, ok: b.cls.has('pode') ? 1 : 0, on: b.attr['aria-pressed'] ? 1 : 0, ...o }; };
P.ruido = (a, b, c) => { const v = Math.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453; return v - Math.floor(v); };
P.grade = (x0, z0, x1, z1, cel, f) => { const w = Math.round((x1 - x0) / cel), h = Math.round((z1 - z0) / cel); let t = ''; for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) t += f(x0 + (i + .5) * cel, z0 + (j + .5) * cel); return { x: x0, z: z0, cel, w, h, t }; };
