// A lógica da partida do Pimp My Peon: a mesma do navegador (painel, ordens, avisos, balões), falando com o Godot pela ponte.js.
const Muralhas = require('./muralhas.js');
const Sim = require('./pimpa.js'), Equipes = require('./equipes.js'), Protocolo = require('./protocolo.js'), P = require('./ponte.js'), { $, som, msg, flutua, performance, setTimeout, Rede, toque, esc, cartao, c2, c3 } = P;
const { RACAS, CLASSES, LOJA, TALENTOS, MAX_TAL, SUPER, ESPERA_PODER, CARTAS } = Sim, dec = n => Math.round(n).toLocaleString('pt-BR');
let J = null, M = null, eu = null, sel = new Set(), pausa = false, veloc = 1, uiT = 0, modoClique = null, placar = false;
const I = new Proxy({}, { get: (_, k) => k }), innerWidth = 1600, matchMedia = () => ({ matches: false }), Pausa = { rever() { } };
const ICL = { guerreiro: 'arma', arqueiro: 'arco', mago: 'cajado', invocador: 'alma', ladino: 'adaga', sacerdote: 'maca', guardiao: 'escudo', engenheiro: 'chave', bombardeiro: 'bomba' };
const poe = (t, v) => t.replace('{}', String(v).replace('.', ','));
const GRUPOS = { peao: ['Peão', '#7fd05a'], base: ['Base', '#f0a04a'], skills: ['Skills', '#c6a5ff'], acoes: ['Ações', '#ff8a6b'] };
const CMD = [
  ['peao', 'arma', 'Q', 'Arma', '#dfe7ec'], ['peao', 'elmo', 'W', 'Elmo', '#b9c4cd'], ['peao', 'escudo', 'E', 'Escudo', '#ff9a6b'], ['peao', 'costas', 'R', 'Asas', '#c79bff'], ['peao', 'luvas', 'T', 'Luvas', '#ffcf7a'],
  ['base', 'mina', 'N', 'Mina', '#ffd84a'], ['base', 'comida', 'D', 'Tropa', '#b5e06a'], ['base', 'torre', 'V', 'Torres', '#d8c3a0'], ['base', 'fogueira', 'H', 'Fogueira', '#ff9a3c'],
  ['skills', 's-raca', '1', 'Raça', '#ffd84a'], ['skills', 's-classe', '2', 'Classe', '#8fe08a'], ['skills', 's-poder', '3', 'Poder', '#ff9a3c'], ['skills', 's-critico', '4', 'Crítico', '#8fd6e8'], ['skills', 's-roubo', '5', 'Sangue', '#ff7a6b'], ['skills', 's-super', '6', 'Super', '#ffd84a'],
  ['soltos', 'carta', 'C', 'Cartinha', '#ffd84a'], ['soltos', 'poder', 'X', 'Poder', '#ff9a3c'], ['soltos', 'super', 'Z', 'Super Peão', '#ffd84a'], ['acoes', 'atacar', 'A', 'Atacar', '#ff7a6b'], ['acoes', 'todos', 'F1', 'Todos', '#e9d3a8'], ['acoes', 'parar', 'S', 'Parar', '#e9d3a8'], ['acoes', 'recuar', 'G', 'Recuar', '#e9d3a8'], ['acoes', 'base', 'B', 'Ver base', '#e9d3a8'], ['acoes', 'enc', 'Y', 'Reunir', '#ff7a6b']
].map(([g, k, t, nome, cor, cls]) => ({ g, k, t, nome, cor, cls, i: I[k.replace('s-', '')] }));
const talDe = k => k === 'raca' ? eu.R.talento : k === 'classe' ? eu.K.talento : k === 'poder' ? [eu.R.poder[0] + ' melhor'] : k === 'super' ? ['Super Peão melhor'] : TALENTOS[k];
function comando(k) {
  if (!J || !eu.vivo || pausa) return;
  if (LOJA[k]) { if (!J.comprar(eu, k)) { const n = eu.up[k]; som('nao'); msg(!J.temVaga(eu, k) ? 'Suas torres já caíram.' : 'Falta ' + (eu.ouro < LOJA[k].custo(n)[0] ? 'ouro' : 'madeira') + '.', 'ruim'); } }
  else if (k.startsWith('s-')) { if (!J.talento(eu, k.slice(2))) { som('nao'); msg(eu.pontos ? 'Essa skill já está no máximo.' : 'Sem pontos. Derrube inimigos para subir de nível.', 'ruim'); } }
  else if (k === 'super') { if (!J.chamarSuper(eu)) { som('nao'); msg(eu.cdSuper > 0 ? `Super Peão volta em ${Math.ceil(eu.cdSuper)} s.` : 'Falta ouro.', 'ruim'); } }
  else if (k === 'poder') { if (!J.poder(eu)) { som('nao'); msg(eu.cdPoder > 0 ? `${eu.R.poder[0]} volta em ${Math.ceil(eu.cdPoder)} s.` : 'Nenhum inimigo por perto.', 'ruim'); } }
  else if (k === 'carta') { adiada = !adiada; cartaAte = 0; }
  else if (k === 'atacar') { modoClique = 'atk'; msg((toque() ? 'Toque' : 'Clique') + ' aonde a tropa deve ir lutando.'); }
  else if (k === 'enc') { modoClique = 'enc'; msg('Clique onde os peões novos devem se juntar.'); }
  else ({ todos: () => sel.clear(), parar: () => { J.parar(meus()); sel.clear(); }, recuar, base: irBase })[k]();
  hud();
}
const RAR = Sim.AURAS.map(a => [a.nome, a.cor]), IC = { afiado: 'arma', casca: 'elmo', pressa: 'costas', maos: 'luvas', casa: 'comida', veio: 'mina', regen: 'fogueira', tesouro: 'mina', reforco: 'todos', muralha: 'escudo', sangria: 'roubo', golpe: 'critico', espinhos: 'atacar', cacador: 'raca', vigia: 'torre', folego: 'poder', ferreiro: 'arma', demolidor: 'garagem', furia: 'poder', redemoinho: 'recuar', gigante: 'super' };
let adiada = false, ofertas = 0, cartaAte = 0;   // cartaAte: segura o painel até o servidor confirmar a escolha
function cartas() {
  const n = eu.ofertas.length, o = eu.ofertas[0]; if (n > ofertas) adiada = false; ofertas = n; const ve = !!o && eu.vivo && !adiada && performance.now() > cartaAte && $('fim').hidden, c = $('cartas'), h = ve ? o.join() + n : '';
  if (ve && c.dataset.h !== h) { c.dataset.h = h; c.dataset.desde = performance.now(); } c.hidden = !ve; if (!ve) c.dataset.h = ''; $('c-carta').hidden = !(o && adiada);
}
function pegarCarta(k) { if (!k || $('cartas').hidden || pausa || performance.now() - $('cartas').dataset.desde < 450) return; if (J.escolher(eu, k)) { cartaAte = performance.now() + (Rede.ativa ? 700 : 0); $('cartas').hidden = true; $('cartas').dataset.h = ''; } hud(); }
const DIFS = ['Os adversários recebem menos recursos.', 'Disputa justa.', 'Os adversários recebem mais recursos e usam poderes com frequência.', 'Os adversários recebem 65% mais recursos, reagem rápido e priorizam jogadores.'];
const DICAS = { ouro: ['Ouro', 'Vem de inimigos derrubados, dos Trogloditas do mapa, de baús e, sozinho, da sua base. A Mina, no grupo Base, aumenta essa parte.'], madeira: ['Madeira', 'Vem junto com o ouro: de inimigos derrubados e, sozinha, da sua base. A Mina, no grupo Base, aumenta essa parte.'], tropa: ['Tropa', 'Peões vivos e o limite. Aumente o limite com o Alojamento, no grupo Base.'], tempo: ['Tempo de partida', 'No fim do tempo começa a ruína: todas as construções desmoronam aos poucos.'], placar: ['Placar', 'Mostra ou esconde quem está vivo e quantos inimigos cada um derrubou.'], menu: ['Menu', 'Som, sair e continuar. Contra o computador, também pausa.'], pausa: ['Pausa', 'Para o jogo para todos. Qualquer um pode pausar, e qualquer um pode continuar. Tecla P.'], mini: ['Minimapa', 'Clique para olhar outro lugar. Botão direito manda a tropa para lá. Losango dourado: Trogloditas. Caveira na cor da aura do chefe. Baú turquesa: capture a área.'], nivel: ['Nível', 'A barra enche quando você derruba inimigos. Cada nível dá um ponto para gastar em Skills.'] };
function explica(c, d) {
  if (d) { const [q, v] = d.split(':'); if (q === 'raca') { const r = RACAS[v]; return cartao(r.nome, '', r.frase, [['Talento', r.talento[0]], ['Poder', r.poder[0]]]); } if (q === 'classe') { const r = CLASSES[v]; return cartao(r.nome, '', r.frase, [['Habilidade', r.talento[0]], ['Luta', r.alc ? 'de longe' : 'de perto']]); } if (q === 'carta') return cartao(CARTAS[v].nome, '', CARTAS[v].texto, [['Raridade', RAR[CARTAS[v].r][0]], J && eu.cartas[v] > 1 && ['Você tem', eu.cartas[v]]]); if (q === 'dif') return cartao(['Manso', 'Normal', 'Bravo', 'Mogador'][v], '', DIFS[v]); return cartao(DICAS[q][0], '', DICAS[q][1], [q === 'ouro' && J && ['Entra sozinho', Math.round(eu.st.renda * 60) + ' por minuto'], q === 'madeira' && J && ['Entra sozinha', Math.round(eu.st.rendaM * 60) + ' por minuto'], q === 'tempo' && J && ['Ruína', 'aos ' + J.ruinaEm / 60 + ' min']]); }
  if (!J) return ''; const cmd = CMD.find(q => q.k === c), t = cmd.t, l = LOJA[c], S = eu.st;
  if (l) { const n = eu.up[c], [o, m] = l.custo(n);
    return cartao(l.nome, t, (J.unificado && l.grupo === 'base' ? 'Melhoria do time. ' : '') + l.texto, [['Nível', String(n)], n && ['Agora', l.valor(n, eu.cartas)], ['Próximo', l.valor(n + 1, eu.cartas)], ['Preço', `${dec(o)} de ouro${m ? ` e ${dec(m)} de madeira` : ''}`]], !J.temVaga(eu, c) ? 'Suas torres já caíram.' : eu.ouro < o ? `Faltam ${Math.ceil(o - eu.ouro)} de ouro.` : eu.madeira < m ? `Faltam ${Math.ceil(m - eu.madeira)} de madeira.` : ''); }
  if (c.startsWith('s-')) { const k = c.slice(2), n = eu.tal[k], max = n >= MAX_TAL, falta = max ? '' : eu.pontos ? '' : 'Sem pontos. Derrube inimigos para subir de nível.', nivel = ['Nível', `${n} de ${MAX_TAL}`], preco = max ? null : ['Preço', '1 ponto'];
    if (k === 'poder') { const P = eu.R.poder, f = n => `${poe(P[1], P[2](n))} Recarrega em ${dec(ESPERA_PODER(n) * .8 ** eu.cartas.folego)} s.`; return cartao(talDe(k)[0], t, f(n), [nivel, !max && ['Próximo', `${poe(P[1].match(/\{\}(%| s| esqueletos)/)[0], P[2](n + 1))}, recarga ${dec(ESPERA_PODER(n + 1) * .8 ** eu.cartas.folego)} s`], preco], falta); }
    if (k === 'super') { const f = n => `${dec(SUPER.vida(n) * 10) / 10}× a vida, ${SUPER.dura(n)} s`.replace('.', ','); return cartao(talDe(k)[0], t, 'O gigante aguenta mais, bate mais forte e fica mais tempo.', [nivel, ['Agora', f(n)], !max && ['Próximo', f(n + 1)], preco], falta); }
    const T = talDe(k); return cartao(T[0], t, (T[2](n) ? '' : 'Com 1 ponto: ') + poe(T[1], T[2](n) || T[2](1)), [nivel, !max && ['Próximo', String(T[2](n + 1)).replace('.', ',') + (/\{\}%/.test(T[1]) ? '%' : '')], preco], falta); }
  if (c === 'super') return cartao('Super Peão', t, `Chama um gigante com ${String(+S.sVida.toFixed(1)).replace('.', ',')} vezes a vida de um peão, por ${S.sDura} s.`, [['Preço', SUPER.ouro + ' de ouro'], ['Recarga', SUPER.espera + ' s']], eu.cdSuper > 0 ? `Volta em ${Math.ceil(eu.cdSuper)} s.` : eu.ouro < SUPER.ouro ? `Faltam ${Math.ceil(SUPER.ouro - eu.ouro)} de ouro.` : '');
  if (c === 'carta') return cartao('Cartinha', t, 'Abre as três opções de recompensa.');
  if (c === 'poder') return cartao(eu.R.poder[0], t, poe(eu.R.poder[1], S.pod), [['Preço', 'De graça'], ['Recarga', dec(S.espera) + ' s']], eu.cdPoder > 0 ? `Volta em ${Math.ceil(eu.cdPoder)} s.` : '');
  return cartao(...{ atacar: ['Atacar até o ponto', t, 'Aperte e escolha o lugar: a tropa vai até lá lutando com quem aparecer no caminho. Sem isso, ela só obedece e anda.'], todos: ['Escolher todos', t, 'Solta a escolha: as próximas ordens valem para a tropa inteira.'], parar: ['Parar', t, 'Os peões escolhidos param e defendem o lugar.'], recuar: ['Recuar', t, 'Volta correndo para a garagem, sem lutar, para se curar.'], base: ['Ver base', t, 'Leva a câmera até a sua garagem.'], enc: ['Ponto de encontro', t, 'Escolha onde os peões que nascem vão esperar.'] }[c]);
}
let alvoB = null;
function balao() { const b = $('balao'), h = J ? explica(alvoB.c, alvoB.d) : ''; b.hidden = !h; b.innerHTML = h; b.deTela = false; }
function espia() {
  const b = $('balao'); b.hidden = true; if (!P.req.r) return; const a = alvoEm(null, true) || alvoEm(null, false) || J.equipes && alvoEm(null, 'aliado'); if (!a) return;
  const p = a.p, nome = esc(p.nome), S = p.st, lado = !J.equipes || p.selvagem ? '' : J.amigo(p, eu) ? ', do seu time' : `, do ${nomeTime(p)}`, vida = ['Vida', `${Math.max(1, Math.ceil(a.hp))} de ${Math.round(a.max)}`], h = a.tipo ? cartao(a.tipo === 'torre' ? 'Torre' : 'Garagem', '', p === eu.base ? (J.unificado ? 'Da base do seu time.' : 'É sua.') : `De ${nome} (${p.R.um} ${p.K.nome})${lado}.`, [vida, ['Defesa', `−${dec((1 - 1 / p.def) * 100)}% de dano`], a.tipo === 'torre' && ['Ataque', 'nível ' + p.up.torre], p === eu.base && ['Reforço', p.reforco + ' melhorias']]) : p.selvagem ? cartao(p.R.um, '', p.chefe ? 'Aura ' + RAR[a.raridade][0] + '. Quem mais bater ganha uma carta dessa raridade.' : 'Mora no mapa. Derrube para ganhar ouro.', [vida, ['Dano', dec(S.dano * Sim.AURAS[a.raridade || 0].dano)], ['Armadura', dec(S.arm)]]) : cartao(a.super ? 'Super Peão' : a.extra ? 'Ajudante' : p.R.um + ' ' + p.K.nome, '', p.eu ? 'Da sua tropa.' : `Da tropa de ${nome}${lado}.`, [vida, ['Dano', dec(S.dano * (a.super ? S.sDano : 1))], ['Armadura', dec(S.arm)]]);
  b.innerHTML = h; b.hidden = false; b.deTela = true;
}
const curto = n => n < 1000 ? String(n) : (n / 1000).toFixed(n < 1e4 ? 1 : 0).replace('.', ',') + 'k';
const escreve = (e, t) => { if (e.textContent !== t) e.textContent = t; };
function dica() { if (!eu || !J) return; const n = sel.size; escreve($('h-acoes'), n ? `${n} ${n > 1 ? 'peões escolhidos' : 'peão escolhido'}` : 'ordens para todos'); }
function hud() {
  if (!J) return; const n = J.conta(eu), S = eu.st, s = Math.floor(J.t), temPonto = eu.vivo && eu.pontos > 0;
  escreve($('t-ouro'), String(Math.floor(eu.ouro))); escreve($('t-renda'), '+' + Math.round(S.renda * 60) + '/min'); escreve($('t-mad'), String(Math.floor(eu.madeira))); escreve($('t-rendam'), '+' + Math.round(S.rendaM * 60) + '/min'); escreve($('t-tropa'), n + '/' + S.cap); $('t-tropa').parentNode.classList.toggle('cheio', n >= S.cap);
  escreve($('t-tempo'), Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0')); escreve($('t-vivos'), J.equipes ? new Set(J.js.filter(p => p.vivo).map(p => p.time)).size + ' de ' + J.equipes.length + ' times' : J.js.filter(p => p.vivo).length + ' de ' + J.n + ' vivos');
  escreve($('h-peao'), `Dano ${dec(S.dano)}, vida ${S.vida}, armadura ${dec(S.arm)}`); escreve($('h-base'), eu.vivo ? `Garagem ${Math.ceil(eu.gar.hp)} de ${eu.gar.max}` : 'Garagem no chão'); escreve($('h-skills'), eu.pontos ? `${eu.pontos} ${eu.pontos > 1 ? 'pontos' : 'ponto'} para gastar` : 'nível ' + eu.nivel); $('g-skills').classList.toggle('tem', temPonto);
  $('i-xp').style.width = eu.xp / Sim.XP(eu.nivel) * 100 + '%';
  for (const c of CMD) { const b = $('c-' + c.k), q = b.querySelector('small'), em = b.querySelector('em'), l = LOJA[c.k]; let ok = eu.vivo, h = 0, tx = '';
    if (l) { const lv = eu.up[c.k]; const [o, m] = l.custo(lv); tx = m ? `${curto(o)} <u>+${curto(m)}</u>` : curto(o); ok = J.podeComprar(eu, c.k); escreve(em, lv ? String(lv) : ''); }
    else if (c.g === 'skills') { const lv = eu.tal[c.k.slice(2)]; ok = temPonto && lv < MAX_TAL; tx = `<span class="pip">${Array.from({ length: MAX_TAL }, (_, n) => `<i class="${n < lv ? 'on' : ''}"></i>`).join('')}</span>`; }
    else if (c.k === 'super') { h = eu.cdSuper / SUPER.espera; tx = h ? Math.ceil(eu.cdSuper) + ' s' : SUPER.ouro + ' ouro'; ok = !h && eu.ouro >= SUPER.ouro && eu.vivo; }
    else if (c.k === 'carta') { tx = 'Escolher'; }
    else if (c.k === 'poder') { h = eu.cdPoder / S.espera; tx = h ? Math.ceil(eu.cdPoder) + ' s' : 'Pronto'; ok = !h && eu.vivo; }
    if (q.dataset.h !== tx) { q.innerHTML = tx; q.dataset.h = tx; } b.classList.toggle('pode', ok); b.classList.toggle('nao', !ok); b.firstChild.style.setProperty('--h', Math.min(1, h) * 100 + '%'); }
  if (!$('placar').hidden) $('placar').innerHTML = tabela();
  $('soltos').hidden = !eu.vivo; cartas(); dica(); if (alvoB) balao(alvoB); else espia();
}
const nomeTime = p => 'Time ' + (p.time + 1);
const linha = p => ({ cor: p.cor, eu: p.eu ? 1 : 0, fora: p.vivo ? 0 : 1, c: [p.nome, p.R.um + ' ' + p.K.nome, String(p.mortes)] }), emOrdem = l => l.slice().sort((a, b) => (a.lugar || 0) - (b.lugar || 0) || b.mortes - a.mortes);
function tabela() {
  const cab = ['Jogador', 'Tropa', 'Derrubou']; if (!J.equipes) return { cab, l: emOrdem(J.js).map(linha) }; const pontos = l => l.reduce((a, p) => a + p.mortes, 0);
  return { cab, l: J.equipes.map(t => J.js.filter(p => p.time === t)).sort((a, b) => (a[0].lugar || 0) - (b[0].lugar || 0) || pontos(b) - pontos(a)).flatMap(l => [{ time: 1, cor: Sim.CORES[l[0].time], fora: l.some(p => p.vivo) ? 0 : 1, c: [nomeTime(l[0]) + (J.amigo(l[0], eu) ? ' (o seu)' : ''), '', String(pontos(l))] }, ...emOrdem(l).map(linha)]) };
}
const meus = () => { for (const u of sel) if (u.morto) sel.delete(u); return sel.size ? [...sel] : J.tropa(eu); };
// a ordem vale para todos; com peões escolhidos, só para eles, e a escolha se desfaz para o próximo clique valer para todos de novo
let ultUs = [], toques = [];
function marcar(x, z, cor, foco) { M.marca(x, z, cor, foco); toques.push({ x, z, cor, t: performance.now() }); }
function ordem(x, z, tipo, foco, us = meus()) { if (!eu.vivo || pausa) return; us = us.filter(u => !u.morto); if (!us.length) return; J.ordenar(us, x, z, tipo, foco); ultUs = us; sel.clear(); dica(); marcar(x, z, foco ? '#ff2414' : tipo === 'mov' ? '#4dff3a' : '#ff8a14', foco); som('ordem'); }
function clicou(p) { if (modoClique === 'enc') { J.encontro(eu, p.x, p.z); marcar(p.x, p.z, '#ffd84a'); } else if (modoClique === 'atk') ordem(p.x, p.z, 'atk'); modoClique = null; }
const recuar = () => { ordem(eu.x + eu.dx * 4.5, eu.z + eu.dz * 4.5, 'mov'); msg('Recuar!'); };
function alvoEm(_, quem) {
  const serve = p => quem === true ? p === eu : quem === 'aliado' ? p !== eu && J.amigo(p, eu) : !J.amigo(p, eu), m = P.sob(u => u.s && !u.morto && serve(u.p), 34); if (m) return m; const g = P.req.r;
  if (g) for (const p of J.bases) if (serve(p) && p.vivo) for (const b of p.predios) if (b.vivo && Math.hypot(b.x - g[0], b.z - g[1]) < b.r + .9) return b; return null;
}
const irBase = () => { M.vista.x = eu.x + eu.dx * 2; M.vista.z = eu.z + eu.dz * 2; }, irTropa = () => { const u = meus(); if (u.length) { M.vista.x = u.reduce((a, q) => a + q.x, 0) / u.length; M.vista.z = u.reduce((a, q) => a + q.z, 0) / u.length; } };
function eventos() {
  const F = M.F, v = M.vista, volume = e => Math.max(0, 1 - Math.hypot(e.x - v.x, e.z - v.z) / 26);
  for (const e of J.ev) { const n = e.x !== undefined ? volume(e) : 1, meu = e.p === eu;
    switch (e.t) {
      case 'golpe': if (n) { M.po(e.x, e.pr ? 1.5 : 1.1, e.z, e.cr ? 7 : 3, e.cr ? F.crit : F.golpe); if (!e.pr) M.po(e.x, 1, e.z, 2, F.sangue); som('golpe', n * .8); if (e.cr && e.u.p === eu) flutua(e.x, e.z, dec(e.d) + '!', '#ff9a4a'); } break;
      case 'morte': if (n) { M.po(e.x, .8, e.z, 8, F.sangue); M.po(e.x, .2, e.z, 4, F.poeira); som('morte', n * .8); } break;
      case 'ouro': if (meu && e.v > 0) { flutua(e.x, e.z, '+' + e.v); som('ouro', .5); } break;
      case 'chamado': if (n) { M.onda(e.x, e.z, 2.4, '#7dffb0', .6); M.po(e.x, .8, e.z, 14, F.alma); som('poder', n * .35); } break; case 'bencao': if (n) M.po(e.x, 1.2, e.z, 3, F.cura); break;
      case 'esquiva': if (n) M.po(e.x, 1, e.z, 3, F.nevoa); break;
      case 'levanta': M.po(e.x, .6, e.z, 9, F.alma); break; case 'some': M.po(e.x, .8, e.z, 7, F.nevoa); break; case 'nasce': if (n) M.po(e.x, .3, e.z, 4, F.poeira); break;
      case 'compra': if (meu) { som('compra'); if (eu.up[e.k] === 1 && e.k === 'costas') msg('Capa nova! Mais níveis viram asas.', 'bom'); if (LOJA[e.k].grupo === 'base' && Sim.FASES.includes(eu.up[e.k])) msg({ torre: 'Torres, muralha e estacas maiores, e entradas mais estreitas.', fogueira: 'A fogueira cresceu.', mina: 'A mina cresceu.', comida: 'A sua garagem cresceu.' }[e.k], 'bom'); } M.equipar(e.p); break;
      case 'talento': if (meu) { som('compra'); hud(); } break;
      case 'nivel': if (meu) { som('nivel'); msg('Nível ' + eu.nivel + '! Gaste o ponto em Skills (1 a 6).', 'bom'); } break;
      case 'super': M.onda(e.x, e.z, 4, '#ffd84a', .8); M.po(e.x, 1.5, e.z, 26, F.faisca); som('poder', n); if (meu) msg('Super Peão chegou!', 'bom'); break;
      case 'poder': { const cor = { anjo: '#ffdf91', orc: '#ff5a3a', goblin: '#ffb52e', morto: '#6ff5da', anao: '#c9cdd2', troll: '#6dff8a', mino: '#e0b070', demonio: '#ff7a1a', elfo: '#9be08a', humano: '#ffe27a' }[e.p.raca]; M.onda(e.x, e.z, 7, cor, .8); if (n || meu) som('poder', Math.max(n, meu ? .7 : 0)); const f = { anjo: F.faisca, troll: F.cura, morto: F.alma, mino: F.poeira, anao: F.nevoa, elfo: F.nevoa, orc: F.grito, humano: F.faisca }[e.p.raca]; if (f) J.un.forEach(u => { if (u.p === e.p && !u.morto) M.po(u.x, .9, u.z, 5, f); }); break; }
      case 'boom': M.po(e.x, .5, e.z, 14, F.fogo); M.po(e.x, .5, e.z, 9, F.faisca); M.po(e.x, .4, e.z, 5, F.fumaca); M.onda(e.x, e.z, e.R * 1.3, '#ffb040', .35); som('boom', n * .6); break;
      case 'ataque': if (e.p === eu.base) { som('ataque'); msg('Sua base está sendo atacada!', 'ruim'); M.onda(e.x, e.z, 5, '#ff4a32', 1); } else if (J.equipes && J.amigo(e.p, eu)) msg('A base de ' + e.p.nome + ', do seu time, está sendo atacada!', 'ruim'); break;
      case 'queda': M.po(e.x, 1.5, e.z, 26, F.fumaca); M.po(e.x, 1, e.z, 22, F.fogo); M.po(e.x, 1, e.z, 16, F.faisca); som('queda', Math.max(.2, n)); if (e.b.p === eu.base && e.b.tipo === 'torre' && eu.vivo) msg('Você perdeu uma torre.', 'ruim'); break;
      case 'mobs': M.onda(e.x, e.z, 4, '#ffd23a', .8); M.po(e.x, .6, e.z, 22, F.fumaca); if (Math.hypot(e.x - eu.x, e.z - eu.z) < 45) msg('Trogloditas apareceram perto da sua base. Derrube e ganhe ouro.', 'bom'); break;
      case 'chefe': msg('Brutamontes com aura ' + RAR[e.raridade][0].toLowerCase() + '! Quem mais bater escolhe uma carta.', 'ruim'); som('poder', .8); M.onda(e.x, e.z, 6, RAR[e.raridade][1], 1); M.po(e.x, 1, e.z, 24, F.fumaca); break;
      case 'chefeMorto': M.po(e.x, 1.5, e.z, 40, F.ouro); M.po(e.x, 1.5, e.z, 30, F.faisca); M.onda(e.x, e.z, 7, '#ffd84a', .9); if (e.p) msg(meu ? 'Você derrubou o Brutamontes! Escolha uma cartinha.' : e.p.nome + ' derrubou o Brutamontes e ganhou uma cartinha.', meu ? 'bom' : ''); som(meu ? 'vitoria' : 'boom', meu ? .6 : n); break;
      case 'pisao': M.po(e.x, .3, e.z, 26, F.poeira); M.onda(e.x, e.z, 5, '#e0b070', .45); som('boom', n); break;
      case 'carta': M.equipar(e.p); if (meu) { som('nivel'); msg(e.k.startsWith('up:') ? '+1 nível em ' + LOJA[e.k.slice(3)].nome + '!' : 'Cartinha: ' + CARTAS[e.k].nome + '.', 'bom'); } break;
      case 'bau': msg(e.b.raro ? 'Baú de melhorias! Fique 5 s no círculo turquesa para capturar.' : 'Apareceu um baú no mapa.'); break; case 'pegou': M.po(e.b.x, .8, e.b.z, 24, F.ouro); if (meu) { msg('Baú aberto: ' + e.b.o + ' de ouro e ' + e.b.m + ' de madeira.', 'bom'); som('nivel'); } break;
      case 'ruina': msg('Hora da ruína! Todas as construções estão desmoronando.', 'ruim'); som('ataque'); break;
      case 'fora': if (e.p === eu.base) perdeu(e.de); else { msg(e.p.nome + ' (' + e.p.R.nome + ') caiu' + (e.de ? (e.de === eu ? ' para você!' : ' para ' + e.de.nome + '.') : '.'), e.de === eu ? 'bom' : J.equipes && J.amigo(e.p, eu) ? 'ruim' : ''); } break;
      case 'fim': if (J.amigo(e.p, eu)) venceu(); else if (J.equipes) { if (eu.vivo === false && !(eu.caiu > 0 && performance.now() - eu.caiu < 1600)) painel(nomeTime(e.p) + ' venceu', `Seu time ficou em ${eu.lugar}º lugar, em ${$('t-tempo').textContent}.`, false); } else if (eu.vivo === false && $('fim').hidden) { painel(e.p.nome + ' venceu', 'Com os ' + e.p.R.nome + ', em ' + $('t-tempo').textContent + '.', false); } break;
    } }
  J.ev.length = 0;
}
function painel(t, x, ver) { $('pausa').hidden = $('balao').hidden = true; pausa = !!Rede.pausada; $('f-tit').textContent = t; $('f-txt').textContent = x; $('f-tab').innerHTML = tabela(); $('f-ver').hidden = !ver; $('fim').hidden = false; $('f-denovo').focus(); }
function venceu() { const j = J; som('vitoria'); hud(); setTimeout(() => J === j && painel(J.equipes ? 'Seu time venceu!' : 'Você venceu!', J.equipes ? `O ${nomeTime(eu)} ficou de pé. Você derrubou ${eu.mortes} inimigos, em ${$('t-tempo').textContent}.` : `Os ${eu.R.nome} ficaram de pé com ${eu.mortes} inimigos derrubados, em ${$('t-tempo').textContent}.`, false), 1500); }
function perdeu(de) { const j = J; eu.caiu = performance.now(); som('derrota'); hud(); setTimeout(() => J === j && !(J.fim && J.amigo(J.fim, eu)) && painel(!J.equipes ? `Você ficou em ${eu.lugar}º lugar` : eu.lugar ? `Seu time ficou em ${eu.lugar}º lugar` : 'Sua garagem caiu, mas o time continua', `${de ? de.nome + ' (' + de.R.nome + ') derrubou sua garagem' : 'Sua garagem desmoronou'}. Você derrubou ${eu.mortes} inimigos.`, !J.fim), 1500); }

/* ---- o que o Godot desenha ---- */
const cor = p => p.selvagem ? -1 : J.js.indexOf(p), DT = 1 / 30, F = P.F, faixa = p => { const u = p.up, s = u.arma + u.elmo + u.escudo + u.costas + u.luvas; return s >= 20 ? 3 : s >= 5 ? 2 : 1; }, visual = n => Math.min(5, Sim.fase(n));
const modelo = u => u.p.selvagem ? 'pm_' + u.p.raca : u.alma ? 'pm_espirito' : `pm_${u.p.raca}_${u.p.classe}_${faixa(u.p)}`;
function gente(vivo) {
  const l = [], v = M.vista, vx = v.vd * 1.55 + 6, vz = v.vd * .95 + 9;
  for (const u of J.un) {
    if (Math.abs(u.x - v.x) > vx || Math.abs(u.z - v.z) > vz) continue; const S = u.p.st, i = P.nota(u); let pose = 0, f = 0;
    if (u.morto) { pose = 3; f = c2(u.morto); } else if (u.cd > 0 && (u.golpe || (u.alvo && !u.anda))) { pose = 2; f = c2(1 - u.cd / S.atk); } else if (u.anda) pose = 1;
    const fx = u.p.fx, meu = u.p === eu, r = Math.random(), x = u.x, z = u.z;
    if (vivo && !u.morto) { if (u.fogo > 0 && r < DT * 14) M.po(x, 1, z, 1, F.fogo); if (fx.fumaca > 0 && r < DT * 16) M.po(x, .9, z, 1, F.nevoa); if (fx.bencao > 0 && r < DT * 8) M.po(x, 1.1, z, 1, F.faisca); if (fx.grito > 0 && r < DT * 7) M.po(x, 1.2, z, 1, F.grito); if (u.super && r < DT * 9) M.po(x, 1.5, z, 1, F.magia); if (u.atord > 0 && r < DT * 9) M.po(x, 2.2, z, 1, F.golpe); }
    l.push([i, P.mod(modelo(u)), c2(x), 0, c2(z), c2(u.rot), c2(u.s * (1 - Math.max(0, u.nasc) * 2)), pose, f, cor(u.p), u.morto ? -1 : c2(u.hp / u.max), c2(2.5 * u.s + (u.p.chefe ? 1.2 : 0)), u.p.chefe ? 4.2 : u.super ? 1.9 : .85, meu ? 0 : u.p.selvagem ? 2 : J.amigo(u.p, eu) ? 3 : 1, u.flash > .3 ? 1 : fx.pedra > 0 && !u.morto ? 2 : u.extra && !u.super && !u.morto ? 3 : 0, sel.has(u) ? 1 : 0, c2(u.r)]);
  }
  return l;
}
function obras(vivo) {
  const l = [], poe = (o, k, m, nv, x, z, r, e, s, co, hp = -1, by = 0, bw = 0, bk = 0, ex = 1) => { if (!o['_' + k]) o['_' + k] = {}; l.push([P.nota(o['_' + k]), P.mod(m, nv), c2(x), 0, c2(z), c3(r), c2(e), c3(s), c3(ex), co, hp, by, bw, bk, 0]); };
  for (const p of J.bases) {
    const c = cor(p), g = Math.atan2(p.dx, p.dz), pe = p.vivo ? 1 : .12, lado = p === eu.base ? 0 : J.amigo(p, eu) ? 3 : 1;
    for (const b of p.predios) { const t = b.tipo === 'torre'; poe(b, 'b', p.raca + (t ? '_torre' : '_sede'), t ? visual(p.up.torre) : visual(p.up.comida), b.x, b.z, g, t ? b.r * .5 : b.r * .27, b.vivo ? 1 : .14, c, b.vivo && b.hp < b.max ? c3(b.hp / b.max) : -1, t ? 5.6 : 6.8, t ? 2.2 : 4.4, lado); if (vivo && b.vivo && b.hp < b.max * .5 && Math.random() < .16) M.po(b.x, t ? 3.6 : 3.4, b.z, 1, Math.random() < .5 ? F.fogo : F.fumaca); }
    poe(p, 'fog', 'pm_fogueira', visual(p.up.fogueira), p.x + p.dx * (J.unificado ? 5.7 : 4.9), J.unificado ? p.z : p.z - p.dz * 3.6, 0, .75, pe, c); poe(p, 'mina', p.raca + '_garimpo', visual(p.up.mina), p.x - p.dx * (J.unificado ? 5.7 : 5.2), J.unificado ? p.z : p.z - p.dz * 2.4, g, .42, pe, c);
    const ab = Sim.ABERTURA(p.up.torre), L = Sim.MURO - ab, n = Math.max(1, Math.round(L / 3)), tam = L / n, nv = visual(p.up.torre); let q = 0;
    const muro = Muralhas.modelo(p.raca), altura = pe * Muralhas.altura(p.raca, nv), largura = tam / Muralhas.largura(p.raca, nv);
    for (const s of [1, -1]) for (const t of [1, -1]) { for (let i = 0; i < n; i++) { const a = ab + (i + .5) * tam; poe(p, 'm' + q++, muro, nv, p.x + s * a, p.z + t * Sim.MURO, t > 0 ? 0 : Math.PI, 1, altura, c, -1, 0, 0, 0, largura); poe(p, 'm' + q++, muro, nv, p.x + t * Sim.MURO, p.z + s * a, t * Math.PI / 2, 1, altura, c, -1, 0, 0, 0, largura); }
      if (p.estaca) for (let d = Sim.MURO + 1.4; d <= p.estaca; d += 1.8) for (let a = ab + .8; a < Sim.MURO + .6; a += 1.9) { poe(p, 'e' + q++, 'pm_estaca', nv, p.x + s * a, p.z + t * d, t > 0 ? 0 : Math.PI, 1, pe, c); poe(p, 'e' + q++, 'pm_estaca', nv, p.x + t * d, p.z + s * a, t * Math.PI / 2, 1, pe, c); } }
  }
  for (const b of J.baus) poe(b, 'b', 'pm_bau', 1, b.x, b.z, 9, b.raro ? 1 : .7, 1, -1, b.raro && b.progresso ? b.progresso : -1, 3, 3);
  if (eu.vivo) l.push([P.nota(eu.enc), -1, c2(eu.enc.x), 0, c2(eu.enc.z), 0, 1, 1, 1, cor(eu), -1, 0, 0, 0, 0]);
  return l;
}
function tiros(vivo) {
  const l = []; for (const f of J.voo) { if (f.k < 0) continue; const a = f.v ? [f.v.x, f.v.z] : [f.ax, f.az], x = f.x + (a[0] - f.x) * f.k, z = f.z + (a[1] - f.z) * f.k, s = Math.sin(f.k * 3.14);
    const [t, y, c, e] = f.t === 'flecha' ? ['flecha', 1.2 + s * .9, '#ffffff', 1] : f.t === 'magia' ? ['magia', 1.2 + s * .3, '#6fc4ff', 1] : f.t === 'alma' ? ['magia', 1.2 + s * .3, '#7dffb0', 1] : f.t === 'tiro' ? ['magia', 3.6 - f.k * 2.6, '#ffc84a', .9] : f.t === 'bomba' ? ['bomba', 1 + s * 2.6, '#2a2a2e', 1.2] : ['meteoro', 12 * (1 - f.k) + .4, '#ff6a1e', 1.5];
    l.push([P.id(f), t, c2(x), c2(y), c2(z), c, e]); if (vivo && f.t === 'bomba' && Math.random() < .4) M.po(x, y + .3, z, 1, F.fogo); if (vivo && t === 'meteoro') M.po(x, y, z, 2, F.fogo); } return l;
}
function mm() {
  const l = []; for (const p of J.bases) if (p.vivo) for (const b of p.predios) if (b.vivo) l.push([c2(b.x), c2(b.z), b.tipo === 'torre' ? 4.5 : 10, p.cor, 1, p === eu.base ? '#ffffff' : J.amigo(p, eu) ? '#8cc8ff' : '']);
  for (const u of J.un) if (!u.morto && !u.p.selvagem) l.push([c2(u.x), c2(u.z), u.super ? 7.5 : 4, u.p.cor, 0, '']); for (const u of J.un) if (!u.morto && u.p.selvagem) l.push([c2(u.x), c2(u.z), u.p.chefe ? 13 : 7, u.p.chefe ? RAR[u.raridade][1] : '#ffcf5c', u.p.chefe ? 3 : 2, '']); for (const b of J.baus) l.push([c2(b.x), c2(b.z), b.raro ? 10 : 7, b.raro ? '#2effed' : '#ffcf5c', 1, '']);
  return l;
}
function marcas() {
  const l = [], pulso = Math.sin(J.t * 4);
  for (const u of J.un) if (u.p.chefe && !u.morto) {
    const c = RAR[u.raridade][1], r = 3.4 + pulso * .16;
    l.push([u.x, u.z, r, c, .26 + pulso * .08, 0, 0], [u.x, u.z, r, c, .96, 0, .89],
      [u.x, u.z, r + .35, c, .64, 0, .96]);
  }
  for (const b of J.baus) if (b.raro) {
    const c = b.disputa ? '#ff5648' : '#2effed', r = Sim.CAPTURA.raio;
    l.push([b.x, b.z, r, c, .18, 0, 0], [b.x, b.z, r, c, .95, 0, .94]);
    if (b.progresso) l.push([b.x, b.z, r * b.progresso, c, .46, 0, 0]);
  }
  return l;
}
function recompensa(k) {
  if (k.startsWith('up:')) {
    const id = k.slice(3), item = LOJA[id];
    return { n: item.nome, r: 'Nível ' + eu.up[id] + ' → ' + (eu.up[id] + 1), cor: '#129d93', x: item.texto, ic: CMD.find(c => c.k === id).i };
  }
  const q = CARTAS[k];
  return { n: q.nome, r: RAR[q.r][0], cor: RAR[q.r][1], x: q.texto, ic: IC[k] };
}
function painelHud() {
  $('b-placar').hidden = true; $('placar').hidden = true; hud(); const g = {}; for (const k in GRUPOS) g[k] = { id: k, nome: GRUPOS[k][0], cor: GRUPOS[k][1], sub: k === 'peao' ? $('h-peao').textContent : k === 'base' ? $('h-base').textContent : k === 'skills' ? $('h-skills').textContent : $('h-acoes').textContent, bt: [] };
  const soltos = []; for (const c of CMD) { const e = { ic: c.k === 's-classe' ? ICL[eu.classe] : c.i }, b = $('c-' + c.k); if (c.g === 'skills') { e.pip = [eu.tal[c.k.slice(2)], MAX_TAL]; e.a = ''; } if (c.k === 'super') e.h = c3(eu.cdSuper / SUPER.espera); if (c.k === 'poder') e.h = c3(eu.cdPoder / eu.st.espera); if (c.k === 'atacar') e.on = modoClique === 'atk' ? 1 : 0; if (c.k === 'enc') e.on = modoClique === 'enc' ? 1 : 0; const q = P.bt(c, e); if (c.g === 'soltos') { if (!b.hidden && eu.vivo) soltos.push(q); } else g[c.g].bt.push(q); }
  const o = eu.ofertas[0];
  return { rec: [['ouro', $('t-ouro').textContent, $('t-renda').textContent, 'd:ouro'], ['madeira', $('t-mad').textContent, $('t-rendam').textContent, 'd:madeira'], ['tropa', $('t-tropa').textContent, '', 'd:tropa']], xp: [eu.nivel, c3(eu.xp / Sim.XP(eu.nivel))], tempo: [$('t-tempo').textContent, $('t-vivos').textContent], gr: [g.peao, g.base, g.skills, g.acoes], so: soltos,
    ca: $('cartas').hidden ? null : { t: (o[0].startsWith('up:') ? 'Baú conquistado! Escolha +1 nível' : 'Escolha uma cartinha') + (eu.ofertas.length > 1 ? ` (${eu.ofertas.length} esperando)` : ''), dp: 1, l: o.map(recompensa) },
    mi: Object.keys(CARTAS).filter(k => eu.cartas[k]).map(k => ['d:carta:' + k, IC[k], RAR[CARTAS[k].r][1], eu.cartas[k]]), ba: P.balao(), pl: placar ? tabela() : null, mm: mm(), sel: sel.size, fim: $('fim').hidden ? null : { t: $('f-tit').textContent, x: $('f-txt').textContent, ver: $('f-ver').hidden ? 0 : 1, tab: tabela() } };
}
let primeiro = true;
// online: as mesmas funções das regras, só que pedindo ao servidor
function pedir() {
  const eu = J.js[J.meu], manda = m => P.sai.push(m), quais = us => us.length === J.tropa(eu).length ? undefined : us.map(u => u.id);
  J.ordenar = (us, x, z, tipo, foco) => manda({ t: 'ordem', x, z, m: tipo === 'mov' ? 1 : 0, i: quais(us), f: foco ? foco.tipo ? [foco.p.i, foco.p.predios.indexOf(foco)] : foco.id : undefined });
  J.parar = us => manda({ t: 'parar', i: quais(us) }); J.encontro = (p, x, z) => { p.enc = { x, z }; manda({ t: 'encontro', x, z }); };
  J.comprar = (p, k) => { if (!J.podeComprar(p, k)) return false; manda({ t: 'comprar', k }); return true; };
  J.talento = (p, k) => { if (!p.vivo || !p.pontos || p.tal[k] >= MAX_TAL) return false; manda({ t: 'talento', k }); return true; };
  J.escolher = (p, k) => { if (!p.vivo || !p.ofertas.length || !p.ofertas[0].includes(k)) return false; manda({ t: 'carta', k }); return true; };
  J.chamarSuper = p => { if (!p.vivo || p.cdSuper > 0 || p.ouro < SUPER.ouro) return false; manda({ t: 'super' }); return true; };
  J.poder = p => { if (!p.vivo || p.cdPoder > 0) return false; manda({ t: 'poder' }); return true; };
}
// cada pacote do servidor vira um passo da tela
function chegou(l, dt) {
  for (const m of l) { if (m.t === 'nao') { som('nao'); msg('Nenhum inimigo por perto.', 'ruim'); } if (!m.b) continue; const b = Buffer.from(m.b, 'base64'); Protocolo.aplicar(J, Protocolo.abrir(b.buffer.slice(b.byteOffset, b.byteOffset + b.length)), primeiro); primeiro = false; } Protocolo.enfeitar(J, dt);
}
function abrir(o) {
  const times = o.equipes ? Equipes.escalar({ equipes: o.equipes, bots: true, semBots: o.semBots, gente: [{ time: o.meu }] }) : undefined;
  const nJogadores = times ? times.length : o.n;
  const bases = o.unificado && times ? new Set(times).size : nJogadores;
  J = Sim.novo(o.net ? o.net : { raca: o.raca, classe: o.classe, mapa: Object.hasOwn(Sim.MAPAS, o.mapa) && Sim.BASES(o.mapa) >= bases ? o.mapa : Sim.mapaPara(bases), unificado: o.unificado, n: nJogadores, dif: o.dif, semente: o.semente, times });
  primeiro = true; if (o.net) { J.meu = o.net.meu; pedir(); } eu = J.js[J.meu || 0]; for (const p of J.js) p.eu = p === eu; if (!o.net) eu.nome = o.nome || 'Você'; M = P.mundo(); sel.clear(); pausa = false; modoClique = null; adiada = false; ofertas = 0; cartaAte = 0; alvoB = null; placar = false; M.vista = { x: eu.x + eu.dx * 2, z: eu.z + eu.dz * 2, d: 34, vd: 34 };
  msg('Clique com o botão direito no chão para mandar a tropa.', 'bom'); msg('Você tem 1 ponto para gastar em Skills.');
  const X0 = J.LX + 26, Z0 = J.LZ + 26, n = P.ruido;
  // terra só nas bases e nas clareiras; entre elas é tudo mato (os caminhos seguem livres de árvore)
  const terra = (x, z) => { let t = 0; for (const p of J.bases) { const d = Math.max(Math.abs(x - p.x), Math.abs(z - p.z)) + Math.min(Math.abs(x - p.x), Math.abs(z - p.z)) * .18; if (d < 11) t = Math.max(t, (9.6 + Math.sin(x * 1.1 + z) * .5 - d) * .9 + .5); } for (const [a, b] of J.clareiras) t = Math.max(t, (4.6 + Math.sin(x * 1.3 + z * .9) * .6 - Math.hypot(x - a, z - b)) * .7 + .2);
    return t > .5 ? 1 : 0; };
  const itens = [], arv = (x, z, s, i) => itens.push(['lt_floresta' + (1 + Math.floor(n(i, 3, 7) * 3)), c2(x), 0, c2(z), c2(n(i, 1, 1) * 6.28), c2(s * .92)]); let q = 0;
  J.ob.forEach((o, i) => { if (o.tipo === 'arvore') { arv(o.x, o.z, o.s, i); q++; } else if (o.tipo === 'pedra') itens.push(['lt_pedra', c2(o.x), 0, c2(o.z), c2(i * 2 % 6.28), c2(o.s * 1.1)]); });
  for (let k = 0; k < 2600 && q < 1150; k++) { const x = (n(k, 1, 3) * 2 - 1) * (X0 - 1), z = (n(k, 2, 5) * 2 - 1) * (Z0 - 1), f = Math.max(Math.abs(x) - J.LX, Math.abs(z) - J.LZ); if (f > 1.6 && f < 24) { arv(x, z, 1 + n(k, 4, 4) * .9, k + 999); q++; } }
  for (let k = 0; k < 1300; k++) { const x = (n(k, 8, 1) * 2 - 1) * J.LX, z = (n(k, 9, 2) * 2 - 1) * J.LZ; if (!terra(x, z) && J.js.every(p => Math.max(Math.abs(p.x - x), Math.abs(p.z - z)) > 15)) itens.push([n(k, 5, 5) > .93 ? 'lt_flor' : 'lt_tufo', c2(x), 0, c2(z), c2(k % 6.28), c2(.45 + n(k, 7, 7) * .4)]); }
  return { dt: o.net ? DT * 2 : DT, cores: J.js.map(p => p.cor), meu: cor(eu), mapa: { chao: P.grade(-X0, -Z0, X0, Z0, .5, terra), tons: [['#4f9a38', '#5aa840', '#67b549', '#76c455'], ['#a8834e', '#b48f58', '#be9a63', '#c9a66f']], ceu: '#2f6b3a', itens, vista: [M.vista.x, M.vista.z, 34, 17, 58], lim: [-J.LX + 4, -J.LZ + 4, J.LX - 4, J.LZ - 2], mini: [-J.LX - 1, -J.LZ - 1, J.LX + 1, J.LZ + 1] }, hud: painelHud(), ob: obras(false) };
}
let ultObra = '';
function pedido(m) {
  if (m.v) { M.vista.x = m.v[0]; M.vista.z = m.v[1]; M.vista.vd = m.v[2]; } const vx = M.vista.x, vz = M.vista.z; if (m.sobre !== undefined) alvoB = m.sobre ? { [m.sobre[0]]: m.sobre.slice(2) } : null; const r = { t: m.t };
  switch (m.t) {
    case 'q': { pausa = false; P.passa(m.dt); if (Rede.ativa) chegou(m.net || [], m.dt); else for (let i = 0; i < m.n; i++) J.passo(DT); eventos(); uiT += m.dt; r.u = gente(true); r.guia = { marcas: marcas() }; r.p = tiros(true); if (uiT > .16) { uiT = 0; r.hud = painelHud(); } const s = obras(true), h = JSON.stringify(s); if (h !== ultObra) { ultObra = h; r.ob = s; } break; }
    case 'cmd': comando(m.k); break;
    case 'clique': { const g = { x: m.x, z: m.z }; if (m.b === 2) { modoClique = null; const a = m.mini ? null : alvoEm(null, false); if (a && !m.dois) ordem(a.x, a.z, 'atk', a); else ordem(g.x, g.z, 'mov', null, m.dois ? ultUs : undefined); } else if (modoClique) clicou(g); else { if (!m.shift) sel.clear(); const u = alvoEm(null, true); if (u && !u.tipo) sel.add(u); dica(); } break; }
    case 'caixa': if (!m.shift) sel.clear(); for (const i of m.ids) { const u = P.cena.get(i); if (u && u.s && u.p === eu && !u.morto) sel.add(u); } dica(); break;
    case 'carta': if (m.i < 0) adiada = true; else pegarCarta(eu.ofertas[0] && eu.ofertas[0][m.i]); break;
    case 'espaco': irTropa(); break; case 'esc': if (modoClique) modoClique = null; else r.menu = 1; break;
    case 'tecla': if (!$('cartas').hidden && /^[123]$/.test(m.k)) pegarCarta(eu.ofertas[0] && eu.ofertas[0][m.k - 1]); else if (m.k === ' ') irTropa(); else if (m.k === 'P') r.menu = 1; else { const c = CMD.find(c => c.t === m.k); if (c) comando(c.k); } break; case 'placar': placar = !!m.liga; break; case 'pausa': pausa = !!m.liga; break; case 'ver': $('fim').hidden = true; placar = true; msg(Rede.ativa ? 'Assistindo ao resto da partida.' : 'Assistindo em velocidade 3×.'); break;
  }
  if (m.t !== 'q') r.hud = painelHud(); r.cur = modoClique === 'enc' ? 'mira' : modoClique === 'atk' || m.r && eu.vivo && !pausa && alvoEm(null, false) ? 'atacar' : ''; if (M.vista.x !== vx || M.vista.z !== vz) r.cam = [c2(M.vista.x), c2(M.vista.z)]; return r;
}
module.exports = { abrir, pedido, get J() { return J; }, get eu() { return eu; } };
