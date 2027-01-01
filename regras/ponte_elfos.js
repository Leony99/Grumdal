// A lógica da partida do Troll and Elves (painel, loja, ordens, avisos, balões), falando com o Godot pela ponte.js.
const C = require('./elfos.js'), P = require('./ponte.js'), { $, som, msg, flutua, performance, setTimeout, Rede, esc, cartao, c2, c3 } = P, { OBRAS, WISPS, TRABALHADORES, ITENS, LOJAS, MAGIAS, LB, U, L, MATA, ESTRADA, CLAREIRA, TOCA, ARVORE, VEDADO, ALC, tamDe, poderes } = C, dadosDe = (k, n) => C.dadosDe(k, n, J.V);
const dec = (n, c = 0) => n.toLocaleString('pt-BR', { maximumFractionDigits: c }), fmt = n => n >= 999999.5 ? dec(n / 1e6, 1) + ' mi' : n >= 1e4 ? dec(n / 1e3, n >= 1e5 ? 0 : 1) + 'k' : dec(Math.floor(n)), relogio = s => Math.floor(s / 60) + ':' + String(Math.floor(s) % 60).padStart(2, '0');
let anda = null, J = null, M = null, eu = null, pausa = false, uiT = 0, seguir = true, placar = false, CMD = [], papel = '';
// plano: o que o próximo clique no mapa faz. sel: a construção ou o trabalhador escolhido; selW: o wisp; selS: o espaço da bolsa
let plano = null, sel = null, selW = null, selS = null, minaNv = 1, vender = 0, aba = null, naLoja = false;
const ICM = { raiz: 'raiz', silencio: 'mudo', glifo: 'casca', salto: 'salto', onda: 'brisa', revela: 'olho', sumir: 'silhueta', teleporte: 'volta', pressa: 'bota', atordoa: 'estrela', esconde: 'silhueta', rouba: 'moeda' }, COR_IC = { wisp: '#2f9ac8', lenha: '#5a8a2c', moeda: '#d09010', raiz: '#5a8a2c', mudo: '#7a5ab0', casca: '#8a7a5a', salto: '#3a8a3a', brisa: '#2f9ac8', olho: '#d09010', silhueta: '#4a90b0', volta: '#7a5ab0', bota: '#8a5f3c', estrela: '#d09010', cacar: '#b0483a', martelo: '#8a7a5a', casa: '#b0783a', sacola: '#d09010' };
// o item que representa cada loja na aba
const ABA = { armas: 'dmg_9', armaduras: 'armor_7', vida: 'hp_7', cura: 'hp_reg_9', ritmo: 'atk_spd_7' }, NL = Object.keys(LOJAS);
// os botões mudam quando o Elfo cai e volta como Lobo ou Anjo
function montarPainel() {
  papel = eu.papel; const poe = (g, l) => l.map(c => ({ g, id: c.k, ...c })), CURTO = { muro: 'Muralha', natureza: 'Natureza', guilda: 'Guilda', lab: 'Lab', mina: 'Mina' };
  const obras = papel === 'elfo' ? poe('obras', ['muro', 'casa', 'torre', 'mercador', 'natureza', 'mina', 'guilda', 'lab', 'bandeira'].map((k, i) => ({ k, t: 'QWERTYUIO'[i], nome: CURTO[k] || OBRAS[k].nome }))) : [], troll = eu.lado === 'troll', elfo = papel === 'elfo';
  const mad = elfo ? [...[[10, 'N'], [200, ''], [-10, 'B'], [-200, '']].map(([q, t]) => ({ id: 'mad' + q, k: 'mad', q, t, ic: q > 0 ? 'lenha' : 'moeda' })), { k: 'trab', t: 'K', ic: 'martelo' }] : troll ? [...(papel === 'troll' ? [{ k: 'cabana', t: 'H', ic: 'casa' }] : []), { k: 'loja', t: 'B', ic: 'sacola' }, ...[1, 8, -1, -8].map(q => ({ id: 'mad' + q, k: 'mad', q, t: '', ic: q > 0 ? 'lenha' : 'moeda' }))] : [];
  const mag = [...Object.keys(MAGIAS[papel]).map((k, i) => ({ k, t: 'ZXCV'[i] || 'P', ic: ICM[k], nome: MAGIAS[papel][k].nome })), ...(troll ? [{ k: 'cacar', t: 'A', ic: 'cacar' }] : [])];
  CMD = [...obras, ...poe('mad', mad), ...poe('magias', mag)]; plano = sel = selW = selS = aba = null;
}
const nega = t => { som('nao'); msg(t, 'ruim'); }, ordena = o => J.ordem(J.meu, o), minhas = k => eu.obras.filter(b => b.k === k), vivoEu = () => eu.u && !eu.u.morto, marcaWisps = () => [...eu.wisps, ...eu.dourados];
const falta = (o, m = 0) => eu.ouro < o ? `Faltam ${fmt(Math.ceil(o - eu.ouro))} de ouro.` : eu.madeira < m ? `Faltam ${fmt(Math.ceil(m - eu.madeira))} de madeira.` : '', nomeB = b => J.nivel(b).n, pedido = n => { const f = J.pede(eu, n); return f ? `Precisa de ${f[2] > 1 ? f[2] + ' × ' : ''}${f[3]}.` : ''; };
const porqueVia = (b, v) => { const n = OBRAS[b.k].nv[v - 1]; return !n ? 'Já está no nível máximo.' : b.obra ? 'Ainda está em obra.' : b.sobe ? 'Já está evoluindo.' : pedido(n) || falta(n.ouro, n.madeira); };
const unica = k => k === 'casa' && minhas(k)[0], viaDe = b => J.vias(b)[0];
function porque(k) {
  if (!vivoEu()) return 'Você caiu.'; const b = unica(k); if (b) { const v = viaDe(b); return v ? porqueVia(b, v[0]) : 'Já está no nível máximo.'; } if (k === 'mina') return porqueMina(minaNv); const n = OBRAS[k].nv[0], q = J.porqueErguer(eu, k);
  return q === 'max' ? `O limite é ${OBRAS[k].max}.${OBRAS[k].nv.length > 1 ? ' Clique numa delas para evoluir.' : ''}` : q === 'espera' ? `Espere ${Math.ceil(60 - J.t + eu.semBandeira)} s para pôr outra.` : pedido(n) || falta(n.ouro, n.madeira);
}
const porqueMina = nv => { const n = OBRAS.mina.nv[nv - 1]; return !J.natureza(eu) ? 'Precisa da Mãe Natureza.' : !eu.dourados.length ? 'Precisa de um Wisp Dourado, da Mãe Natureza.' : !J.minaLivre(eu, nv) ? `O limite é ${n.max} ${n.max > 1 ? 'deste nível' : 'dessa'}.` : falta(0, n.madeira); };
const porqueWisp = nv => { const q = J.semWisp(eu, nv); return q === 'arvore' ? 'A Mãe Natureza ainda está em obra.' : q === 'cheio' ? 'O limite é 15 wisps.' : q === 'tarde' ? 'Depois de 40 minutos, só os do nível 7 em diante.' : falta(WISPS[nv - 1].ouro); }, porqueDourado = () => { const q = J.semDourado(eu); return q === 'arvore' ? 'A Mãe Natureza ainda está em obra.' : q ? 'O limite é 15, contando as minas.' : falta(0, C.DOURADO.madeira); };
const porqueTreinar = nv => { const q = J.porqueTreinar(eu, nv), n = TRABALHADORES[nv - 1]; return q === 'tem' ? 'Você já tem um. Evolua ou dispense o seu.' : q === 'treina' ? 'Já está treinando um.' : q === 'guilda' ? 'Precisa da Guilda dos Trabalhadores.' : pedido(n) || falta(n.ouro, n.madeira); }, proxTrab = () => eu.trab && TRABALHADORES[eu.trab.nv], porqueTrab = () => { const n = proxTrab(); return n ? pedido(n) || falta(...n.sobe) : 'Já está no nível máximo.'; };
const porqueB = b => { const v = viaDe(b); return v ? porqueVia(b, v[0]) : 'Já está no nível máximo.'; };
function porqueMag(k) { const u = eu.u, D = MAGIAS[papel][k], c = D.cargas && u.cargas && u.cargas[k], cd = c ? (c.n ? 0 : c.t) : u.cds[k] || 0; return !vivoEu() ? 'Você caiu.' : cd > 0 ? `Volta em ${Math.ceil(cd)} s.` : u.mudo > 0 ? 'Você está em silêncio.' : papel === 'troll' && J.t < C.TROLL.solta && k !== 'revela' ? 'O Troll ainda não foi solto.' : k === 'rouba' && J.t < J.V.cedo ? 'Só depois de 5 minutos de partida.' : ''; }
const porqueItem = k => { const q = C.Itens.recusa(eu.bolsa, ITENS, k); return !J.naToca(eu) ? 'Só dá para comprar na sua base.' : falta(ITENS[k].ouro, ITENS[k].madeira) || (q === 'cheia' ? 'Os 6 espaços estão cheios. Venda um item: a loja devolve o preço todo.' : q ? 'Só cabe um destes.' : ''); };
const porqueMad = q => eu.lado === 'troll' ? (!J.pertoDaCabana(eu) ? 'Chegue perto da cabana.' : q > 0 ? falta(q * LB) : falta(0, -q)) : !J.maior(eu, 'mercador') ? 'Precisa do Mercador.' : q > 0 ? falta(J.precoMadeira(q)) : falta(0, -q), porqueCabana = () => { const n = J.NIVEIS[J.cabana]; return !n ? 'Já está no nível máximo.' : !J.pertoDaCabana(eu) ? 'Chegue perto da cabana.' : falta(n.ouro, n.madeira); };
// a muralha que mais precisa de ajuda: a mais machucada, ou a de nível mais baixo
const muroFraco = () => minhas('muro').filter(b => !b.obra).sort((a, b) => a.hp / a.vida - b.hp / b.vida || a.nv - b.nv)[0];
const duas = f => { if (performance.now() > vender) vender = performance.now() + 2500; else { vender = 0; f(); } };   // pede um segundo clique
function comando(id) {
  if (!J || pausa || J.fim || Rede.refazendo) return; if (id === 'seguir') { seguir = true; return; } const c = CMD.find(c => c.id === id), [a, x] = id.split(':');
  const tenta = (p, f) => { if (p) { nega(p); return false; } f(); return true; };
  if (id === 'reforcar') { const b = muroFraco(); if (!b) return nega('Você ainda não tem Muralha.'); tenta(porqueB(b), () => ordena({ t: 'evolui', id: b.id, v: viaDe(b)[0] })); }
  else if (a === 'via') { if (sel && sel.p === eu && sel.nv) tenta(porqueVia(sel, +x), () => ordena({ t: 'evolui', id: sel.id, v: +x })); }
  else if (a === 'w') tenta(porqueWisp(+x), () => ordena({ t: 'wisp', nv: +x })); else if (id === 'dourado') tenta(porqueDourado(), () => ordena({ t: 'dourado' })); else if (a === 'treina') tenta(porqueTreinar(+x), () => ordena({ t: 'treina', nv: +x })); else if (id === 'trabSobe') tenta(porqueTrab(), () => ordena({ t: 'trabSobe' })); else if (id === 'dispensa') duas(() => { ordena({ t: 'dispensa' }); sel = null; });
  else if (a === 'mina') { minaNv = +x; plano = 'mina'; const p = porqueMina(minaNv); if (p) msg(p); } else if (id === 'wispSobe') { if (selW) tenta(falta((WISPS[selW.nv] || { ouro: 0 }).ouro), () => ordena({ t: 'wispSobe', id: selW.id })); }
  else if (a === 'loja') { const n = x || (aba ? null : NL[0]); aba = n; selS = null; } else if (a === 'it') { if (ITENS[x]) tenta(porqueItem(x), () => ordena({ t: 'item', k: x })); }
  else if (a === 's') espaco(+x); else if (id === 'usar') usar(selS);
  else if (id === 'vender') { if (selS !== null) { if (!J.naToca(eu)) return nega('Só dá para vender na sua base.'); ordena({ t: 'vendeItem', v: selS }); selS = null; } else if (selW) duas(() => { ordena({ t: 'vende', id: selW.id }); selW = null; }); else if (sel && sel.p === eu && ehObra(sel.k)) duas(() => { ordena({ t: 'vende', id: sel.id }); sel = null; }); }
  else if (id === 'consertar') { if (sel) ordena({ t: 'conserta', id: sel.id }); }
  else if (!c) return;
  else if (c.g === 'obras') { const b = unica(c.k); if (b) { tenta(porque(c.k), () => ordena({ t: 'evolui', id: b.id, v: viaDe(b)[0] })); sel = b; selW = null; } else { const p = porque(c.k); if (p && c.k !== 'mina' && !/^Faltam/.test(p)) { const q = minhas(c.k)[0]; if (q && /^O limite/.test(p)) { sel = q; selW = plano = null; } nega(p); hud(); return; } plano = plano === c.k ? null : c.k; sel = selW = null; if (plano && p) msg(p + ' Pode deixar escolhido.'); } }
  else if (c.k === 'trab') { const g = minhas('guilda')[0]; if (!g) return nega('Precisa da Guilda dos Trabalhadores.'); plano = selW = null; sel = sel === (eu.trab || g) ? null : eu.trab || g; }
  else if (c.k === 'mad') { if (tenta(porqueMad(c.q), () => ordena({ t: 'madeira', q: c.q }))) som(c.q > 0 ? 'compra' : 'ouro', .7); else return; }
  else if (c.k === 'cabana') tenta(porqueCabana(), () => ordena({ t: 'cabana' }));
  else if (c.k === 'cacar') plano = plano === 'cacar' ? null : 'cacar';
  else tenta(porqueMag(c.k), () => { if (MAGIAS[papel][c.k].alvo) plano = plano === c.k ? null : c.k; else ordena({ t: 'magia', k: c.k }); });
  hud();
}
// a bolsa: clicar num item escolhe; clicar noutro espaço com um escolhido troca os dois de lugar
function espaco(v) { const q = eu.bolsa[v]; plano = null; if (selS === null) { if (q) selS = v; } else if (selS === v) selS = null; else { ordena({ t: 'trocaItem', v: selS, w: v }); selS = null; } }
function usar(v) { const q = eu.bolsa[v]; if (!q || !ITENS[q.k].usa) return; if (q.cd > 0) return nega(`Volta em ${Math.ceil(q.cd)} s.`); plano = 'usa:' + v; selS = null; }
const ehObra = k => !!k && Object.hasOwn(OBRAS, k);
let escolheu = false; const opcoes = () => [{ v: 'hiena', n: 'Lobo', r: 'ajuda o Troll', cor: C.COR_TROLL[0], x: 'Bate junto com o Troll e começa com parte do que ele tem, para comprar itens. Se cair, volta.', ic: 'bote' }, { v: 'fada', n: 'Anjo', r: 'ajuda os Elfos', cor: '#5fd8a0', x: 'Salta, atordoa o Troll e rouba o ouro dele. Se cair, volta.', ic: 'estrela' }];
const escolhendo = () => eu.escolher > 0 && !escolheu && !J.fim && !Rede.refazendo && J.t >= J.V.cedo, escolherPapel = v => { if (!escolhendo()) return; ordena({ t: 'papel', v }); escolheu = true; };
const DICAS = { tempo: ['Tempo', 'A partida só acaba quando um lado cai.'], placar: ['Placar', 'Mostra ou esconde quem ainda está na partida.'], menu: ['Menu', 'Som, sair e continuar. Contra o computador, também pausa.'], pausa: ['Pausa', 'Para o jogo para todos. Qualquer um pode pausar, e qualquer um pode continuar. Tecla L.'], mini: ['Minimapa', 'Clique para olhar outro lugar. Botão direito manda você ir até lá. O escuro é o que o seu lado não vê.'] };
const preco = (o, m) => `${o || !m ? (o ? fmt(o) + ' de ouro' : 'de graça') : ''}${o && m ? ' e ' : ''}${m ? fmt(m) + ' de madeira' : ''}`, mil = n => n >= 1000 && n % 100 === 0 ? dec(n / 1000, 1) + 'k' : fmt(n), curto = (o, m) => `${o ? (m ? mil(o) : fmt(o)) : m ? '' : 'grátis'}${m ? ` <u>${o ? '+' : ''}${o ? mil(m) : fmt(m)}</u>` : ''}`, temPreco = (o, m) => ['Preço', preco(o, m)];
const cartaoNivel = (k, n, t, ruim, x = '') => cartao(n.n, t, [x, ...poderes(n)].filter(Boolean).join('\n'), [...dadosDe(k, n), temPreco(n.ouro, n.madeira)], ruim), // o cartão do item, igual no balão e na ficha: o painel.gd monta com a imagem
  doItem = (k, antes = '') => { const I = ITENS[k]; return { img: I.img, rar: I.rar, cor: I.cor, ouro: I.ouro ? antes + preco(I.ouro, 0) : '', madeira: I.madeira ? antes + preco(0, I.madeira) : '', uso: C.textoItem(k), ativo: I.usa ? 1 : 0, frase: I.frase }; },
  cartaoItem = (k, t, ruim, antes) => cartao(ITENS[k].n, t, '', C.dadosItem(k), ruim, doItem(k, antes));
function explica(c, d) {
  if (!J) return ''; if (d) {
    if (d === 'ouro') return cartao('Ouro', '', eu.lado === 'troll' ? 'Cada ponto de dano que você dá numa construção vira ' + (J.vel > 1 ? J.vel + ' de ' : '') + 'ouro. A cabana dá mais um pouco por segundo.' : 'Vem da Tenda e das Minas de Ouro.', eu.lado === 'troll' ? [['Da cabana, por segundo', fmt(eu.renda)], ['Ganho até agora', fmt(eu.ganho)], ['O que você tem ao todo', fmt(J.valor(eu))]] : [['Por segundo', fmt(eu.renda)]]);
    if (d === 'madeira') return eu.lado === 'troll' ? cartao('Madeira', '', `Compra os itens mais fortes. Troque ouro por ela na cabana: cada uma vale ${fmt(LB)} de ouro.`) : cartao('Madeira', '', 'Vem dos wisps, da Mãe Natureza, e do Mercador. O preço do mercado é o mesmo para todos: sobe quando alguém compra e cai quando alguém vende.', [['Wisps', `${eu.wisps.length} de ${C.WISP.max}`], ['Por segundo', dec(eu.rendaM, 2)], ['10 de madeira custam', fmt(J.precoMadeira(10)) + ' de ouro']]);
    if (d === 'vida') { const s = eu.st, u = eu.u; return cartao('Você', '', { troll: 'O Troll, com uma vida só.', elfo: 'Um Elfo. Um golpe derruba você.', hiena: 'Lobo do Troll.', fada: 'Anjo dos Elfos.' }[eu.papel], [['Vida', `${fmt(Math.ceil(u.hp))} de ${fmt(s.vida)}`], s.dano && ['Dano', fmt(s.dano)], s.dano && ['Ritmo', `${dec(J.cadDe(u))} (${dec(J.cadDe(u) / 100 / C.TROLL.bate, 2)} golpes por segundo)`], s.dano && ['Defesa', `${dec(s.arm + u.ef.arm)} (segura ${dec(100 - 100 * C.armadura(s.arm + u.ef.arm), 1)}%)`], s.regen && ['Cura por segundo', dec(s.regen, 1)], ['Velocidade', dec(J.velDe(u) / U)]]); }
    if (d === 'outra') return papel === 'elfo' ? cartao('Muralha', '', 'A vida da sua Muralha mais machucada.') : cartao('Elfos', '', 'Quantos ainda estão de pé.'); return DICAS[d] ? cartao(DICAS[d][0], '', DICAS[d][1]) : '';
  }
  const [a, x] = c.split(':');
  if (c === 'seguir') return cartao('Seguir', 'Espaço', 'A câmera volta a acompanhar você.'); if (c === 'reforcar') { const b = muroFraco(), v = b && viaDe(b); return v ? cartaoNivel('muro', v[1], 'F', porqueB(b), 'Sobe o nível da Muralha mais machucada.') : cartao('Reforçar', 'F', 'Sobe o nível da Muralha mais machucada.', [], b ? porqueB(b) : 'Você ainda não tem Muralha.'); }
  if (a === 'via' && sel) { const n = OBRAS[sel.k].nv[x - 1]; return n ? cartaoNivel(sel.k, n, '', porqueVia(sel, +x)) : ''; } if (a === 'w') { const w = WISPS[x - 1]; return cartao(w.n, '', x < 7 ? 'Voa até a árvore livre mais perto e colhe por 15 minutos.' : 'Voa até a árvore livre mais perto e colhe até o fim.', [['Colhe', dec(w.colhe * J.vel, 3) + ' de madeira por segundo'], ['Vida', dec(w.vida)], temPreco(w.ouro, 0)], porqueWisp(+x)); } if (c === 'dourado') return cartao('Wisp Dourado', '', 'Vira uma Mina de Ouro onde você mandar. Se não for usado em 5 minutos, some.', [['Você tem', String(eu.dourados.length)], temPreco(0, C.DOURADO.madeira)], porqueDourado());
  if (a === 'treina') { const n = TRABALHADORES[x - 1]; return cartao(n.n, '', 'Conserta sozinho o que estiver quebrado na base.', [['Conserta', n.conserta + '% por segundo'], ['Demora', n.t + ' s'], temPreco(n.ouro, n.madeira)], porqueTreinar(+x)); } if (c === 'trabSobe' || c === 'trab' && eu.trab) { const n = proxTrab(); return n ? cartao(n.n, c === 'trab' ? 'K' : 'G', 'Evolui na hora o seu trabalhador.', [['Conserta', n.conserta + '% por segundo'], temPreco(...n.sobe)], porqueTrab()) : cartao('Trabalhador', 'K', 'Já está no nível máximo.'); } if (c === 'trab') return cartao('Trabalhador', 'K', 'Conserta sozinho o que estiver quebrado na base. Treine o seu na Guilda.', [], minhas('guilda')[0] ? '' : 'Precisa da Guilda dos Trabalhadores.'); if (c === 'dispensa') return cartao('Dispensar', '', 'Manda o trabalhador embora, para treinar outro.');
  if (a === 'mina' && x) { const n = OBRAS.mina.nv[x - 1]; return cartaoNivel('mina', n, '', porqueMina(+x), `Até ${n.max}. Acaba em ${relogio(n.tem / n.ganha / J.vel)}.`); } if (c === 'wispSobe' && selW) { const w = WISPS[selW.nv]; return w ? cartao(w.n, 'G', '', [['Colhe', dec(w.colhe * J.vel) + ' de madeira por segundo'], temPreco(w.ouro, 0)], falta(w.ouro)) : ''; }
  if (a === 'loja' && x) return cartao(LOJAS[x].n, '', 'Mostra os itens desta loja.'); if (c === 'loja') return cartao('Loja', 'B', 'Mostra o que se vende na sua base. Para comprar, você precisa estar nela.'); if (a === 'it') return cartaoItem(x, '', porqueItem(x));
  if (a === 's') { const q = eu.bolsa[x]; return q ? cartaoItem(q.k, String(+x + 1), q.cd > 0 ? `Volta em ${Math.ceil(q.cd)} s.` : '', 'Vende por ') : cartao('Espaço vazio', String(+x + 1), 'Compre um item na loja da sua base.'); } if (c === 'usar') return cartao('Usar', '', 'Escolha o ponto do mapa.');
  if (c === 'vender') return selS !== null ? cartao('Vender item', 'Del', 'A loja devolve o preço todo.', [], J.naToca(eu) ? '' : 'Só dá para vender na sua base.') : selW ? cartao('Soltar wisp', 'Del', 'Não devolve nada, mas abre lugar para outro.') : cartao('Destruir', 'Del', 'Devolve metade do ouro gasto nela e libera o lugar.'); if (c === 'consertar') return cartao('Consertar', '', 'Vai até lá e conserta. Parado perto, você já conserta sozinho.');
  const q = CMD.find(q => q.id === c); if (!q) return ''; if (q.g === 'obras') { const b = unica(q.k), O = OBRAS[q.k], v = b && viaDe(b); return b ? v ? cartaoNivel(q.k, v[1], q.t, porque(q.k), O.texto) : cartao(nomeB(b), q.t, O.texto, [], porque(q.k)) : q.k === 'mina' ? cartao(O.nome, q.t, O.texto, [['Wisps Dourados', String(eu.dourados.length)]], eu.dourados.length ? '' : porqueMina(1)) : cartao(O.nome, q.t, O.texto, [...dadosDe(q.k, O.nv[0]), O.max > 1 && ['Você tem', `${minhas(q.k).length} de ${O.max}`], temPreco(O.nv[0].ouro, O.nv[0].madeira)], porque(q.k)); }
  if (q.k === 'mad') return eu.lado === 'troll' ? cartao(q.q > 0 ? 'Comprar madeira' : 'Vender madeira', '', `Uma madeira vale ${dec(LB)} de ouro, para comprar e para vender.`, [[q.q > 0 ? 'Custa' : 'Dá', dec(Math.abs(q.q) * LB) + ' de ouro']], porqueMad(q.q)) : cartao(`${q.q > 0 ? 'Comprar' : 'Vender'} ${Math.abs(q.q)} de madeira`, q.t, q.q > 0 ? 'Cada compra sobe o preço para todos.' : 'Cada venda derruba o preço para todos.', [[q.q > 0 ? 'Custa' : 'Dá', dec(J.precoMadeira(q.q)) + ' de ouro']], porqueMad(q.q));
  if (q.k === 'cabana') { const n = J.NIVEIS[J.cabana]; return cartao(`Cabana do Troll, nível ${J.cabana}`, 'H', 'Dá ouro a você e aos seus Lobos. No nível 5, também acelera os seus golpes e troca sozinha o ouro que sobra por madeira.', n ? [['Dá agora', dec(J.NIVEIS[J.cabana - 1].ganha * J.vel) + ' por segundo'], ['No próximo', dec(n.ganha * J.vel) + ' por segundo'], temPreco(n.ouro, n.madeira)] : [], porqueCabana()); }
  if (q.k === 'cacar') return cartao('Ir batendo', 'A', 'Anda até o ponto e bate no que achar pelo caminho.'); const D = MAGIAS[papel][q.k]; return cartao(D.nome, q.t, D.texto, [D.cd && ['Recarga', dec(J.recarga(eu, D.cd)) + ' s'], D.cargas && ['Cargas', `${eu.u.cargas ? eu.u.cargas[q.k].n : D.cargas} de ${D.cargas}`], D.alc && ['Alcance', dec(D.alc)], D.raio && ['Raio', dec(D.raio)]], porqueMag(q.k));
}
let alvoB = null;
function balao(el) { const b = $('balao'), h = explica(el.dataset.c, el.dataset.dica); b.hidden = !h; b.innerHTML = h; b.deTela = false; }
function espia() {
  const b = $('balao'); b.hidden = true; if (!P.req.r || plano || J.fim) return; const a = alvoEm(); if (!a) { const q = lojaEm(); if (q) { b.innerHTML = q.k === 'cabana' ? cartao(`Cabana do Troll, nível ${J.cabana}`, '', 'Cura quem é do lado do Troll e estiver perto.') : cartao(LOJAS[q.k].n, '', eu.lado === 'troll' ? 'Clique para ver os itens.' : 'O Troll compra itens aqui.'); b.hidden = false; b.deTela = true; } return; } if (a.p === eu && !ehObra(a.k)) return;
  const de = a.p === eu ? 'Sua.' : `De ${esc(a.p.nome)}.`, vida = ['Vida', `${fmt(Math.ceil(a.hp))} de ${fmt(a.vida)}`]; b.innerHTML = ehObra(a.k) ? cartao(nomeB(a), '', de, [vida, ...dadosDe(a.k, J.nivel(a)).filter(([x]) => ['Defesa', 'Dano', 'Alcance'].includes(x))]) : a.k === 'wisp' ? cartao(a.ouro ? 'Wisp Dourado' : WISPS[a.nv - 1].n, '', de, [vida]) : a.k === 'trab' ? cartao(TRABALHADORES[a.nv - 1].n, '', de, [vida]) : cartao(esc(a.p.nome), '', { troll: 'O Troll.', elfo: 'Um Elfo.', hiena: 'Lobo do Troll.', fada: 'Anjo dos Elfos.' }[a.k], [vida, a.p.st.dano && ['Dano', fmt(a.p.st.dano)], a.p.st.arm && ['Defesa', dec(a.p.st.arm)], ...(a.p.bolsa || []).filter(Boolean).map(q => ['Item', ITENS[q.k].n])]); b.hidden = false; b.deTela = true;
}
const topo = [], barra = (i, nome, valor, f, cor) => { topo[i] = [`${nome}  ${valor}`, c2(Math.max(0, Math.min(1, f))), cor, i ? 'd:outra' : 'd:vida']; };
function hud() {
  if (!J) return; if (papel !== eu.papel) montarPainel(); if (sel && (sel.morta || sel.morto)) sel = null; if (selW && !marcaWisps().includes(selW)) selW = null; if (selS !== null && !eu.bolsa[selS]) selS = null; const u = eu.u;
  const na = J.naToca(eu) && eu.lado === 'troll'; if (na !== naLoja) { naLoja = na; if (na && !aba) aba = NL[0]; else if (!na) aba = null; }   // a loja abre ao chegar na base e fecha ao sair
  barra(0, 'Você', u.morto ? 'caiu' : fmt(Math.ceil(u.hp)), u.hp / u.vida, eu.lado === 'troll' ? C.COR_TROLL[0] : '#5fc04a');
  const f = muroFraco(), total = J.js.filter(p => p.papel === 'elfo' || p.eraElfo).length, vivos = J.js.filter(p => p.papel === 'elfo' && p.vidas > 0).length; if (papel === 'elfo' && f) barra(1, 'Muralha', fmt(Math.ceil(f.hp)), f.hp / f.vida, '#c9b48a'); else barra(1, 'Elfos', `${vivos} de ${total}`, vivos / total, C.CORES[0]);
  guia(); if (alvoB) balao(alvoB); else espia();
}
const PAPEL = { elfo: 'Elfo', troll: 'Troll', hiena: 'Lobo', fada: 'Anjo' };
const tabela = () => ({ cab: ['Jogador', 'Lado', 'Ouro ganho', 'Pegou'], l: J.js.map(p => ({ cor: p.cor, eu: p === eu ? 1 : 0, fora: (p.papel === 'elfo' || p.papel === 'troll') && !p.vidas ? 1 : 0, c: [p.nome, PAPEL[p.papel] + (p.papel === 'elfo' && !p.vidas ? ', pego' : ''), J.fim || p.lado === eu.lado ? fmt(p.eraElfo || p.papel === 'elfo' ? p.ganhoTotal : p.ganho) : '?', String(p.abates || '')] })) });
// o Troll sabe no que está se metendo: quanto as torres que ele já viu tiram, e se alguém enxerga ele invisível
function aviso() {
  const u = eu.u, nada = { t: '', ruim: false }; if (eu.lado !== 'troll' || J.fim || u.morto || Rede.refazendo || J.t < C.TROLL.solta) return nada; const vira = (q, t) => ({ ruim: q, t });
  if (u.some > 0) return J.ve('elfo', u) ? vira(true, 'Uma <b>Torre da Visão</b> está vendo você, mesmo invisível!') : vira(false, `Você está <b>invisível</b> por ${Math.ceil(u.some)} s. Nem os Elfos nem as torres veem você, até você bater.`);
  const a = J.perigo(u, u.x, u.z), s = u.hp / Math.max(.01, a.dps); if (a.torres.length && a.dps > 0 && s < 14) return vira(true, `${a.torres.length > 1 ? `<b>${a.torres.length} torres</b> alcançam` : '<b>Uma torre</b> alcança'} você: nesse ritmo você cai em <b>${Math.max(1, Math.round(s))} s</b>. Recue!`);
  const p = J.perigo(u, u.x, u.z, 7), q = u.hp / Math.max(.01, p.dps); return p.torres.length && p.dps > 0 && q < 12 ? vira(true, `Base forte aí na frente: derruba você em <b>${Math.max(1, Math.round(q))} s</b>. Compre itens antes, ou só passe de longe.`) : nada;
}
// primeiros passos: uma frase por vez, só enquanto faz falta
let frase = ['', false];
function guia() {
  const alerta = aviso(); frase = [alerta.t, alerta.ruim]; if (alerta.t || J.fim || J.t > 600 || !vivoEu() || Rede.refazendo) return; let t = '';
  if (papel === 'elfo') { const n = k => J.maior(eu, k) || minhas(k).length, casa = minhas('casa')[0]; t = !n('muro') ? 'Vá até uma base vazia e ponha a <b>Muralha (Q)</b> na entrada, no quadro amarelo.' : !n('casa') ? 'Agora a <b>Tenda (W)</b>, no fundo da base. É de graça e dá ouro.' : !n('bandeira') ? 'Ponha a <b>Bandeira (O)</b>: é de graça e a base fica só sua.' : !n('torre') ? 'Plante uma <b>Torre (E)</b> perto da Muralha.' : casa && casa.nv < 4 ? `Evolua a <b>Tenda (W)</b>: cada nível dá o dobro de ouro.` : !n('guilda') ? 'Faça a <b>Guilda (U)</b> e treine um trabalhador: ele conserta a base sozinho.' : !eu.trab && !eu.treina ? 'Clique na Guilda e <b>treine um trabalhador</b>.' : !n('mercador') ? 'Faça o <b>Mercador (R)</b>: ele troca ouro por madeira e libera os próximos níveis.' : !n('natureza') ? 'A <b>Mãe Natureza (T)</b> cria os wisps, que colhem madeira, e as Minas de Ouro.' : ''; }
  else if (papel === 'troll') t = J.t < C.TROLL.solta ? `Os Elfos estão se escondendo. Você sai em <b>${Math.ceil(C.TROLL.solta - J.t)} s</b>.` : eu.ganho < 60 ? 'Use o <b>Revelar Área (Z)</b> para achar uma base. Clique com o botão direito nela para bater: cada ponto de dano vira ouro.' : !eu.bolsa.some(Boolean) ? (eu.ouro < 80 ? 'Bata até juntar <b>100 de ouro</b>.' : 'Volte para a sua <b>base</b> (C) e compre um item na loja.') : ''; frase = [t, false];
}
// o Troll lembra no minimapa das construções que já viu. A que caiu longe dos olhos dele fica marcada até ele olhar o lugar de novo
const lembra = new Map(); let lembraDe = null;
function lembrar() {
  if (lembraDe !== J) { lembraDe = J; lembra.clear(); } if (eu.lado !== 'troll' || J.fim) { lembra.clear(); return; }
  for (const b of J.obras) if (b.vista && !lembra.has(b.id)) lembra.set(b.id, { b, p: b.p, k: 'visto', x: b.x, z: b.z, i: b.i, j: b.j, n: b.n, cor: b.p.cor }); for (const [id, q] of lembra) if (q.b.morta && (q.p.papel !== 'elfo' || q.p.u.morto || J.js.some(p => p.lado === 'troll' && p.u && !p.u.morto && J.enxerga(p.u, q)))) lembra.delete(id);
}
const tamPlano = () => tamDe(plano, OBRAS[plano].nv[plano === 'mina' ? minaNv - 1 : 0]);
// a muralha gruda no vão da entrada mais perto
const canto = g => { const n = tamPlano(); let i = Math.round(g.x / L - n / 2), j = Math.round(g.z / L - n / 2); if (plano === 'muro') { let m = null, md = 10; for (const c of J.M.clareiras) for (const [a, b] of c.muros) { const d = (a - i) ** 2 + (b - j) ** 2; if (d < md && J.cabe('muro', a, b, 2, eu)) { md = d; m = [a, b]; } } if (m) [i, j] = m; } return { i, j, n }; };
const emCima = (b, g, f) => Math.max(Math.abs(b.x - g.x), Math.abs(b.z - g.z)) < b.n * L / 2 + f;
function alvoEm() {
  const m = P.sob(o => o.cds && !o.morto && J.ve(eu.lado, o), o => o.k === 'troll' ? 54 : 34); if (m && m !== eu.u) return m; if (eu.lado === 'troll') { const w = P.sob(o => o.sai !== undefined && o.colhe && J.ve('troll', o), 24); if (w) return w; }
  const g = M.chao(); if (!g) return m; const v = b => J.ve(eu.lado, b); return J.obras.find(b => v(b) && emCima(b, g, .1)) || J.obras.find(b => v(b) && emCima(b, { x: g.x, z: g.z + M.vista.vd * .03 }, -.1)) || m;
}
const lojaEm = () => { const g = M.chao(); return g && J.M.toca.casas.find(q => emCima(q, g, .3)); }, wispEm = () => P.sob(o => o.sai !== undefined && marcaWisps().includes(o), 24);
// a árvore livre mais perto do clique
function arvoreEm(g) { let m = null, md = 9; for (const a of J.M.arvores) { const d = ((a.i + 1) * L - g.x) ** 2 + ((a.j + 1) * L - g.z) ** 2; if (d < md && J.arvoreDe(eu, a.i, a.j)) { md = d; m = a; } } return m; }
const marca = (g, cor = '#9dff8a') => M.onda(g.x, g.z, .8, cor, .28), ir = g => { if (!vivoEu()) return; const t = sel && sel.k === 'trab' && sel.p === eu; ordena({ t: t ? 'trab' : 'ir', x: g.x, z: g.z }); marca(g, t ? '#ffd84a' : undefined); };
// botão direito: anda, bate ou conserta conforme o que está ali
function agir() {
  if (Rede.refazendo || J.fim || !vivoEu()) return; const g = M.chao(); if (!g) return; const a = alvoEm();
  if (a && a.p.lado !== eu.lado && eu.lado === 'troll') { ordena({ t: 'bater', id: a.id }); M.onda(a.x, a.z, 1.6, '#ff6a4a', .3); return; } if (a && papel === 'elfo' && ehObra(a.k) && a.hp < a.vida) { ordena({ t: 'conserta', id: a.id }); M.onda(a.x, a.z, 1.6, '#9dff8a', .3); return; } ir(g);
}
function clicou(mais) {
  if (Rede.refazendo || J.fim) return; const g = M.chao(); if (!g) return;
  if (ehObra(plano)) {
    const c = canto(g), p = porque(plano); if (p) return nega(p); if (!J.cabe(plano, c.i, c.j, c.n, eu)) { const d = J.donoDaBase(J.baseEm(c.i, c.j)); return nega(d && d !== eu ? `Esta base é de ${d.nome}.` : plano === 'bandeira' ? 'A bandeira só vai dentro de uma base sem dono.' : `Aqui não cabe: ela ocupa ${c.n} x ${c.n} quadros de chão livre, fora da entrada das bases.`); }
    ordena(plano === 'mina' ? { t: 'mina', nv: minaNv, i: c.i, j: c.j } : { t: 'constroi', k: plano, i: c.i, j: c.j }); som('ordem'); if (!mais) plano = null; hud(); return;
  }
  if (plano) {
    const k = plano; plano = null; if (k === 'cacar') { ordena({ t: 'bater', x: g.x, z: g.z }); marca(g, '#ff8a5a'); } else if (k.startsWith('usa:')) ordena({ t: 'usaItem', v: +k.slice(4), x: g.x, z: g.z });
    else { const D = MAGIAS[papel][k], p = porqueMag(k), u = eu.u; if (p) return nega(p); if (D.alvo === 'chao') ordena({ t: 'magia', k, x: g.x, z: g.z }); else { const a = alvoEm(), obra = D.alvo === 'obra'; if (!a || (obra ? !ehObra(a.k) : ehObra(a.k) || a.p.lado === eu.lado)) { nega(obra ? 'Escolha uma construção.' : 'Escolha o Troll.'); return hud(); } if (Math.hypot(a.x - u.x, a.z - u.z) > D.alc * U + (obra ? a.n * L / 2 : 1)) { nega('Está longe demais.'); return hud(); } ordena(obra ? { t: 'magia', k, id: a.id } : { t: 'magia', k, x: a.x, z: a.z }); } } hud(); return;
  }
  vender = 0; if (eu.lado === 'troll') { const q = lojaEm(); if (q && q.k !== 'cabana') { aba = q.k; selS = null; som('ordem'); hud(); } else if (selS !== null) { selS = null; hud(); } return; }
  if (papel === 'elfo') { const w = wispEm(); if (w) { selW = selW === w ? null : w; sel = null; som('ordem'); hud(); return; } if (selW) { const t = !selW.ouro && arvoreEm(g); if (t) { ordena({ t: 'colher', id: selW.id, i: t.i, j: t.j }); marca({ x: (t.i + 1) * L, z: (t.j + 1) * L }); som('ordem'); } selW = null; hud(); return; } }
  const a = alvoEm(); if (a && (ehObra(a.k) || a.k === 'trab')) { sel = sel === a ? null : a; som('ordem'); } else sel = null; hud();
}
const cancela = () => { const tinha = plano || sel || selW || selS !== null || aba && !naLoja; plano = sel = selW = selS = null; if (!naLoja) aba = null; hud(); return tinha; };
let ultAtaque = -99;
const BATE = { pedra: F => [2, F.pedra], flecha: F => [2, F.folha], espinho: F => [1, F.folha], gelo: F => [4, F.gelo], veneno: F => [4, F.veneno], acido: F => [4, F.faisca], raio: F => [8, F.brilho] }, TOM = { pedra: .22, flecha: .18, espinho: .08, gelo: .2, veneno: .16, acido: .18, raio: .34 };   // o que se vê e se ouve quando o tiro acerta
const COR_MAG = { raiz: '#8fd05a', silencio: '#c78bff', glifo: '#8fd6ff', onda: '#a8e8ff', revela: '#fff6b0', atordoa: '#ffe27a' };
function eventos() {
  const F = M.F, v = M.vista, po = M.po, vejo = (x, z) => J.fim || M.neblina(Math.floor(x / L), Math.floor(z / L)) > .35, volume = (x, z) => vejo(x, z) ? Math.max(0, 1 - Math.hypot(x - v.x, z - v.z) / 30) : 0;
  for (const e of J.ev) { const q = e.b || e.a || e.u || e, n = q.x !== undefined ? volume(q.x, q.z) : 1, meu = e.p === eu || !!e.b && e.b.p === eu;
    switch (e.t) {
      case 'golpe': if (n) { po(e.a.x, 1.2, e.a.z, ehObra(e.a.k) ? 4 : 3, ehObra(e.a.k) ? e.a.k === 'muro' ? F.pedra : F.lasca : e.a.k === 'wisp' ? F.brilho : F.sangue); som('golpe', n * .7); if (e.u.p === eu && e.d >= 1) flutua(e.a.x, e.a.z, '+' + fmt(e.d), '', 3.2); } break;
      case 'seco': if (meu) msg('A barra antifeed encheu: esta Muralha não dá ouro por 1 minuto.', eu.lado === 'troll' ? 'ruim' : 'bom'); break;
      case 'tiro': if (e.q === 'raio' && n) M.raio(e.b, e.v); break; case 'mira': if (e.v.p === eu) { po(e.b.x, 3.4, e.b.z, 6, F.brilho); som('ordem', .5); } break; case 'acerto': if (n) { po(e.x, 1.6, e.z, ...BATE[e.q](F)); som('golpe', n * TOM[e.q]); } break;
      case 'apaga': { const w = e.w; if (volume(w.x, w.z)) { po(w.x, 1.7, w.z, 18, F.brilho); som('morte', .5); } if (w.p === eu) msg(e.p ? 'O Troll apagou um wisp seu.' : w.ouro ? 'Um Wisp Dourado sumiu: ele só dura 5 minutos.' : 'Um wisp seu acabou: ele dura 15 minutos.', e.p ? 'ruim' : ''); break; }
      case 'esgota': if (n || meu) { po(e.b.x, .8, e.b.z, 12, F.poeira); po(e.b.x, 1, e.b.z, 6, F.ouro); } if (meu) { msg(`${nomeB(e.b)} acabou. O lugar está livre para outra.`); som('queda', .35); } break;
      case 'constroi': if (n || meu) po(e.b.x, .4, e.b.z, 10, F.poeira); if (meu) som('compra'); break; case 'sobe': if (meu) som('compra', .6); break; case 'pronta': if (n) po(e.b.x, 1.4, e.b.z, 8, F.folha); break;
      case 'evolui': if (n) { po(e.b.x, 1.6, e.b.z, 12, F.faisca); M.onda(e.b.x, e.b.z, 2.4, '#ffd84a', .45); } if (meu) som('nivel', .6); break; case 'vende': if (n) po(e.b.x, .8, e.b.z, 12, F.ouro); if (meu) som('ouro'); break;
      case 'queda': if (n) { po(e.b.x, 1, e.b.z, 18, F.tijolo); po(e.b.x, 1, e.b.z, 12, F.fumaca); som('queda', n * .8); } if (meu) msg(e.b.k === 'muro' ? 'A sua Muralha caiu! Corra ou ponha outra.' : `Você perdeu: ${nomeB(e.b)}.`, 'ruim'); break; case 'murcha': if (n) po(e.b.x, 1.4, e.b.z, 8, F.folha); break;
      case 'conserto': if (n) po(e.b.x, 1.3, e.b.z, 1, F.cura); break; case 'nega': if (meu) nega('Não deu para construir ali.'); break; case 'treinou': if (meu) { msg(`${TRABALHADORES[e.u.nv - 1].n} pronto.`, 'bom'); som('nivel', .5); } break;
      case 'morte': { const p = e.u.p, meuLado = p.lado === eu.lado; if (n) { po(e.u.x, 1, e.u.z, 16, e.u.k === 'elfo' ? F.folha : F.sangue); po(e.u.x, .3, e.u.z, 8, F.poeira); } if (e.u.k === 'troll') { som('queda', .9); msg(`${p.nome} caiu de vez!`, meuLado ? 'ruim' : 'bom'); } else if (e.u.k === 'elfo') { som('morte', 1); msg(p === eu ? 'O Troll pegou você.' : `O Troll pegou ${p.nome}.`, meuLado ? 'ruim' : 'bom'); } else if (e.u.k === 'trab' && e.por && p === eu) msg('O Troll pegou o seu trabalhador.', 'ruim'); break; }
      case 'renasce': if (meu) { seguir = true; if (J.t - e.p.morreu < 14 && e.p.quedas === 0) msg(e.p.papel === 'hiena' ? 'Agora você é um Lobo do Troll.' : 'Agora você é um Anjo dos Elfos.', 'bom'); } break;
      case 'item': if (meu) { som('nivel', .7); po(eu.u.x, 2, eu.u.z, 12, F.faisca); } break; case 'vendeu': if (meu) som('ouro'); break; case 'usou': if (meu) { M.onda(e.x, e.z, 6, '#fff6b0', .8); som('ordem', .8); } break; case 'cabana': if (eu.lado === 'troll') { msg(`A cabana subiu para o nível ${J.cabana}.`, 'bom'); som('nivel'); } M.onda(J.M.toca.x, J.M.toca.z, 5, '#ffd84a', .6); break;
      case 'roubo': if (meu || n) { po(e.p.u.x, 1.6, e.p.u.z, 6, F.ouro); if (meu) flutua(e.p.u.x, e.p.u.z, '+' + fmt(e.o), '', 3); } break;
      case 'some': if (vejo(e.x, e.z)) { po(e.x, 1, e.z, 14, F.nevoa); po(e.x, 1, e.z, 10, F.folha); } break;
      case 'magia': { const ve = volume(e.x ?? e.p.u.x, e.z ?? e.p.u.z); if (['sumir', 'esconde', 'revela'].includes(e.k) && e.p.lado !== eu.lado) break; if (meu || ve) { som(e.k === 'raiz' || e.k === 'silencio' || e.k === 'atordoa' ? 'poder' : 'ordem', meu ? .8 : ve * .6); if (COR_MAG[e.k] && e.x !== undefined) { M.onda(e.x, e.z, e.r ? Math.min(8, e.r) : 1.8, COR_MAG[e.k], .7); po(e.x, .6, e.z, 12, e.k === 'raiz' ? F.folha : F.brilho); } if (e.b) po(e.b.x, 1.5, e.b.z, 12, F.cura); } break; }
      case 'wisp': if (meu || n && eu.lado === 'elfo') po(e.b.x, 2.4, e.b.z, 10, F.brilho); if (meu) som('poder', .45); break; case 'vendido': if (meu) { po(e.w.x, 1.5, e.w.z, 10, F.ouro); som('ouro'); } break; case 'solta': msg(eu.lado === 'troll' ? 'Você está solto. Boa caçada!' : 'O Troll foi solto!', eu.lado === 'troll' ? 'bom' : 'ruim'); som('ataque'); break; case 'fim': acabou(); break;
    } }
  J.ev.length = 0; if (papel === 'elfo' && !J.fim) { const b = eu.obras.reduce((m, b) => !m || b.ult > m.ult ? b : m, null); if (b && J.t - b.ult < 1 && b.ult > ultAtaque + 14) { msg('O Troll está batendo na sua base!' + (b.k === 'muro' ? ' F reforça a Muralha.' : ''), 'ruim'); som('ataque'); } if (b && J.t - b.ult < 1) ultAtaque = b.ult; }
}
const FIM = { caca: 'O Troll pegou o último Elfo', queda: 'Os Elfos derrubaram o Troll de vez' }; let telaFim = null;
function acabou() { const j = J, v = J.fim.lado === eu.lado; plano = sel = null; som(v ? 'vitoria' : 'derrota'); hud(); setTimeout(() => { if (J !== j) return; $('balao').hidden = true; pausa = !!Rede.pausada; telaFim = [v ? 'Vitória!' : 'Derrota', `${FIM[J.fim.por]}, com ${relogio(J.fim.t)} de partida.`]; }, 2600); }

/* ---- o que o Godot desenha ---- */
const DT = C.DT, F = P.F, prende = v => Math.max(0, Math.min(1, v)), n3 = P.ruido;
const VIVO = { floresta: [['#2f7a34', '#37873a', '#409441', '#4aa04a'], ['#a87a45', '#b4864e', '#c09258', '#cb9f64'], ['#58ab3c', '#64b844', '#71c44d', '#80cf59'], ['#8a5f3c', '#956845', '#a0724d', '#ab7d57']], neve: [['#b4cbd9', '#c1d5e1', '#cedfe9', '#dbe8f0'], ['#87827c', '#938e88', '#9f9a94', '#aba6a0'], ['#d6e6ee', '#e0edf3', '#eaf4f8', '#f5fbfd'], ['#7d6a5a', '#887463', '#937e6c', '#9e8976']], outono: [['#8a7a2e', '#978636', '#a4923f', '#b09e49'], ['#94653a', '#a07043', '#ac7b4d', '#b88758'], ['#b9a83f', '#c5b448', '#d0c053', '#dbcb60'], ['#80502e', '#8b5936', '#96633f', '#a16d48']], pantano: [['#3a5a30', '#436537', '#4d703f', '#577b48'], ['#7a6a45', '#85754e', '#908058', '#9b8b63'], ['#6b9440', '#76a048', '#82ac52', '#8eb75d'], ['#5f4c34', '#69553c', '#735f45', '#7d694e']] };
const BARRANCO = { floresta: ['#75624a', '#816d53', '#8d785d', '#998468'], neve: ['#76838f', '#828f9b', '#8e9ba7', '#9ba7b2'], outono: ['#76553c', '#826045', '#8e6b4f', '#9a765a'], pantano: ['#4f4b3a', '#5a5644', '#65614e', '#706c58'] }, CEU = { floresta: '#2f6b4a', neve: '#6f8fa6', outono: '#7a5238', pantano: '#33503f' };
const COPAS = { floresta: ['lt_floresta1', 'lt_floresta2', 'lt_floresta3'], neve: ['lt_neve1', 'lt_neve2'], outono: ['lt_outono1', 'lt_outono2', 'lt_outono3'], pantano: ['lt_pantano1', 'lt_pantano2'] };
const COR_WISP = ['#c8f7ff', '#8ff0a0', '#8fd6ff', '#ffe27a', '#ffc23a', '#ff9ad8', '#c78bff', '#ffffff'], corWisp = nv => COR_WISP[Math.min(7, nv - 1)], foto = (k, nv) => C.modelo(k, nv).slice(0, 2).join('@');
let cores = [], cor = p => 0, hora = 0, w0 = 0;
const perto = (x, z) => { const v = M.vista; return Math.abs(x - v.x) < v.vd * 1.5 + 8 && Math.abs(z - v.z) < v.vd * .95 + 10; };
const tipo = (x, z) => { const m = J.M, i = Math.floor(x / L), j = Math.floor(z / L); return i < 0 || j < 0 || i >= m.W || j >= m.H ? MATA : m.toca.casas.some(c => i >= c.i && i < c.i + c.n && j >= c.j && j < c.j + c.n) ? TOCA : m.t[j * m.W + i]; }, CHAO = { [VEDADO]: ESTRADA, [ARVORE]: CLAREIRA };
// para que lado a muralha vira: o da entrada, ou o do vão mais estreito
const viraMuro = b => { let m = null, md = 1e9; for (const c of J.M.clareiras) for (const [i, j] of c.muros) { const d = Math.hypot((i + 1) * L - b.x, (j + 1) * L - b.z); if (d < md) { md = d; m = c; } } if (m && md < 5) return [Math.PI, 0, -Math.PI / 2, Math.PI / 2][m.lado];
  const i = Math.round(b.x / L), j = Math.round(b.z / L), ate = (a, c) => { let n = 1; while (n < 9 && tipo((i + a * n) * L, (j + c * n) * L) !== MATA) n++; return n; }; return ate(1, 0) + ate(-1, 0) <= ate(0, 1) + ate(0, -1) ? 0 : Math.PI / 2; };
// neblina: o que o lado vê agora e o que já viu. O Troll só conhece as ruas e a base dele; os Elfos conhecem a mata
let alvo, visto, agora = new Set(), olhou = -9, nevVelha = '';
function olhar() {
  if (J.t - olhou < .25 && J.t >= olhou) return null; olhou = J.t; const { W, H, toca } = J.M; alvo.fill(0);
  const cada = (x, z, r, serve) => { const n = Math.ceil(r / L), a = Math.floor(x / L), b = Math.floor(z / L); for (let j = Math.max(0, b - n); j <= Math.min(H - 1, b + n); j++) for (let i = Math.max(0, a - n); i <= Math.min(W - 1, a + n); i++) { const u = (i + .5) * L - x, w = (j + .5) * L - z; if (u * u + w * w < r * r && !alvo[j * W + i] && serve((i + .5) * L, (j + .5) * L)) alvo[j * W + i] = 1; } }, sim = () => true;
  for (const p of J.js) if (p.lado === eu.lado) for (const u of [p.u, p.trab]) if (u && !u.morto) cada(u.x, u.z, J.alcanceDe(u), (x, z) => J.enxerga(u, { x, z })); for (const q of J.luz) if (q.lado === eu.lado) cada(q.x, q.z, q.r, sim); if (eu.lado === 'troll') cada(toca.x, toca.z, 18, sim);
  else for (const b of J.obras) { const r = J.olhoDe(b); if (!r) continue; if (b.olhoR !== r) { b.olhoR = r; b.olhoL = []; const n = Math.ceil(r / L), a = Math.floor(b.x / L), c = Math.floor(b.z / L); for (let j = Math.max(0, c - n); j <= Math.min(H - 1, c + n); j++) for (let i = Math.max(0, a - n); i <= Math.min(W - 1, a + n); i++) { const u = (i + .5) * L - b.x, w = (j + .5) * L - b.z; if (u * u + w * w < r * r && J.limpo(b.x, b.z, (i + .5) * L, (j + .5) * L)) b.olhoL.push(j * W + i); } } for (const q of b.olhoL) alvo[q] = 1; }   // construção não anda: a conta dela fica guardada
  if (J.fim) { alvo.fill(1); visto.fill(1); } const t = Buffer.allocUnsafe(alvo.length); for (let i = 0; i < alvo.length; i++) { if (alvo[i]) visto[i] = 1; t[i] = 48 + (alvo[i] ? 2 : visto[i]); } const s = t.toString('latin1');
  if (eu.lado === 'troll') { agora.clear(); for (const b of J.obras) if (J.ve('troll', b)) agora.add(b); } if (s === nevVelha) return null; nevVelha = s; return { w: W, h: H, cel: L, t: s };
}
const vis = new WeakMap(), FEITIO = { troll: ['brigao', 1.72, 4.2, 2.2, 1.5], elfo: ['druida', 1.15, 2.9, 1.2, .8], hiena: ['hiena', 1.05, 2.1, 1.2, .8], fada: ['fada', .94, 2.2, 1, .8], trab: [C.ELENCO.trab[1], 1.27, 3, 1.1, .7] };
function gente(vivo) {
  const l = [], meu = eu.lado;
  for (const p of J.js) for (const u of [p.u, p.trab]) {
    if (!u) continue; const ve = J.fim || p.lado === meu || J.ve(meu, u) || u.morto && vis.get(u); vis.set(u, ve); const { x, z } = u; if (!ve || u !== eu.u && !perto(x, z) || u.morto > 2.4) continue;
    const [m, s, alto, larg, raio] = FEITIO[u.k], voa = u.k === 'fada', y = voa ? .9 + Math.sin(hora * 2 + p.i) * .2 : 0; let pose = 0, f = 0; const entre = C.TROLL.bate * 100 / (p.st ? J.cadDe(p.u) : 100);
    if (u.morto) { pose = 3; f = c2(u.morto); } else if (u.anda) pose = 1; else if (p.lado === 'troll' && u.alvo && (u.cd > 0 || u.golpe > 0)) { const q = prende(1 - u.cd / entre); pose = 2; f = prende(q < .4 ? q / .4 * .47 : .47 + (q - .4) / .6 * .53); } else if (u.conserta) { pose = 2; f = (hora * 1.1 + p.i * .3) % 1; }
    l.push([P.nota(u), P.mod(m), c2(x), c2(y), c2(z), c2(Math.atan2(u.dx, u.dz)), c2(s * (u.canal ? 1 + Math.sin(hora * 30) * .03 : 1)), pose, c3(f), cor(p), !u.morto ? c3(u.hp / u.vida) : -1, alto, larg, p.lado === meu ? u === eu.u || u === sel ? 0 : 3 : 1, u.some > 0 ? 3 : !u.morto && J.t - u.ult < .12 ? 1 : 0, 0, raio]);
    if (!vivo || u.morto) continue; const q = Math.random(), po = M.po; if (u.preso > 0) { if (q < .35) M.onda(x, z, raio * 1.15, '#8fd05a', .35); po(x, .5, z, 1, F.folha); } if (u.para > 0) po(x, 3.4, z, 1, F.faisca);
    if (u.some > 0 && q < DT * 6) po(x, .8, z, 1, F.nevoa); if (u.gelos.length && q < DT * 10) po(x, .6, z, 1, F.gelo); if (u.venenos.length && q > 1 - DT * 12) po(x, 2.2, z, 1, F.veneno); if (u.mudo > 0 && q < DT * 10) po(x, 3, z, 1, F.magia); if (u.canal && q < DT * 30) po(x, .3, z, 1, F.brilho); if (voa && q < DT * 8) po(x, y, z, 1, F.brilho);
  }
  for (const p of J.js) for (const w of [...p.wisps, ...p.dourados]) { if (meu !== 'elfo' && !J.fim && !J.ve('troll', w)) continue; const [x, y, z, k] = M.ondeWisp(w); if (!perto(x, z)) continue; l.push([P.nota(w), P.mod('wisp'), c2(x), c2(y), c2(z), c2((hora * 1.6 + w.id) % 6.283), c2(w.ouro ? 1.1 : .8 + w.nv * .035), 0, 0, w0 + (w.ouro ? 4 : Math.min(7, w.nv - 1)), w.hp < w.vida ? c3(w.hp / w.vida) : -1, .9, .8, meu === 'elfo' ? 0 : 1, 0, 0, .4]); if (vivo) { const s = Math.random(); if (s < DT * (w.ouro ? 4 : 1.5)) M.po(x, y, z, 1, w.ouro ? F.ouro : F.brilho); else if (!w.ouro && k === 1 && s < DT * 3) M.po(w.x + (x - w.x) * .5, 1.2, w.z + (z - w.z) * .5, 2, F.lasca); } }
  return l;
}
// a base do Troll: a cabana no meio e as cinco lojas, cada uma virada para onde está no mapa original
const frenteDe = q => { const t = J.M.toca; return q.k === 'cabana' ? 0 : Math.atan2(t.x - q.x, t.z - q.z); };
function obras(vivo) {
  const l = [], meu = eu.lado, corT = cores.indexOf(C.COR_TROLL[0]);
  J.M.toca.casas.forEach((q, i) => { const [m, h] = C.MODELO_TROLL[q.k]; l.push([-1 - i, P.mod(m, q.k === 'cabana' ? Math.min(5, J.cabana) : 4), c2(q.x), 0, c2(q.z), c3(frenteDe(q)), c3(q.n * L * .56 / h), 1, 1, corT, -1, 0, 0, 0, 0, aba === q.k ? c2(q.n * .95 + .4) : 0]); });
  for (const b of J.obras) {
    if (!(meu === 'elfo' || J.fim || agora.has(b))) continue; const [m, v, h] = C.modelo(b.k, b.nv), fere = b.hp < b.vida * .999 && !b.obra, veio = b.k === 'mina' && !b.obra && meu === 'elfo', e = b.obra > 0 ? .3 + .7 * (1 - b.obra / b.dur) : 1, f = b.sobe ? 1 - b.sobe.falta / b.sobe.dur : b.obra ? 1 - b.obra / b.dur : 0;
    l.push([P.nota(b), P.mod(m, v), c2(b.x), 0, c2(b.z), b.k === 'muro' ? c3(viraMuro(b)) : 0, c3(b.n * L * .49 / h), c2(e), 1, cor(b.p), fere ? c2(b.hp / b.vida) : f ? c2(f) : veio ? c2(b.tem / J.nivel(b).tem) : -1, b.k === 'torre' || b.n > 3 ? 4.8 : 3.4, b.n > 3 ? 2.6 : 1.8, fere ? meu === 'elfo' ? 0 : 1 : 2, b.duro > 0 ? 2 : J.t - b.ult < .18 ? 1 : 0, b === sel ? c2(b.n * .95 + .4) : 0]);
    if (vivo && perto(b.x, b.z)) { const q = Math.random(); if (b.obra > 0 && q < DT * 8) M.po(b.x, .3, b.z, 1, F.poeira); if (b.hp < b.vida * .4 && q < DT * 5) M.po(b.x, 1.6, b.z, 1, F.fumaca); }
  }
  return l;
}
function tiros(vivo) {
  const l = []; for (const f of J.voo) { const q = f.q; if (q === 'raio' || f.k > 1) continue; const k = Math.max(0, f.k), x = f.x + (f.v.x - f.x) * k, z = f.z + (f.v.z - f.z) * k, g = Math.min(20, f.nv) * .04; if (!perto(x, z)) continue;
    if (q === 'flecha' || q === 'espinho') l.push([P.id(f), 'flecha', c2(x), c2(2.9 - 1.2 * k), c2(z), '#ffffff', c2(1.2 + g)]);
    else { const y = 2.2 - .6 * k + Math.sin(k * Math.PI) * 1.6; l.push([P.id(f), q === 'pedra' ? 'pedra' : 'magia', c2(x), c2(y), c2(z), { pedra: '#8a8c90', gelo: '#8fdcff', veneno: '#8fe83a', acido: '#ffb13d' }[q], c2(.8 + g)]); if (vivo && q !== 'pedra' && Math.random() < DT * 16) M.po(x, y, z, 1, q === 'gelo' ? F.gelo : q === 'acido' ? F.faisca : F.veneno); } }
  return l;
}
function mm() {
  lembrar(); const l = [], t = J.M.toca, casa = (b, c, borda = '') => l.push([c2(b.x), c2(b.z), b.n * 1.4 + 1, c, 1, borda]); l.push([c2(t.x), c2(t.z), 9, '#a0342c', 1, '#ffb0a0']); for (const b of lembra.values()) casa(b, b.cor);
  for (const b of J.obras) if (b.k !== 'mina' && (J.fim || J.ve(eu.lado, b))) casa(b, b.p.cor); for (const q of J.luz) if (q.lado === eu.lado) l.push([c2(q.x), c2(q.z), 8, '#fff6b0', 2, '']);
  for (const p of [...J.js].sort((a, b) => (a === eu) - (b === eu))) { const u = p.u; if (u.morto || !(J.fim || J.ve(eu.lado, u))) continue; l.push([c2(u.x), c2(u.z), p === eu ? 10 : u.k === 'troll' ? 10 : 7, p === eu ? '#ffffff' : p.lado === 'troll' ? '#ff5a45' : p.cor, p === eu || u.k === 'troll' ? 2 : 0, '']); } return l;
}
// o quadriculado: só um pedaço em volta da câmera, refeito quando ela anda ou algo muda
let livCache = ['', null];
function quadros() {
  const m = J.M, q = 8, w = 80, h = 56, x = Math.round((M.vista.x / L - w / 2) / q) * q, z = Math.round((M.vista.z / L - h / 2) / q) * q, c = [x, z, J.versao].join(); if (livCache[0] === c) return livCache[1];
  let t = ''; for (let j = z; j < z + h; j++) for (let i = x; i < x + w; i++) t += i < 0 || j < 0 || i >= m.W || j >= m.H || m.t[j * m.W + i] === MATA ? 0 : J.quadroLivre(i, j) ? 1 : 2; livCache = [c, { x, z, w, h, cel: L, t }]; return livCache[1];
}
function guiaMapa() {
  const m = [], g = M.chao(), ob = ehObra(plano), anel = (x, z, r, c, f = .5) => m.push([c2(x), c2(z), c2(r), c, f, 0, .97]), redondo = v => Math.round(v * 5) / 5;
  if (papel === 'troll' && !eu.u.morto && !J.fim) { const u = eu.u, d = b => (b.x - u.x) ** 2 + (b.z - u.z) ** 2; for (const b of J.perigo(u, u.x, u.z, 7).torres.sort((a, b) => d(a) - d(b)).slice(0, 3)) { const r = J.alcance(b); anel(b.x, b.z, r, '#ff4a30', d(b) < r * r ? .8 : .4); } }
  if (sel && sel.k === 'torre' && !ob) anel(sel.x, sel.z, J.alcance(sel), '#fff0b0'); if (selW) { const [x, , z] = M.ondeWisp(selW); m.push([redondo(x), redondo(z), .9, '#ffd23a', .9, 0, .75]); const a = g && !selW.ouro && arvoreEm(g); if (a) m.push([c2((a.i + 1) * L), c2((a.j + 1) * L), 1.6, '#7dff6a', .9, 0, .8]); }
  if (papel === 'elfo' && (plano === 'muro' || !minhas('muro').length && J.t < 180)) for (const c of J.M.clareiras) for (const [i, j] of c.muros) if (perto(i * L, j * L) && J.quadroLivre(i, j)) m.push([c2((i + 1) * L), c2((j + 1) * L), 1.5, '#ffd84a', .45, 1, 0]);
  if (plano && !ob && g && plano !== 'cacar') { const D = plano.startsWith('usa:') ? ITENS[eu.bolsa[+plano.slice(4)]?.k] || {} : MAGIAS[papel][plano]; if (D.alc) anel(redondo(eu.u.x), redondo(eu.u.z), D.alc * U, '#bfe8ff', .35); if (D.raio) anel(g.x, g.z, D.raio * U, '#9dff8a', .6); }
  if (!ob) return m.length ? { marcas: m } : null; const r = { marcas: m, livres: quadros(), ok: 1 }; if (!g) return r;
  const c = canto(g), x = c2((c.i + c.n / 2) * L), z = c2((c.j + c.n / 2) * L), [mod, v, h] = C.modelo(plano, plano === 'mina' ? minaNv : 1); if (plano === 'torre') anel(x, z, ALC(1), '#fff0b0');
  return Object.assign(r, { alvo: [c.i, c.j, c.i + c.n, c.j + c.n], ok: J.cabe(plano, c.i, c.j, c.n, eu) ? 1 : 0, mod: P.mod(mod, v), x, z, rot: plano === 'muro' ? c3(viraMuro({ x, z })) : 0, esc: c3(c.n * L * .49 / h) });
}
// um botão pronto para o painel: custo no formato de curto()
const botao = (id, t, q, custo, ruim, on) => { const [a, m] = P.preco(custo); return { id, t, a, m, nv: '', ok: ruim || J.fim ? 0 : 1, on: on ? 1 : 0, ...q }; };
// a ficha do que está escolhido, com os botões dela
function dadosFicha() {
  if (J.fim) return null; const certo = performance.now() < vender, b = sel, del = nome => botao('vender', 'Del', { ic: 'moeda', cor: '#ff9a6b' }, certo ? 'Mesmo?' : nome);
  if (selS !== null && eu.bolsa[selS]) { const k = eu.bolsa[selS].k, I = ITENS[k], casa = J.naToca(eu); return { t: I.n, x: '', r: 'Clique noutro espaço para trocar de lugar.', item: { ...doItem(k, 'Vende por '), uso: '', frase: '' }, l: C.dadosItem(k), larg: 110, bt: [...(I.usa ? [botao('usar', '', { img: I.img }, 'Usar', eu.bolsa[selS].cd > 0)] : []), botao('vender', 'Del', { ic: 'moeda', cor: '#ff9a6b' }, curto(I.ouro, I.madeira), !casa)] }; }
  if (papel !== 'elfo') return null;
  if (plano === 'mina') return { t: 'Mina de Ouro', x: `Escolha o nível e clique onde quer pôr. Cada uma gasta um Wisp Dourado: você tem [b]${eu.dourados.length}[/b].`, l: [], larg: 82, col: 5, bt: OBRAS.mina.nv.map((q, i) => ({ ...botao('mina:' + (i + 1), '', { img: foto('mina', i + 1) }, curto(q.ouro, q.madeira), porqueMina(i + 1), minaNv === i + 1), nv: String(i + 1) })) };
  if (selW) { const w = WISPS[selW.nv - 1], n = selW.nv >= 8 && WISPS[selW.nv]; if (selW.ouro) return { t: 'Wisp Dourado', x: `Some em [b]${relogio(Math.max(0, selW.ate - J.t))}[/b] se não virar uma mina.`, l: [], larg: 118, bt: [botao('mina:' + minaNv, 'Y', { img: foto('mina', minaNv) }, 'Pôr mina')] }; return { t: w.n, x: `${selW.colhe ? 'Colhe' : 'Voando para a árvore. Vai colher'} [b]${dec(w.colhe * J.vel, 3)}[/b] de madeira por segundo${selW.ate < 1e8 ? `, por mais ${relogio(Math.max(0, selW.ate - J.t))}` : ''}. Clique numa árvore para mudar o lugar dele.`, l: [['Vida', `${fmt(Math.ceil(selW.hp))} de ${fmt(selW.vida)}`]], larg: 118, bt: [...(n ? [botao('wispSobe', 'G', { ic: 'estrela', cor: '#ffd84a' }, curto(n.ouro, 0), falta(n.ouro))] : []), del('Soltar')] }; }
  if (!b) return null; const meu = b.p === eu;
  if (b.k === 'trab') { const n = TRABALHADORES[b.nv - 1], q = meu && proxTrab(); return { t: n.n, x: meu ? 'Conserta sozinho. O botão direito manda ele a outro lugar.' : `De ${b.p.nome}.`, l: [['Vida', `${fmt(Math.ceil(b.hp))} de ${fmt(b.vida)}`], ['Conserta', n.conserta + '% por segundo']], larg: 118, bt: meu ? [botao('trabSobe', 'G', { ic: 'estrela', cor: '#ffd84a' }, q ? curto(...q.sobe) : 'máximo', porqueTrab()), botao('dispensa', '', { ic: 'volta', cor: '#ff9a6b' }, certo ? 'Mesmo?' : 'Dispensar')] : [] }; }
  const n = J.nivel(b), vias = meu ? J.vias(b) : [], bt = [], nat = meu && b.k === 'natureza' && !b.obra, gui = meu && b.k === 'guilda' && !b.obra, l = [['Vida', `${fmt(Math.ceil(b.hp))} de ${fmt(b.vida)}`], ...dadosDe(b.k, n).filter(([x]) => !['Vida', 'Demora', 'Tem', 'Antifeed'].includes(x))];
  if (b.k === 'mina') l.push(['Resta', fmt(Math.max(0, Math.ceil(b.tem))) + ' de ouro']); if (n.mana) l.push(['Antifeed', b.seco > J.t ? `sem ouro por ${Math.ceil(b.seco - J.t)} s` : `${Math.floor(b.mana / n.mana * 100)}%`]); if (b.sobe) l.push(['Virando', `${OBRAS[b.k].nv[b.sobe.v - 1].n}, em ${Math.ceil(b.sobe.falta)} s`]); if (!meu) l.push(['De', b.p.nome]);
  if (gui && eu.treina) l.push(['Treinando', `${TRABALHADORES[eu.treina.nv - 1].n}, em ${Math.ceil(eu.treina.falta)} s`]);
  vias.forEach(([v, q], i) => bt.push({ ...botao('via:' + v, i ? String(i + 1) : 'G', { img: foto(b.k, v) }, curto(q.ouro, q.madeira), porqueVia(b, v)), nv: q.n.replace(/^\D+/, '') })); if (nat) { bt.push({ ...botao('dourado', '', { ic: 'wisp', cor: '#ffc23a' }, curto(0, C.DOURADO.madeira), porqueDourado()), nv: 'ouro' }); for (let i = 1; i < 9; i++) bt.push({ ...botao('w:' + i, String(i), { ic: 'wisp', cor: corWisp(i) }, curto(WISPS[i - 1].ouro, 0), porqueWisp(i)), nv: String(i) }); }
  if (gui) for (let i = 1; i < 18; i += 4) bt.push({ ...botao('treina:' + i, String((i + 3) / 4), { ic: 'martelo', cor: '#9dff8a' }, curto(TRABALHADORES[i - 1].ouro, 0), porqueTreinar(i)), nv: String((i + 3) / 4) });
  if (meu) bt.push(del('+' + fmt(Math.floor(b.gasto * C.VENDA)))); else bt.push(botao('consertar', '', { ic: 'martelo', cor: '#9dff8a' }, 'Consertar')); return { t: n.n, x: poderes(n).join('\n'), l, larg: bt.length > 4 ? 78 : bt.length > 2 ? 90 : 118, col: bt.length > 4 ? 5 : 0, bt };
}
const GRUPO = { obras: 'Construções', bolsa: 'Itens', mad: 'Base e madeira', magias: 'Magias' };
// os 6 espaços, no formato que o painel de qualquer jogo entende
const bolsa = () => eu.bolsa.map((q, v) => { const I = q && ITENS[q.k]; return { id: 's:' + v, t: String(v + 1), vazio: I ? 0 : 1, item: 1, img: I ? I.img : '', a: I && q.cd > 0 ? Math.ceil(q.cd) + ' s' : '', m: '', nv: '', ok: I && !(q.cd > 0) ? 1 : 0, on: selS === v || plano === 'usa:' + v ? 1 : 0, h: I && q.cd > 0 ? c2(q.cd / J.recarga(eu, I.cd)) : 0 }; });
function loja() {
  if (!aba || eu.lado !== 'troll' || J.fim) return null; const q = LOJAS[aba], casa = J.naToca(eu);
  return { t: q.n, x: casa ? 'A loja devolve o preço todo de um item vendido.' : 'Volte para a sua base para comprar.', abas: NL.map(k => ({ id: 'loja:' + k, n: LOJAS[k].n, img: ITENS[ABA[k]].img, on: k === aba ? 1 : 0 })), bt: q.itens.map(k => { const I = ITENS[k]; return botao('it:' + k, '', { item: 1, img: I.img }, curto(I.ouro, I.madeira), porqueItem(k), eu.bolsa.some(s => s && s.k === k)); }) };
}
function painelHud() {
  hud(); const elfo = papel === 'elfo', troll = eu.lado === 'troll', u = eu.u, so = [], ca = escolhendo(), t = J.t;
  const um = c => {
    if (c.g === 'obras') { const l = minhas(c.k), b = unica(c.k), v = b && viaDe(b), n = b ? v && v[1] : OBRAS[c.k].nv[c.k === 'mina' ? minaNv - 1 : 0]; return { ...botao(c.id, c.t, { img: foto(c.k, Math.max(c.k === 'mina' ? minaNv : 1, ...l.map(b => b.nv))) }, n ? curto(n.ouro, n.madeira) : 'máximo', porque(c.k), plano === c.k), nv: b ? String(J.nivel(b).nv) : l.length ? 'x' + l.length : '' }; }
    const ic = { ic: c.ic, cor: COR_IC[c.ic] || '#d09010' }; if (c.k === 'mad') return { ...botao(c.id, c.t, ic, troll ? '' : (c.q < 0 ? '+' : '') + fmt(J.precoMadeira(c.q)), porqueMad(c.q)), nv: (c.q > 0 ? '+' : '−') + Math.abs(c.q) };
    if (c.k === 'trab') { const n = proxTrab(); return { ...botao(c.id, c.t, ic, eu.trab ? n ? curto(...n.sobe) : 'máximo' : eu.treina ? Math.ceil(eu.treina.falta) + ' s' : 'treinar', eu.trab ? '' : minhas('guilda')[0] ? '' : 'x', sel && sel === eu.trab), nv: eu.trab ? String(eu.trab.nv) : '' }; }
    if (c.k === 'cabana') { const n = J.NIVEIS[J.cabana]; return { ...botao(c.id, c.t, ic, n ? curto(n.ouro, n.madeira) : 'máximo', porqueCabana()), nv: String(J.cabana) }; } if (c.k === 'loja') return botao(c.id, c.t, ic, 'loja', '', !!aba); if (c.k === 'cacar') return botao(c.id, c.t, ic, 'andar', '', plano === 'cacar');
    const D = MAGIAS[papel][c.k], q = D.cargas && u.cargas && u.cargas[c.k], cd = q ? q.n ? 0 : q.t : u.cds[c.k] || 0; return { ...botao(c.id, c.t, ic, cd > 0 ? Math.ceil(cd) + ' s' : 'pronta', porqueMag(c.k), plano === c.k), nv: q ? 'x' + q.n : '', h: cd > 0 && D.cd ? c2(Math.min(1, cd / D.cd)) : 0 };
  }, sub = { obras: eu.obras.length ? `${eu.obras.length} de pé` : '', mad: troll ? J.pertoDaCabana(eu) ? '' : 'só na base' : J.maior(eu, 'mercador') ? '' : 'pede o Mercador' };
  const gr = ['obras', 'mad', 'magias'].map(g => ({ id: g, nome: g === 'mad' && elfo ? 'Madeira' : GRUPO[g], sub: sub[g] || '', bt: CMD.filter(c => c.g === g).map(um) })).filter(g => g.bt.length); if (troll) gr.unshift({ id: 'bolsa', nome: GRUPO.bolsa, sub: J.naToca(eu) ? 'loja aberta' : '', col: 3, bt: bolsa() });
  if (!J.fim) { if (!seguir) so.push({ id: 'seguir', t: '', ic: 'alvo', cor: '#8fd6ff', a: 'Espaço', m: '', nv: '', ok: 1 }); const b = elfo && muroFraco(), v = b && viaDe(b); if (b) so.push(botao('reforcar', 'F', { ic: 'muralha', cor: '#c9b48a' }, v ? curto(v[1].ouro, v[1].madeira) : 'máximo', porqueB(b))); }
  const rec = [['ouro', fmt(eu.ouro), eu.renda ? `+${fmt(eu.renda)}/s` : '', 'd:ouro']]; if (papel !== 'fada') rec.push(['madeira', fmt(eu.madeira), eu.rendaM ? `+${dec(eu.rendaM, 2)}/s` : '', 'd:madeira']);
  return { rec, tempo: t < C.TROLL.solta ? [Math.ceil(C.TROLL.solta - t) + ' s', 'Troll solto em'] : [relogio(t), ''], ba_topo: topo, gr, so, fi: dadosFicha(), loja: loja(), gu: ca ? [`Escolha em [b]${Math.max(0, Math.ceil(eu.escolher - t))} s[/b], ou o jogo escolhe por você.`, 0] : frase[0] ? [P.rico(frase[0]), frase[1] ? 1 : 0] : null,
    ca: ca ? { t: 'Você foi pego. Volte como…', dp: 0, l: opcoes().map((q, i) => ({ ...q, r: `${q.r} · tecla ${i + 1}` })) } : null, ba: P.balao(), pl: placar ? tabela() : null, mm: mm(), fim: telaFim ? { t: telaFim[0], x: telaFim[1], tab: tabela() } : null };
}
function plantar() {   // árvores e pedras
  const m = J.M, { W, H } = m, n = n3, itens = [], G = W + 14, plantada = new Map(), tema = m.D.tema, copas = COPAS[tema], bota = (k, x, z, s, a) => itens.push([k, c2(x), 0, c2(z), c2(a % 6.283), c2(s)]), toca = (x, z) => m.toca.casas.some(q => Math.abs(q.x - x) < q.n * .9 && Math.abs(q.z - z) < q.n * .9);
  const cabe = (i, j, x, z) => { for (let b = -2; b <= 2; b++) for (let a = -2; a <= 2; a++) { const q = plantada.get((j + b) * G + i + a); if (q && (q[0] - x) ** 2 + (q[1] - z) ** 2 < 5.4) return false; } return true; };
  for (const { i, j } of m.arvores) bota('te_arvore', (i + 1) * L, (j + 1) * L, 1.02 + n(i, 3, j) * .16, i * 5 + j);
  for (let j = -6; j < H + 6; j++) for (let i = -6; i < W + 6; i++) { if (tipo((i + .5) * L, (j + .5) * L) !== MATA) continue; const q = (j + 9) * 997 + i, x = (i + .5 + (n(q, 1, 1) - .5) * .5) * L, z = (j + .5 + (n(q, 2, 1) - .5) * .5) * L; if (toca(x, z) || !cabe(i, j, x, z)) continue; plantada.set(j * G + i, [x, z]); const dentro = [[-1, 0], [1, 0], [0, -1], [0, 1]].every(([a, b]) => tipo(x + a * L, z + b * L) === MATA); bota(copas[Math.floor(n(q, 7, 7) * copas.length)], x, z, (dentro ? 1.05 : .74) + n(q, 4, 4) * (dentro ? .6 : .22), q); }
  for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const q = j * W + i, k = m.t[q], x = (i + .2 + n(q, 1, 9) * .6) * L, z = (j + .2 + n(q, 2, 9) * .6) * L; if (k === ESTRADA && n(q, 5, 2) > .985) bota('lt_pedra', x, z, .28 + n(q, 6, 2) * .25, q); else if (k === CLAREIRA && n(q, 5, 4) > .92) bota(n(q, 6, 4) > .75 && tema !== 'neve' ? 'lt_flor' : 'lt_tufo', x, z, .4 + n(q, 7, 4) * .3, q); }
  return itens;
}
function abrir(o) {
  J = C.novo(o.net || { mapa: o.mapa, elfos: o.elfos, trolls: o.trolls, vel: o.vel, dif: o.dif, bots: true, jogadores: [{ nome: o.nome, lado: o.lado ? 'troll' : 'elfo' }], semente: o.semente }); anda = o.net ? P.passos(J, o.net) : null; eu = J.js[J.meu]; const m = J.M, { W, H, LX, LZ } = m, tema = m.D.tema;
  M = P.mundo(); M.vista = { x: eu.u.x, z: eu.u.z, d: 39, vd: 39 }; M.chao = () => P.req.r ? { x: P.req.r[0], z: P.req.r[1] } : null; const raio = M.raio; M.raio = (a, b) => raio([a.x, a.z], [b.x, b.z]); M.neblina = (i, j) => i < 0 || j < 0 || i >= W || j >= H ? 0 : alvo[j * W + i];
  M.ondeWisp = w => { const k = prende((J.t - w.sai) / Math.max(.1, w.chega - w.sai)), a = hora * 1.4 + w.id * 2.4, r = w.ouro ? .35 : 1.7; return [w.dx + (w.x + Math.sin(a) * r - w.dx) * k, 1.7 + Math.sin(a * 1.7) * .3 + (1 - k) * 1.6, w.dz + (w.z + Math.cos(a) * r - w.dz) * k, k]; };
  alvo = new Uint8Array(W * H); visto = new Uint8Array(W * H).fill(eu.lado === 'elfo' ? 1 : 0); if (eu.lado === 'troll') for (let i = 0; i < visto.length; i++) if (m.t[i] === ESTRADA || m.t[i] === TOCA) visto[i] = 1;
  agora = new Set(); olhou = -9; nevVelha = ''; hora = 0; pausa = false; seguir = true; minaNv = 1; vender = 0; naLoja = false; ultAtaque = -99; escolheu = false; placar = false; alvoB = null; ultObra = ultGuia = ''; ultSegue = -2; livCache = ['', null]; uiT = 0; topo.length = 0; lembraDe = null; telaFim = null;
  cores = [...J.js.map(p => p.cor), ...C.COR_TROLL, ...C.CORES, '#9dffd0', ...COR_WISP]; w0 = cores.length - 8; cor = p => { const i = cores.indexOf(p.cor); return i < 0 ? p.i : i; };
  papel = ''; montarPainel(); if (J.fim) acabou(); else if (!o.net?.passo) msg(eu.lado === 'troll' ? 'Você é o Troll. Pegue todos os Elfos.' : 'Você é um Elfo. Ache uma base e feche a entrada antes que o Troll seja solto.', 'bom');
  const B = 8, terra = (x, z) => { const t = tipo(x + (n3(Math.floor(x * 1.6), 1, Math.floor(z * 1.6)) - .5) * .9, z + (n3(Math.floor(z * 1.6), 2, Math.floor(x * 1.6)) - .5) * .9); return CHAO[t] ?? t; }, itens = plantar(), nev = olhar();
  return { dt: DT, cores, meu: eu.i, mapa: { chao: P.grade(-B, -B, LX + B, LZ + B, .8, terra), tons: VIVO[tema], barranco: BARRANCO[tema], ceu: CEU[tema], itens, setores: 1, vista: [c2(eu.u.x), c2(eu.u.z), 39, 20, 56], lim: [6, 6, LX - 6, LZ - 2], mini: [0, 0, LX, LZ] }, hud: painelHud(), nev, segue: segueQuem(), ob: obras(false), u: gente(false), p: [] };
}
let ultObra = '', ultGuia = '', ultSegue = -2;
const segueQuem = () => ultSegue = seguir && eu.u ? P.nota(eu.u) : -1;
function tecla(m) {
  const k = m.k; if (k === ' ') { seguir = true; return; } if (k === 'S') return ordena({ t: 'parar' }); if (k === 'Delete') return comando('vender'); if (/^\d$/.test(k)) {
    const n = +k || 10; if (escolhendo()) { const q = opcoes()[n - 1]; if (q) escolherPapel(q.v); return; } if (eu.lado === 'troll') { if (n <= eu.bolsa.length) { const q = eu.bolsa[n - 1]; if (q && ITENS[q.k].usa) usar(n - 1); else espaco(n - 1); } return; }
    if (papel !== 'elfo') return; if (plano === 'mina') return comando('mina:' + n); if (!sel || sel.p !== eu || !ehObra(sel.k)) return; if (sel.k === 'natureza') { if (n < 9) comando('w:' + n); } else if (sel.k === 'guilda') { if (n < 6) comando('treina:' + (n * 4 - 3)); } else { const v = J.vias(sel)[n - 1]; if (v) comando('via:' + v[0]); } return;
  }
  if (k === 'G') { if (selW) return comando('wispSobe'); if (sel && sel.k === 'trab') return comando('trabSobe'); const v = sel && ehObra(sel.k) && sel.p === eu && viaDe(sel); if (v) comando('via:' + v[0]); return; } const c = CMD.find(c => c.t === k); if (c || k === 'F' && papel === 'elfo') comando(c ? c.id : 'reforcar');
}
function atender(m) {
  if (m.v) { M.vista.x = m.v[0]; M.vista.z = m.v[1]; M.vista.vd = m.v[2]; } if (m.solta) seguir = false; if (m.sobre !== undefined) alvoB = m.sobre ? { dataset: { [m.sobre[0] === 'c' ? 'c' : 'dica']: m.sobre.slice(2) } } : null; const r = { t: m.t };
  switch (m.t) {
    case 'q': { P.passa(m.dt); hora += m.dt; if (anda) anda(m.net || []); else for (let i = 0; i < m.n; i++) J.passo(); const n = olhar(); if (n) r.nev = n; eventos(); uiT += m.dt; r.u = gente(true); r.p = tiros(true); if (uiT > .15) { uiT = 0; r.hud = painelHud(); } const s = obras(true), h = JSON.stringify(s); if (h !== ultObra) { ultObra = h; r.ob = s; } break; }
    case 'cmd': comando(m.k); break; case 'carta': { const q = opcoes()[m.i]; if (q) escolherPapel(q.v); break; }
    case 'clique': if (m.b === 2) { if (m.mini) { if (!J.fim) ir({ x: m.x, z: m.z }); } else if (plano) plano = null; else agir(); } else clicou(m.shift); break;
    case 'tecla': if (m.k === 'L') r.menu = 1; else tecla(m); break; case 'esc': if (!cancela()) r.menu = 1; break; case 'placar': placar = !!m.liga; break; case 'pausa': pausa = !!m.liga; break;
  }
  if (m.t !== 'q') r.hud = painelHud(); { const g = guiaMapa(), h = JSON.stringify(g); if (h !== ultGuia) { ultGuia = h; r.guia = g; } } { const a = ultSegue, b = segueQuem(); if (a !== b) r.segue = b; } r.cur = plano ? 'mira' : ''; return r;
}
module.exports = { abrir, pedido: atender, get J() { return J; }, get eu() { return eu; }, get plano() { return plano; }, get sel() { return sel; } };
