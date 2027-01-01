// A lógica da partida do Troll and Elves: a mesma do navegador (painel, ordens, avisos, balões), falando com o Godot pela ponte.js.
// Gerado por ferramentas/faz_ponte_elfos.py: para mudar, edite ferramentas/ponte_elfos.partes.js e rode o script.
const C = require('./elfos.js'), P = require('./ponte.js'), { $, som, msg, flutua, performance, setTimeout, Rede, toque, esc, cartao, c2, c3 } = P, { OBRAS, WISPS, TIPOS, ITENS, MAGIAS, MAPAS, L: LADO, MATA, ESTRADA, CLAREIRA, TOCA, ARVORE } = C, L = LADO;
const dec = (n, c = 0) => n.toLocaleString('pt-BR', { maximumFractionDigits: c }), fmt = n => n >= 1e6 ? dec(n / 1e6, 1) + ' mi' : n >= 1e4 ? dec(n / 1e3, n >= 1e5 ? 0 : 1) + 'k' : dec(Math.floor(n)), relogio = s => Math.floor(s / 60) + ':' + String(Math.floor(s) % 60).padStart(2, '0');
const icone = () => '', retrato = () => '';
let anda = null, J = null, M = null, eu = null, pausa = false, uiT = 0, seguir = true, placar = false, CMD = [], papel = '';
let plano = null, sel = null, selU = null, selW = null, tpTorre = 0, vender = 0, soltar = 0;
//@PAINEL
//@ALVO
//@CARTAS
//@DICAS
let alvoB = null;
function balao(el) { const b = $('balao'), h = explica(el.dataset.c, el.dataset.dica); b.hidden = !h; b.innerHTML = h; b.deTela = false; }
function espia() {
  const b = $('balao'); b.hidden = true; if (!P.req.r || plano || J.fim) return; const a = alvoEm(); if (!a || a.p === eu && !ehObra(a.k)) return;
  const de = a.p === eu ? 'Sua.' : `De ${esc(a.p.nome)}.`, vida = ['Vida', `${fmt(Math.ceil(a.hp))} de ${fmt(a.vida)}`];
  b.innerHTML = ehObra(a.k) ? cartao(nomeDe(a.k, a.nv, a.tp), '', de, [vida]) : a.k === 'wisp' || a.colhe !== undefined ? cartao(WISPS[a.nv - 1].nome, '', de, [vida]) : cartao(esc(a.p.nome), '', { troll: 'O Troll.', elfo: 'Um Elfo.', hiena: 'Hiena do Troll.', fada: 'Fada dos Elfos.' }[a.k], a.k === 'fada' ? [] : [vida, a.p.st.dano && ['Dano', fmt(a.p.st.dano)]]);
  b.hidden = false; b.deTela = true;
}
//@HUD
const topo = [], barra = (i, nome, valor, f, cor) => { topo[i] = [`${nome}  ${valor}`, c2(Math.max(0, Math.min(1, f))), cor, i ? 'd:outra' : 'd:vida']; };
//@HUD2
const ficha = () => { };
const PAPEL = { elfo: 'Elfo', troll: 'Troll', hiena: 'Hiena', fada: 'Fada' };
const tabela = () => ({ cab: ['Jogador', 'Lado', 'Ouro ganho', 'Pegou'], l: J.js.map(p => ({ cor: p.cor, eu: p === eu ? 1 : 0, fora: (p.papel === 'elfo' || p.papel === 'troll') && !p.vidas ? 1 : 0, c: [p.nome, PAPEL[p.papel] + (p.papel === 'troll' ? `, ${p.vidas} ${p.vidas === 1 ? 'vida' : 'vidas'}` : p.papel === 'elfo' && !p.vidas ? ', pego' : ''), J.fim || p.lado === eu.lado ? fmt(p.eraElfo || p.papel === 'elfo' ? p.ganhoTotal : p.ganho) : '?', String(p.abates || '')] })) });
//@AVISO
//@LEMBRA
//@CANTO
const emCima = (b, g, f) => Math.max(Math.abs(b.x - g.x), Math.abs(b.z - g.z)) < b.n * L / 2 + f;
function alvoEm() {
  const m = P.sob(o => o.cds && !o.morto && J.ve(eu.lado, o), o => o.k === 'troll' ? 54 : 34); if (m && m !== eu.u) return m;
  if (eu.lado === 'troll') { const w = P.sob(o => o.sai !== undefined && o.colhe && J.ve('troll', o), 24); if (w) return w; }
  const g = M.chao(); if (!g) return m; const v = b => J.ve(eu.lado, b); return J.obras.find(b => v(b) && emCima(b, g, .1)) || J.obras.find(b => v(b) && emCima(b, { x: g.x, z: g.z + M.vista.vd * .03 }, -.1)) || m;
}
const wispEm = () => P.sob(o => eu.wisps.includes(o), 24);
//@ARVORE
//@EVENTOS

/* ---- o que o Godot desenha ---- */
const DT = C.DT, F = P.F, prende = v => Math.max(0, Math.min(1, v)), n3 = P.ruido;
const VIVO = { floresta: [['#2f7a34', '#37873a', '#409441', '#4aa04a'], ['#a87a45', '#b4864e', '#c09258', '#cb9f64'], ['#58ab3c', '#64b844', '#71c44d', '#80cf59'], ['#8a5f3c', '#956845', '#a0724d', '#ab7d57']], neve: [['#b4cbd9', '#c1d5e1', '#cedfe9', '#dbe8f0'], ['#87827c', '#938e88', '#9f9a94', '#aba6a0'], ['#d6e6ee', '#e0edf3', '#eaf4f8', '#f5fbfd'], ['#7d6a5a', '#887463', '#937e6c', '#9e8976']], outono: [['#8a7a2e', '#978636', '#a4923f', '#b09e49'], ['#94653a', '#a07043', '#ac7b4d', '#b88758'], ['#b9a83f', '#c5b448', '#d0c053', '#dbcb60'], ['#80502e', '#8b5936', '#96633f', '#a16d48']], pantano: [['#3a5a30', '#436537', '#4d703f', '#577b48'], ['#7a6a45', '#85754e', '#908058', '#9b8b63'], ['#6b9440', '#76a048', '#82ac52', '#8eb75d'], ['#5f4c34', '#69553c', '#735f45', '#7d694e']] };
const BARRANCO = { floresta: ['#75624a', '#816d53', '#8d785d', '#998468'], neve: ['#76838f', '#828f9b', '#8e9ba7', '#9ba7b2'], outono: ['#76553c', '#826045', '#8e6b4f', '#9a765a'], pantano: ['#4f4b3a', '#5a5644', '#65614e', '#706c58'] }, CEU = { floresta: '#2f6b4a', neve: '#6f8fa6', outono: '#7a5238', pantano: '#33503f' };
const COPAS = { floresta: ['lt_floresta1', 'lt_floresta2', 'lt_floresta3'], neve: ['lt_neve1', 'lt_neve2'], outono: ['lt_outono1', 'lt_outono2', 'lt_outono3'], pantano: ['lt_pantano1', 'lt_pantano2'] };
const COR_WISP = ['#c8f7ff', '#8ff0a0', '#8fd6ff', '#ffe27a', '#ffc23a', '#ff9ad8', '#c78bff', '#ffffff'], CASA = { casa: ['elfo_lar', 4.19], salao: ['elfo_sede', 4.75], bosque: ['elfo_bosque', 4.1], mina: ['elfo_garimpo', 4.4], oficina: ['te_oficina', 3.6], lab: ['te_lab', 3], poco: ['elfo_poco', 4.7], muro: ['te_muro', 2.56], visao: ['te_visao', 1.56] }, TORRES = [4, 6, 8, 10], LARG_T = { 7: 3.25, 9: 3.75 };
// o modelo, o visual (1 a 5) e o tamanho de cada construção
const modelo = (k, nv, tp = 0) => { if (k === 'torre') { const t = tp < 4 ? TORRES[tp] : tp; return ['te_torre' + t, tp < 4 ? nv < 4 ? 1 : nv < 7 ? 2 : 3 : nv < 14 ? 4 : 5, OBRAS.torre.tam * L * .49 / (LARG_T[t] || 2.56)]; } const [m, h] = CASA[k]; return [m, Math.max(1, Math.min(5, Math.ceil(nv * 5 / OBRAS[k].nv.length))), OBRAS[k].tam * L * .49 / h]; }, foto = (k, nv, tp) => modelo(k, nv, tp).slice(0, 2).join('@');
let cores = [], cor = p => 0, hora = 0;
const perto = (x, z) => { const v = M.vista; return Math.abs(x - v.x) < v.vd * 1.5 + 8 && Math.abs(z - v.z) < v.vd * .95 + 10; };
const tipo = (x, z) => { const m = J.M, i = Math.floor(x / L), j = Math.floor(z / L); return i < 0 || j < 0 || i >= m.W || j >= m.H ? MATA : m.toca.casas.some(c => i >= c.i && i < c.i + 3 && j >= c.j && j < c.j + 3) ? TOCA : m.t[j * m.W + i]; };
const viraMuro = b => { let m = null, md = 1e9; for (const c of J.M.clareiras) { const d = Math.hypot((c.muro[0] + 1) * L - b.x, (c.muro[1] + 1) * L - b.z); if (d < md) { md = d; m = c; } } if (m && md < 5) return [Math.PI, 0, -Math.PI / 2, Math.PI / 2][m.lado];
  const i = Math.round(b.x / L), j = Math.round(b.z / L), ate = (a, c) => { let n = 1; while (n < 9 && tipo((i + a * n) * L, (j + c * n) * L) !== MATA) n++; return n; }; return ate(1, 0) + ate(-1, 0) <= ate(0, 1) + ate(0, -1) ? 0 : Math.PI / 2; };
// neblina: o que o lado vê agora e o que já viu. O Troll só conhece as ruas e a toca; os Elfos conhecem a mata
let alvo, visto, agora = new Set(), olhou = -9, nevVelha = '';
function olhar() {
  if (J.t - olhou < .25 && J.t >= olhou) return null; olhou = J.t; const { W, H, toca } = J.M; alvo.fill(0);
  const ve = (x, z, r, voa, corpo) => { const n = Math.ceil(r / L), a = Math.floor(x / L), b = Math.floor(z / L); for (let j = Math.max(0, b - n); j <= Math.min(H - 1, b + n); j++) for (let i = Math.max(0, a - n); i <= Math.min(W - 1, a + n); i++) { const u = (i + .5) * L - x, w = (j + .5) * L - z; if (u * u + w * w < r * r && !alvo[j * W + i] && (voa || (corpo ? J.enxerga(corpo, { x: (i + .5) * L, z: (j + .5) * L }) : J.limpo(x, z, (i + .5) * L, (j + .5) * L)))) alvo[j * W + i] = 1; } };
  for (const p of J.js) if (p.lado === eu.lado && p.u && !p.u.morto) ve(p.u.x, p.u.z, J.alcanceDe(p.u), p.u.voa, p.u);
  if (eu.lado === 'elfo') for (const b of J.obras) b.k === 'visao' && !b.obra ? ve(b.x, b.z, C.VE_OLHO + J.nivel(b).olho, true) : ve(b.x, b.z, J.olhoDe(b)); else ve(toca.x, toca.z, 14, true);
  if (J.fim) { alvo.fill(1); visto.fill(1); } let t = ''; for (let i = 0; i < alvo.length; i++) { if (alvo[i]) visto[i] = 1; t += alvo[i] ? 2 : visto[i]; }
  if (eu.lado === 'troll') { agora.clear(); for (const b of J.obras) if (J.ve('troll', b)) agora.add(b); } if (t === nevVelha) return null; nevVelha = t; return { w: W, h: H, cel: L, t };
}
const vis = new WeakMap(), FEITIO = { troll: ['brigao', 1.72, 4.2, 2.2, 1.5], elfo: ['druida', 1.15, 2.9, 1.2, .8], hiena: ['hiena', 1.05, 2.1, 1.2, .8], fada: ['fada', 1.25, 2.6, 1.2, .8] };
function gente(vivo) {
  const l = [], meu = eu.lado;
  for (const p of J.js) {
    const u = p.u; if (!u) continue; const ve = J.fim || p.lado === meu || J.ve(meu, u) || u.morto && vis.get(u); vis.set(u, ve); const { x, z } = u; if (!ve || p !== eu && !perto(x, z) || u.morto > 2.4) continue;
    const [m, s, alto, larg, raio] = FEITIO[p.papel], voa = u.voa, y = voa ? 1.7 + Math.sin(hora * 2 + p.i) * .2 : 0; let pose = 0, f = 0;
    if (u.morto) { pose = 3; f = c2(u.morto); } else if (u.anda) pose = 1; else if (p.lado === 'troll' && u.alvo && u.cd > 0) { const q = 1 - u.cd / C.TROLL.cad; pose = 2; f = prende(q < .4 ? q / .4 * .47 : .47 + (q - .4) / .6 * .53); } else if (u.conserta) { pose = 2; f = (hora * 1.1 + p.i * .3) % 1; }
    l.push([P.nota(u), P.mod(m), c2(x), c2(y), c2(z), c2(Math.atan2(u.dx, u.dz)), c2(s * (u.canal ? 1 + Math.sin(hora * 30) * .03 : 1)), pose, c3(f), cor(p), !u.morto && !voa ? c3(u.hp / u.vida) : -1, alto, larg, p.lado === meu ? p === eu ? 0 : 3 : 1, u.some > 0 ? 3 : !u.morto && J.t - u.ult < .12 ? 1 : 0, 0, raio]);
    if (!vivo || u.morto) continue; const q = Math.random(), po = M.po; if (u.preso > 0 && J.t > C.TROLL.solta) { if (q < .35) M.onda(x, z, raio * 1.15, '#8fd05a', .35); po(x, .5, z, 1, F.folha); }
    if (u.some > 0 && q < DT * 6) po(x, .8, z, 1, F.nevoa); if (u.furia > 0 && q < DT * 16) po(x, 2, z, 1, F.fogo); if (u.lento > 0 && q < DT * 10) po(x, .6, z, 1, F.gelo); if (u.veneno > 0 && q > 1 - DT * 12) po(x, 2.2, z, 1, F.veneno); if (u.mudo > 0 && q < DT * 10) po(x, 3, z, 1, F.brilho); if (u.canal && q < DT * 30) po(x, .3, z, 1, F.veneno); if (voa && q < DT * 8) po(x, y, z, 1, F.brilho);
  }
  for (const p of J.js) for (const w of p.wisps) { if (meu !== 'elfo' && !J.fim && !J.ve('troll', w)) continue; const [x, y, z, k] = M.ondeWisp(w); if (!perto(x, z)) continue; const f = w.hp < w.vida ? c3(w.hp / w.vida) : -1; l.push([P.nota(w), P.mod('wisp'), c2(x), c2(y), c2(z), c2((hora * 1.6 + w.id) % 6.283), c2(.8 + w.nv * .035), 0, 0, w0 + w.nv - 1, f, .9, .8, meu === 'elfo' ? 0 : 1, 0, 0, .4]); if (vivo) { const s = Math.random(); if (s < DT * 1.5) M.po(x, y, z, 1, F.brilho); else if (k === 1 && s < DT * 3) { const [a, b] = M.arvore(w.i, w.j); M.po(a + (x - a) * .5, 1.2, b + (z - b) * .5, 2, F.lasca); } } }
  return l;
}
let w0 = 0;
function obras(vivo) {
  const l = [], meu = eu.lado, tc = J.M.toca, corT = cores.indexOf(C.COR_TROLL[0]);
  tc.casas.forEach((q, i) => l.push([-1 - i, P.mod('troll_' + ({ casa: 'quartel', cabana: 'cabana', fogueira: 'fogueira', torre: 'torre' }[q.k] || 'cabana'), 2), c2(q.x), 0, c2(q.z), c3(Math.atan2(tc.x - q.x, tc.z - q.z)), .56, 1, 1, corT, -1, 0, 0, 0, 0, 0]));
  for (const b of J.obras) {
    if (!(meu === 'elfo' || J.fim || agora.has(b))) continue; const [m, v, s] = modelo(b.k, b.nv, b.tp), fere = b.hp < b.vida - .5, veio = b.k === 'mina' && b.nv && !b.obra && meu === 'elfo', e = b.obra > 0 ? .3 + .7 * (1 - Math.min(1, b.obra / (b.k === 'muro' ? .8 : 2))) : b.k === 'mina' && !b.nv ? .45 : 1;
    l.push([P.nota(b), P.mod(m, v), c2(b.x), 0, c2(b.z), b.k === 'muro' ? c3(viraMuro(b)) : 0, c3(s), c2(e), 1, cor(b.p), fere ? c2(b.hp / b.vida) : veio ? c2(b.tem / OBRAS.mina.nv[b.nv - 1].tem) : -1, b.k === 'torre' || b.n === 3 ? 4.8 : 3.4, b.n === 3 ? 2.4 : 1.8, fere ? meu === 'elfo' ? 0 : 1 : 2, b.duro > 0 ? 2 : J.t - b.ult < .18 ? 1 : 0, b === sel ? c2(b.n * .95 + .4) : 0]);
    if (vivo && perto(b.x, b.z)) { const q = Math.random(); if (b.obra > 0 && q < DT * 8) M.po(b.x, .3, b.z, 1, F.poeira); if (b.hp < b.vida * .4 && q < DT * 5) M.po(b.x, 1.6, b.z, 1, F.fumaca); if (b.serve && b.serve.hp < b.serve.vida && q > 1 - DT * 5) M.po(b.serve.x, 1.8, b.serve.z, 1, F.cura); }
  }
  return l;
}
function tiros(vivo) {
  const l = []; for (const f of J.voo) { const q = C.TIPOS[f.q].tiro; if (q === 'raio' || f.k > 1) continue; const k = Math.max(0, f.k), x = f.x + (f.v.x - f.x) * k, z = f.z + (f.v.z - f.z) * k; if (!perto(x, z)) continue;
    if (q === 'flecha' || q === 'espinho') { const y = 2.9 - 1.2 * k; l.push([P.id(f), 'flecha', c2(x), c2(y), c2(z), '#ffffff', c2(q === 'flecha' ? 1.3 + f.nv * .05 : .8 + f.nv * .04)]); if (vivo && f.nv > 6 && Math.random() < DT * 14) M.po(x, y, z, 1, F.folha); }
    else { const y = 2.2 - .6 * k + Math.sin(k * Math.PI) * 1.6; l.push([P.id(f), q === 'pedra' ? 'pedra' : 'magia', c2(x), c2(y), c2(z), { pedra: '#8a8c90', gelo: '#8fdcff', veneno: '#8fe83a', acido: '#ffb13d' }[q], c2(.8 + f.nv * .06)]); if (vivo && q !== 'pedra' && Math.random() < DT * 16) M.po(x, y, z, 1, q === 'gelo' ? F.gelo : q === 'acido' ? F.faisca : F.veneno); } }
  return l;
}
function mm() {
  lembrar(); const l = [], casa = (b, c, borda = '') => l.push([c2(b.x), c2(b.z), b.n * 2 + 1, c, 1, borda]); for (const b of lembra.values()) casa(b, b.cor);
  for (const b of J.obras) { const faro = b.faro > J.t && eu.lado === 'troll'; if (J.fim || J.ve(eu.lado, b)) casa(b, b.p.cor, faro ? '#fff27a' : ''); else if (faro) l.push([c2(b.x), c2(b.z), 11, '#fff27a', 1, '#5a3a00']); }
  for (const p of [...J.js].sort((a, b) => (a === eu) - (b === eu))) { const u = p.u; if (u.morto || !(J.fim || J.ve(eu.lado, u))) continue; if (J.exposto(p)) l.push([c2(u.x), c2(u.z), 14, '#fff27a', 2, '']); l.push([c2(u.x), c2(u.z), p === eu ? 10 : u.k === 'troll' ? 10 : 7, p === eu ? '#ffffff' : p.lado === 'troll' ? '#ff5a45' : p.cor, p === eu || u.k === 'troll' ? 2 : 0, '']); } return l;
}
// o quadriculado: só um pedaço em volta da câmera, refeito quando ela anda ou algo muda
let livCache = ['', null];
function quadros() {
  const m = J.M, q = 8, w = 80, h = 56, x = Math.round((M.vista.x / L - w / 2) / q) * q, z = Math.round((M.vista.z / L - h / 2) / q) * q, c = [x, z, J.versao].join(); if (livCache[0] === c) return livCache[1];
  let t = ''; for (let j = z; j < z + h; j++) for (let i = x; i < x + w; i++) t += i < 0 || j < 0 || i >= m.W || j >= m.H || m.t[j * m.W + i] === MATA ? 0 : J.quadroLivre(i, j) ? 1 : 2; livCache = [c, { x, z, w, h, cel: L, t }]; return livCache[1];
}
function guiaMapa() {
  const m = [], g = M.chao(), ob = ehObra(plano), anel = (x, z, r, c, f = .5) => m.push([c2(x), c2(z), c2(r), c, f, 0, .97]);
  if (eu.lado === 'troll' && papel === 'troll' && !eu.u.morto && !J.fim) { const u = eu.u, d = b => (b.x - u.x) ** 2 + (b.z - u.z) ** 2; for (const b of J.perigo(u, u.x, u.z, 7).torres.sort((a, b) => d(a) - d(b)).slice(0, 3)) { const r = C.alcDe(b.nv, b.tp); anel(b.x, b.z, r, '#ff4a30', d(b) < r * r ? .8 : .4); } }
  if (sel && sel.k === 'torre' && !ob) anel(sel.x, sel.z, C.alcDe(Math.max(1, sel.nv), sel.tp), '#fff0b0'); if (selW) { const [x, , z] = M.ondeWisp(selW); m.push([Math.round(x * 5) / 5, Math.round(z * 5) / 5, .9, '#ffd23a', .9, 0, .75]); const a = g && arvoreEm(g); if (a) { const [i, j] = M.arvore(a.i, a.j); m.push([c2(i), c2(j), 1.1, '#7dff6a', .9, 0, .8]); } }
  if (papel === 'elfo' && (plano === 'muro' || !minhas('muro').length && J.t < 120)) for (const c of J.M.clareiras) { const [i, j] = c.muro; if (perto(i * L, j * L) && !J.obras.some(b => b.i < i + 2 && b.i + b.n > i && b.j < j + 2 && b.j + b.n > j)) m.push([c2((i + 1) * L), c2((j + 1) * L), 1.5, '#ffd84a', .45, 1, 0]); }
  if (plano && !ob && g && plano !== 'cacar') { const D = MAGIAS[papel][plano]; if (D) { if (D.alc) anel(Math.round(eu.u.x * 5) / 5, Math.round(eu.u.z * 5) / 5, D.alc, '#bfe8ff', .35); if (D.raio) m.push([c2(g.x), c2(g.z), D.raio, '#9dff8a', .6, 0, .9]); } }
  if (!ob) return m.length ? { marcas: m } : null; const r = { marcas: m, livres: quadros(), ok: 1 }; if (!g) return r;
  const c = canto(g), x = c2((c.i + c.n / 2) * L), z = c2((c.j + c.n / 2) * L), [mod, v, s] = modelo(plano, 1, plano === 'torre' ? tpTorre : 0); if (plano === 'torre') anel(x, z, C.alcDe(1, tpTorre), '#fff0b0');
  return Object.assign(r, { alvo: [c.i, c.j, c.i + c.n, c.j + c.n], ok: J.cabe(plano, c.i, c.j) ? 1 : 0, mod: P.mod(mod, v), x, z, rot: plano === 'muro' ? c3(viraMuro({ x, z })) : 0, esc: c3(s) });
}
// a ficha do que está escolhido, com os botões dela
const botao = (id, t, q, custo, ruim, on) => { const [a, m] = P.preco(custo); return { id, t, a, m, nv: '', ok: ruim || J.fim ? 0 : 1, on: on ? 1 : 0, ...q }; };
function dadosFicha() {
  const b = sel; if (!(b || selW || plano === 'torre') || J.fim || papel === 'troll' || papel === 'hiena') return null; const certo = performance.now() < vender;
  if (plano === 'torre') { const q = TIPOS[tpTorre], n = OBRAS.torre.nv[0]; return { t: q.nome, x: `${q.texto} Clique perto da entrada. No nível ${C.RAMO}, vira ${C.ramosDe(tpTorre).map(i => TIPOS[i].nome).join(' ou ')}.`, l: [], larg: 82, bt: TIPOS.filter(t => t.de === undefined).map((t, i) => botao('t' + (i + 1), String(i + 1), { img: foto('torre', 1, i) }, curto(n.ouro, n.madeira), porqueTipo(i), i === tpTorre)) }; }
  if (escolhendo(b)) return { t: 'Mina de Ouro sem nível', x: 'Escolha o nível, pago em madeira, para ela começar a dar ouro. Ele não muda depois.', l: [], larg: 82, col: 4, bt: OBRAS.mina.nv.map((q, i) => ({ ...botao('m' + (i + 1), String(i + 1), { img: foto('mina', i + 1) }, curto(q.ouro, q.madeira), porqueMina(i + 1)), nv: String(i + 1) })) };
  if (selW) { const w = WISPS[selW.nv - 1]; return { t: w.nome, x: `${selW.colhe ? 'Colhe' : 'Voando para a árvore. Vai colher'} [b]${dec(w.colhe, 1)}[/b] de madeira por segundo. Clique numa árvore para mudar o lugar dele.`, l: [], larg: 150, bt: [botao('vender', 'Del', { ic: 'moeda', cor: '#ff9a6b' }, certo ? 'Vender mesmo?' : '+' + fmt(Math.floor(w.ouro * C.VENDA)))] }; }
  const n = J.custoNivel(b), meu = b.p === eu, ramos = meu ? J.ramos(b) : [], p = meu ? porqueB(b) : '', bt = [], bosque = meu && b.k === 'bosque';
  const l = [['Vida', `${fmt(Math.ceil(b.hp))} de ${fmt(b.vida)}`], ...dados(b.k, J.nivel(b), b.tp).filter(Boolean).slice(1).filter(([x]) => x !== 'Veio')]; if (b.k === 'mina') l.push(['Resta', fmt(Math.max(0, Math.ceil(b.tem))) + ' de ouro']); if (!meu) l.push(['De', b.p.nome]);
  if (meu) { if (OBRAS[b.k].nv.length > 1 && !OBRAS[b.k].direto && !ramos.length) bt.push(botao('evoluir', 'G', { ic: 'estrela', cor: '#ffd84a' }, n ? curto(n.ouro, n.madeira) : 'máximo', p)); ramos.forEach((t, i) => bt.push(botao('r' + t, String(i + 1), { img: foto('torre', C.RAMO, t) }, curto(n.ouro, n.madeira), p))); bt.push(botao('vender', 'Del', { ic: 'moeda', cor: '#ff9a6b' }, certo ? bosque ? 'Mesmo?' : 'Vender mesmo?' : '+' + fmt(b.gasto * C.VENDA))); } else if (papel === 'elfo') bt.push(botao('consertar', '', { ic: 'martelo', cor: '#9dff8a' }, 'Consertar'));
  if (bosque && eu.wisps.length) { const w = J.wispFraco(eu); bt.push(botao('fraco', '', { ic: 'wisp', cor: '#ff9a6b' }, performance.now() < soltar ? 'Mesmo?' : w ? '+' + fmt(Math.floor(WISPS[w.nv - 1].ouro * C.VENDA)) : 'apanhando', !w)); } if (bosque && !b.obra) WISPS.forEach((w, i) => bt.push({ ...botao('w' + (i + 1), String(i + 1), { ic: 'wisp', cor: COR_WISP[i] }, curto(w.ouro, 0), porqueWisp(i + 1)), nv: String(i + 1) }));
  return { t: nomeDe(b.k, b.nv, b.tp), x: ramos.length ? 'Escolha em qual das duas ela vira:' : '', l, larg: bosque ? 78 : 118, col: bosque ? 4 : 0, bt };
}
const COR_IC = { wisp: '#2f9ac8', lenha: '#5a8a2c', moeda: '#d09010', lamina: '#b0483a', luva: '#d09010', amuleto: '#c03a50', colar: '#2f9ac8', escudo: '#4a78b0', botas: '#8a5f3c', raiz: '#5a8a2c', casca: '#8a7a5a', salto: '#3a8a3a', clarao: '#d09010', vento: '#4a90b0', faro: '#b0483a', volta: '#7a5ab0', furia: '#c0402a', bote: '#b0483a', brisa: '#2f9ac8', reparo: '#3a8a3a', cacar: '#b0483a' };
const GRUPO = { obras: 'Construções', itens: 'Itens da toca', mad: 'Madeira', magias: 'Magias' };
function painelHud() {
  $('placar').hidden = true; hud(); const tp = /<small>(.*?)<\/small>(.*)/.exec($('t-tempo').innerHTML), txt = i => $(i).textContent, ca = !$('cartas').hidden, so = [];
  const gr = ['obras', 'itens', 'mad', 'magias'].map(g => ({ id: g, nome: GRUPO[g], sub: { obras: txt('h-obras'), itens: txt('h-itens'), mad: txt('h-mad') }[g] || '', bt: CMD.filter(c => c.g === g).map(c => { const nvs = c.g === 'obras' ? minhas(c.k).map(b => b.nv) : []; return P.bt(c, c.g === 'obras' ? { img: foto(c.k, Math.max(1, ...nvs), c.k === 'torre' ? tpTorre : 0) } : { ic: c.ic || c.k, cor: COR_IC[c.ic || c.k] || '#d09010', ...(c.k === 'mad' && { nv: c.nome }), ...(c.k === 'cacar' && { a: 'andar' }) }); }) })).filter(g => g.bt.length);
  if (!J.fim) { if (!seguir) so.push({ id: 'seguir', t: '', ic: 'alvo', cor: '#8fd6ff', a: 'Espaço', m: '', nv: '', ok: 1 }); if (papel === 'elfo' && !$('c-reforcar').hidden) { const b = $('c-reforcar'), [a, m] = P.preco(b.querySelector('small').innerHTML); so.push({ id: 'reforcar', t: 'F', ic: 'muralha', cor: '#c9b48a', a, m, nv: '', ok: b.cls.has('pode') ? 1 : 0 }); } }
  const g = $('guia'), rec = [['ouro', txt('t-ouro'), txt('t-renda'), 'd:ouro']]; if (papel === 'elfo') rec.push(['madeira', txt('t-mad'), txt('t-rendam'), 'd:madeira']);
  return { rec, tempo: tp ? [tp[2], tp[1]] : ['', ''], ba_topo: topo, gr, so, fi: dadosFicha(), gu: ca ? [`Escolha em [b]${Math.max(0, Math.ceil(eu.escolher - J.t))} s[/b], ou o jogo escolhe por você.`, 0] : g.hidden ? null : [P.rico(g.innerHTML), g.cls.has('perigo') ? 1 : 0],
    ca: ca ? { t: 'Você foi pego. Volte como…', dp: 0, l: [{ n: 'Hiena', r: 'ajuda o Troll · tecla 1', cor: C.COR_TROLL[0], x: 'Rápida, mas frágil. Morde junto com o Troll e, se cair, volta.', ic: 'bote' }, { n: 'Fada', r: 'ajuda os Elfos · tecla 2', cor: '#5fd8a0', x: 'Voa, atrasa o Troll e conserta construções.', ic: 'estrela' }] } : null,
    ba: P.balao(), pl: placar ? tabela() : null, mm: mm(), fim: $('fim').hidden ? null : { t: $('f-tit').textContent, x: $('f-txt').textContent, tab: tabela() } };
}
function plantar() {   // árvores, paredões, pedras e o tronco mais perto de cada quadro
  const m = J.M, { W, H } = m, Y = m.altura, n = n3, itens = [], G = W + 14, plantada = new Map(), tema = m.D.tema, copas = COPAS[tema], bota = (k, x, z, s, a, y = 0) => itens.push([k, c2(x), c2(Y(x, z) + y), c2(z), c2(a % 6.283), c2(s)]);
  const queda = (i, j) => { if (i < 0 || j < 0 || i >= W || j >= H) return 0; const q = j * (W + 1) + i, a = m.alto, l = [a[q], a[q + 1], a[q + W + 1], a[q + W + 2]]; return Math.max(...l) - Math.min(...l); }, toca = (x, z) => m.toca.casas.some(q => Math.abs(q.x - x) < 3 && Math.abs(q.z - z) < 3);
  const cabe = (i, j, x, z) => { for (let b = -2; b <= 2; b++) for (let a = -2; a <= 2; a++) { const q = plantada.get((j + b) * G + i + a); if (q && (q[0] - x) ** 2 + (q[1] - z) ** 2 < 4.4) return false; } return true; };
  for (const { i, j } of m.arvores) { const x = (i + .5) * L, z = (j + .5) * L; plantada.set(j * G + i, [x, z]); bota('te_arvore', x, z, .85 + n(i, 3, j) * .15, i * 5 + j); }
  for (let j = -6; j < H + 6; j++) for (let i = -6; i < W + 6; i++) { if (tipo((i + .5) * L, (j + .5) * L) !== MATA) continue; const q = (j + 9) * 997 + i, x = (i + .5 + (n(q, 1, 1) - .5) * .5) * L, z = (j + .5 + (n(q, 2, 1) - .5) * .5) * L; if (queda(i, j) > 1.05) { if (n(q, 8, 3) > .45) bota('lt_paredao', x, z, .3 + n(q, 3, 8) * .14, q * 1.7, -.3); continue; } if (toca(x, z) || !cabe(i, j, x, z)) continue; plantada.set(j * G + i, [x, z]); const dentro = [[-1, 0], [1, 0], [0, -1], [0, 1]].every(([a, b]) => tipo(x + a * L, z + b * L) === MATA); bota(copas[Math.floor(n(q, 7, 7) * copas.length)], x, z, (dentro ? 1 : .74) + n(q, 4, 4) * (dentro ? .55 : .22), q); }
  for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const q = j * W + i, k = m.t[q], x = (i + .2 + n(q, 1, 9) * .6) * L, z = (j + .2 + n(q, 2, 9) * .6) * L; if (k === ESTRADA && n(q, 5, 2) > .97) bota('lt_pedra', x, z, .28 + n(q, 6, 2) * .25, q); else if (k === CLAREIRA && n(q, 5, 4) > .9) bota(n(q, 6, 4) > .75 && tema !== 'neve' ? 'lt_flor' : 'lt_tufo', x, z, .4 + n(q, 7, 4) * .3, q); }
  M.arvore = (i, j) => { let r = null, md = 1e9; const x = (i + .5) * L, z = (j + .5) * L; for (let b = -2; b <= 2; b++) for (let a = -2; a <= 2; a++) { const q = plantada.get((j + b) * G + i + a), d = q ? (q[0] - x) ** 2 + (q[1] - z) ** 2 : 1e9; if (d < md) { md = d; r = q; } } return r || [x, z]; }; return itens;
}
function abrir(o) {
  J = C.novo(o.net || { mapa: o.mapa, elfos: o.elfos, trolls: o.trolls, dif: o.dif, bots: true, jogadores: [{ nome: o.nome, lado: o.lado ? 'troll' : 'elfo' }], semente: o.semente }); anda = o.net ? P.passos(J, o.net) : null; eu = J.js[J.meu]; const m = J.M, { W, H, LX, LZ } = m, tema = m.D.tema;
  M = P.mundo(); M.vista = { x: eu.u.x, z: eu.u.z, d: 39, vd: 39 }; M.chao = () => P.req.r ? { x: P.req.r[0], z: P.req.r[1] } : null; const raio = M.raio; M.raio = (a, b) => raio([a.x, a.z], [b.x, b.z]); M.neblina = (i, j) => i < 0 || j < 0 || i >= W || j >= H ? 0 : alvo[j * W + i];
  M.ondeWisp = w => { const [x, z] = M.arvore(w.i, w.j), k = prende((J.t - w.sai) / Math.max(.1, w.chega - w.sai)), a = hora * 1.4 + w.id * 2.4; return [w.dx + (x + Math.sin(a) * 1.15 - w.dx) * k, 1.7 + Math.sin(a * 1.7) * .3 + (1 - k) * 1.6, w.dz + (z + Math.cos(a) * 1.15 - w.dz) * k, k]; };
  alvo = new Uint8Array(W * H); visto = new Uint8Array(W * H).fill(eu.lado === 'elfo' ? 1 : 0); if (eu.lado === 'troll') for (let i = 0; i < visto.length; i++) if (m.t[i] === ESTRADA || m.t[i] === TOCA) visto[i] = 1;
  agora = new Set(); olhou = -9; nevVelha = ''; hora = 0; pausa = false; seguir = true; plano = sel = selU = selW = null; tpTorre = 0; vender = soltar = 0; ultAtaque = -99; escolheu = false; placar = false; alvoB = null; ultObra = ultGuia = ''; ultSegue = -2; livCache = ['', null]; uiT = 0; topo.length = 0; lembraDe = null;
  cores = [...J.js.map(p => p.cor), ...C.COR_TROLL, ...C.CORES, '#9dffd0', ...COR_WISP]; w0 = cores.length - 8; cor = p => { const i = cores.indexOf(p.cor); return i < 0 ? p.i : i; };
  papel = ''; montarPainel(); if (J.fim) acabou(); else if (!o.net?.passo) msg(eu.lado === 'troll' ? 'Você é o Troll. Pegue todos os Elfos antes do amanhecer.' : 'Você é um Elfo. Esconda-se antes que o Troll seja solto.', 'bom');
  const cel = W * H > 15000 ? .8 : .4, B = 8, terra = (x, z) => { const t = tipo(x + (n3(Math.floor(x * 1.6), 1, Math.floor(z * 1.6)) - .5) * .9, z + (n3(Math.floor(z * 1.6), 2, Math.floor(x * 1.6)) - .5) * .9); return t === ARVORE ? CLAREIRA : t; }, itens = plantar(), nev = olhar();
  return { dt: DT, cores, meu: eu.i, mapa: { chao: P.grade(-B, -B, LX + B, LZ + B, cel, terra), tons: VIVO[tema], barranco: BARRANCO[tema], ceu: CEU[tema], itens, vista: [c2(eu.u.x), c2(eu.u.z), 39, 20, 56], lim: [6, 6, LX - 6, LZ - 2], mini: [0, 0, LX, LZ], alto: { w: W + 1, h: H + 1, cel: L, v: Array.from(m.alto, c2) } }, hud: painelHud(), nev, segue: segueQuem(), ob: obras(false), u: gente(false), p: [] };
}
let ultObra = '', ultGuia = '', ultSegue = -2;
const segueQuem = () => ultSegue = seguir && eu.u ? P.nota(eu.u) : -1;
function tecla(m) {
  const k = m.k; if (k === ' ') { seguir = true; return; } if (k === 'S') return ordena({ t: 'parar' }); if (k === 'Delete') return comando('vender'); if (!$('cartas').hidden && (k === '1' || k === '2')) return escolherPapel(k === '1' ? 'hiena' : 'fada');
  if (/^\d$/.test(k)) { if (papel !== 'elfo') return; const n = +k || 10; if (!plano && escolhendo(sel)) comando('m' + n); else if (!plano && sel && sel.p === eu && J.ramos(sel)[n - 1] !== undefined) comando('r' + J.ramos(sel)[n - 1]); else if (plano === 'torre') { if (TIPOS[n - 1] && TIPOS[n - 1].de === undefined) comando('t' + n); } else if (sel && sel.k === 'bosque' && sel.p === eu) { if (WISPS[n - 1]) comando('w' + n); } return; }
  const c = CMD.find(c => c.t === k), q = c ? c.id : { F: 'reforcar', G: 'evoluir' }[k]; if (q) comando(q);
}
function atender(m) {
  if (m.v) { M.vista.x = m.v[0]; M.vista.z = m.v[1]; M.vista.vd = m.v[2]; } if (m.solta) seguir = false; if (m.sobre !== undefined) alvoB = m.sobre ? { dataset: { [m.sobre[0] === 'c' ? 'c' : 'dica']: m.sobre.slice(2) } } : null; const r = { t: m.t };
  switch (m.t) {
    case 'q': { P.passa(m.dt); hora += m.dt; if (anda) anda(m.net || []); else for (let i = 0; i < m.n; i++) J.passo(); const n = olhar(); if (n) r.nev = n; eventos(); uiT += m.dt; r.u = gente(true); r.p = tiros(true); if (uiT > .15) { uiT = 0; r.hud = painelHud(); } const s = obras(true), h = JSON.stringify(s); if (h !== ultObra) { ultObra = h; r.ob = s; } break; }
    case 'cmd': comando(m.k); break; case 'carta': if (m.i >= 0) escolherPapel(m.i ? 'fada' : 'hiena'); break;
    case 'clique': if (m.b === 2) { if (m.mini) { if (!J.fim) ir({ x: m.x, z: m.z }); } else if (plano) plano = null; else agir(); } else clicou(0, 0, false, m.shift); break;
    case 'tecla': if (m.k === 'L') r.menu = 1; else tecla(m); break; case 'esc': if (!cancela()) r.menu = 1; break; case 'placar': placar = !!m.liga; break; case 'pausa': pausa = !!m.liga; break;
  }
  if (m.t !== 'q') r.hud = painelHud(); { const g = guiaMapa(), h = JSON.stringify(g); if (h !== ultGuia) { ultGuia = h; r.guia = g; } } { const a = ultSegue, b = segueQuem(); if (a !== b) r.segue = b; } r.cur = plano ? 'mira' : ''; return r;
}
module.exports = { abrir, pedido: atender, get J() { return J; }, get eu() { return eu; }, get plano() { return plano; }, get sel() { return sel; } };
