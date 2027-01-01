// A lógica da partida do Castle Wars: a mesma do navegador (painel, ordens, avisos, balões), falando com o Godot pela ponte.js.
const Muralhas = require('./muralhas.js');
const C = require('./castelo.js'), Racas = globalThis.Racas, P = require('./ponte.js'), { $, som, msg, flutua, performance, setTimeout, Rede, toque, esc, cartao, c2, c3 } = P, { RACAS, COMUNS, PESQUISAS, CARTAS, WISP, MULT, ATAQUES, ARMADURAS, CORES } = C;
const dec = (n, c = 0) => n.toLocaleString('pt-BR', { maximumFractionDigits: c }), TIME = ['Azul', 'Vermelho'], retrato = () => '';
let J = null, M = null, eu = null, pausa = false, uiT = 0, plano = null, casa = null, marcada = null, selB = null, selU = null, vender = 0, placar = false; const ocupa = new Map();
const RAR = C.RARIDADES.map(([nome, chance], i) => [nome, ['#ffffff', '#6fb7ff', '#c78bff', '#ffb13d'][i], chance]);
const TECLAS = ['Q', 'W', 'E', 'R', 'T', 'Y', 'U'], DESENHO = { sentinela1: 'muralha', sentinela2: 'muralha', sentinela3: 'muralha', sentinela4: 'muralha', lamina: 'armas', pele: 'couraca', botas: 'bota', tambor: 'raio', bolsa: 'moeda', lenha: 'lenha', mineiro: 'moeda', pedreiro: 'muralha', sede: 'gota', premio: 'alvo', quartel: 'raio', wisp: 'martelo', aguia: 'alvo', escudeiro: 'couraca', sorte: 'estrela', marreta: 'martelo', treino: 'armas', raiva: 'raio', gelo: 'floco', veneno: 'gota', leva: 'dupla', volta: 'volta', obra: 'martelo', ferro: 'couraca', final: 'bomba', midas: 'coroa', elite: 'estrela', reserva: 'sol' }, DESENHO_SKILL = { anjo: 'estrela', humano: 'sol', orc: 'raio', morto: 'volta', elfo: 'arvore', anao: 'alvo', demonio: 'fogo', goblin: 'bomba', troll: 'gota', mino: 'chifres' };
let pronta = false, CMD = [], herois = [], escolhe = false;
const ritmoSkill = () => 1 + (eu.cartas.reserva || 0), faltaSkill = () => eu.skill / ritmoSkill();
const livre = c => J.livreEm(eu.lado, c) && !(ocupa.get(c) > performance.now()), cheia = () => J.cheia(eu.lado), cabem = () => cheia() ? 0 : Math.max(1, J.terra.tropa.filter(livre).length);
const primeira = k => J.lugarPara(eu, k).find(livre) ?? null, minhas = k => eu.casas.filter(b => b && b.p === eu && b.k === k).length;
const falta = ([o, m]) => eu.ouro < o ? `Faltam ${Math.ceil(o - eu.ouro)} de ouro.` : eu.madeira < m ? `Faltam ${Math.ceil(m - eu.madeira)} de madeira.` : '';
const nega = t => { som('nao'); msg(t, 'ruim'); }, ordena = o => J.ordem(J.meu, o);
function porque(k) { const D = C.defDe(eu.raca, k); if (cheia()) return 'A base está cheia. Evolua ou venda alguma construção.'; if (!J.pode(eu, k)) return D.heroi ? 'Você já tem este herói.' : `O limite é ${D.max}.`; return falta(J.custo(eu, k)); }
// a casa de herói é uma só no painel: ela pede o quadro e depois qual dos três heróis vai chamar
const heroiLivre = () => herois.find(k => !minhas(k)), semHeroi = () => cheia() ? 'A base está cheia. Evolua ou venda alguma construção.' : !heroiLivre() ? 'Você já tem os três heróis da sua raça.' : falta(J.custo(eu, heroiLivre()));
function escolher(c) { if (c === null) return nega('A base está cheia.'); marcada = c; escolhe = true; plano = selB = selU = null; som('ordem'); }
// quem colhe madeira é o trabalhador da raça do castelo do time (por dentro, o nome continua 'wisp'); os de luz flutuam, os outros andam no chão
const FLUTUA = { wisp: 1, centelha: 1 }, trabalhador = l => { const c = J.castelos[l], [id, [nome, texto]] = Object.entries(Racas.RACAS[c.raca.castelo || c.dono.raca].trabalho)[0]; return { id, nome, texto }; };
const semWisp = () => (eu.compras || 1) >= WISP.max ? 'Você já comprou todos os trabalhadores.' : falta(J.custo(eu, 'wisp'));
function constroi(k, c) { const p = c === null ? 'A base está cheia.' : porque(k); if (p) { nega(p); return false; } ordena({ t: 'constroi', k, c }); if (Rede.ativa) ocupa.set(c, performance.now() + 1200); return true; }
function comando(k) {
  if (J && J.votando()) return nega('Aguarde a votação dos dois times.');
  if (!J || pausa || J.fim || Rede.refazendo) return;
  if (k === 'skill') { const p = J.semSkill(eu); if (p) return nega(p === 'espera' ? `${C.SKILLS[eu.raca].nome} recarrega em ${Math.ceil(faltaSkill())} s.` : p === 'caidos' ? 'Nenhuma tropa sua caiu ainda.' : C.SKILLS[eu.raca].nossa ? 'Seu time não tem tropa em campo.' : 'Não há inimigo em campo.'); ordena({ t: 'skill' }); }
  else if (k === 'carta') { adiada = !adiada; cartaAte = 0; }
  else if (k === 'wisp') { const p = semWisp(); if (p) return nega(p); ordena({ t: 'wisp' }); }
  else if (Object.hasOwn(PESQUISAS, k)) { const p = falta(J.custo(eu, k)); if (p) return nega(p); ordena({ t: 'pesquisa', k }); }
  else if (k === 'evoluir') { if (!selB || selB.p !== eu) return; const c = J.custoNivel(selB); if (!c || selB.nv >= C.NIVEL.max) return nega('Já está no nível máximo.'); const p = falta(c); if (p) return nega(p); ordena({ t: 'evolui', c: selB.c }); }
  else if (k === 'vender') { if (!selB || selB.p !== eu) return; if (performance.now() > vender) { vender = performance.now() + 2500; } else { vender = 0; ordena({ t: 'vende', c: selB.c }); selB = null; } }
  else if (k === 'heroi') { const p = semHeroi(); if (p && !/^Faltam/.test(p)) return nega(p); if (escolhe) { escolhe = false; marcada = null; } else if (marcada !== null && livre(marcada)) escolher(marcada); else if (plano === 'heroi') escolher(primeira(heroiLivre())); else { plano = 'heroi'; selB = selU = null; if (p) msg(p + ' Pode deixar escolhido.'); if (Math.abs(M.vista.x - M.casaX) > 16) M.casa(); } }
  else if (herois.includes(k)) { if (escolhe && marcada !== null && constroi(k, marcada)) { marcada = null; escolhe = false; } }
  else { const mesma = plano === k; selB = selU = null; escolhe = false;
    if (marcada !== null && livre(marcada)) { if (constroi(k, marcada)) marcada = null; } else if (mesma) { const c = primeira(k); if (constroi(k, c)) plano = null; } else { const p = porque(k); if (p && !/^Faltam/.test(p)) return nega(p); plano = k; if (p) msg(p + ' Pode deixar escolhido.'); if (Math.abs(M.vista.x - M.casaX) > 16) M.casa(); } }
  hud();
}

let adiada = false, ofertas = 0, cartaAte = 0;
function cartas() {
  const c = $('cartas'), n = eu.ofertas.length, o = eu.ofertas[0]; if (n > ofertas) adiada = false; ofertas = n;
  const ve = !!o && !adiada && performance.now() > cartaAte && !J.fim, h = ve ? eu.pegas + o.join() + n : ''; if (ve && c.dataset.h !== h) { if (c.hidden) som('nivel', .6); c.dataset.h = h; c.dataset.desde = performance.now(); } c.hidden = !ve; if (!ve) c.dataset.h = ''; $('c-carta').hidden = !(o && adiada && !J.fim);
}
function pegarCarta(i) { if ($('cartas').hidden || pausa || performance.now() - $('cartas').dataset.desde < 450) return; ordena({ t: 'carta', i, q: eu.pegas + eu.revisao }); cartaAte = performance.now() + (Rede.ativa ? 700 : 0); $('cartas').hidden = true; $('cartas').dataset.h = ''; hud(); }
const DICAS = { ouro: ['Ouro', 'Vem de derrubar tropa inimiga e das suas construções.'], madeira: ['Madeira', 'Seus trabalhadores colhem nas árvores em volta da base. Paga níveis, pesquisas, as construções da raça, as três tropas mais fortes e os heróis.'], tempo: ['Tempo de partida', `Aos ${C.FURIA / 60} minutos as construções ficam mais frágeis a cada minuto. Aos ${C.FIM / 60}, os castelos começam a ruir sozinhos.`], placar: ['Placar', 'Mostra ou esconde quem está jogando e quanto cada um gastou.'], menu: ['Menu', 'Som, sair e continuar. Contra o computador, também pausa.'], pausa: ['Pausa', 'Para o jogo para todos. Qualquer um pode pausar, e qualquer um pode continuar. Tecla P.'], mini: ['Minimapa', 'Clique ou arraste para olhar outro lugar.'] };
const DIFS = ['O computador ganha menos ouro e demora para decidir.', 'Disputa justa.', 'O computador ganha mais ouro e decide rápido.', 'Os adversários recebem 75% mais recursos e decidem duas vezes mais rápido que no Bravo.'];
const preco = ([o, m]) => `${o ? dec(o) + ' de ouro' : ''}${o && m ? ' e ' : ''}${m ? dec(m) + ' de madeira' : ''}`, curto = ([o, m]) => `${o || ''}${m ? ` <u>${o ? '+' : ''}${m}</u>` : ''}`;
const sobre = D => D.heroi ? `<b>${D.titulo}</b>. Herói: um só em campo. ` : '';
function fichaTropa(D, nv = 1, p = null) {
  const longe = D.alc > 2, fv = C.vezes(C.NIVEL.vida, nv) * (p ? p.fVida * (longe ? 1 : p.m.perto) : 1), fd = C.vezes(C.NIVEL.dano, nv) * (p ? p.fDano * (longe ? p.m.longe : 1) : 1), q = ['leve', 'media', 'pesada', 'predio'], bom = q.filter(a => MULT[D.atq][a] > 1.1).map(a => ARMADURAS[a].toLowerCase());
  return [['Vida', dec(D.vida * fv)], ['Dano', D.explode ? dec(D.dano * fd) + ' ao explodir' : `${dec(D.dano * fd)} a cada ${dec(D.cad, 1)} s`], ['Luta', D.alc > 2 ? 'de longe' + (D.voa ? ', voando' : '') : D.voa ? 'de perto, voando' : 'de perto'], ['Ataque', `${ATAQUES[D.atq]}${bom.length ? `, forte contra ${bom.join(' e ')}` : ''}`], ['Armadura', ARMADURAS[D.arm]], D.heroi ? ['Se cair', `volta em ${D.t} s`] : ['Nasce', `${D.q > 1 ? D.q + ' ' : ''}a cada ${dec(D.t / (p ? p.m.nasce : 1), 1)} s`], D.magia && [D.magia.nome, `${D.magia.texto}, a cada ${D.magia.cd} s`]];
}
// torre: dano e alcance; mercado e as outras: o que o texto não diz
const fichaCasa = D => D.torre ? [['Dano', `${dec(D.dano)} a cada ${dec(D.cad, 1)} s`], ['Alcance', dec(D.alc, 1)], ['Ataque', ATAQUES[D.atq]], ['Vida', dec(D.vida)]] : [D === COMUNS.mercado && ['Cada um dá', dec(C.RENDA.mercado, 1) + ' de ouro por segundo'], D.raio && ['Alcance', dec(D.raio, 1)], ['Vida', dec(D.vida)]].filter(Boolean);
function explica(c, d) {
  if (d) { const [q, v, k] = d.split(':'); if (q === 'tropa') { const D = RACAS[v].todas[k]; return cartao(D.nome, '', sobre(D) + D.texto, [...fichaTropa(D), ['Preço', preco(C.custoDe(v, k))]]); } if (q === 'dif') return cartao(['Manso', 'Normal', 'Bravo', 'Mogador'][v], '', DIFS[v]);
    if (q === 'castelo' && J) { const c = J.castelos[v]; return cartao(+v === eu.lado ? 'Seu castelo' : 'Castelo inimigo', '', J.js.filter(p => p.lado === +v).map(p => esc(p.nome) + ' (' + RACAS[p.raca].nome + ')').join(', '), [['Vida', `${dec(Math.ceil(c.hp))} de ${dec(c.vida)}`], ['Torres', c.torres + '/' + C.MAX_TORRES + ' · nível ' + c.muralha], ['Flechas', dec(c.dano) + ' de dano'], c.raca.castelo && [C.BONUS[c.raca.castelo].castelo.nome, C.BONUS[c.raca.castelo].castelo.curto], c.raca.torres && [C.BONUS[c.raca.torres].torres.nome, C.BONUS[c.raca.torres].torres.curto]]); }
    if (q === 'carta') return cartao(CARTAS[v].nome, '', CARTAS[v].texto, [['Raridade', RAR[CARTAS[v].r][0]]]);
    return DICAS[q] ? cartao(DICAS[q][0], '', DICAS[q][1], q === 'ouro' && J ? [['Por segundo', dec(eu.renda, 1)], ['Ganho com abates', dec(eu.saque)]] : q === 'madeira' && J ? [['Trabalhadores', String(eu.wisps)], ['Por segundo', dec(eu.rendaM, 1)]] : []) : ''; }
  if (!J) return ''; if (c === 'skill') { const S = C.SKILLS[eu.raca]; return cartao(S.nome, 'F', S.texto, [['Vale', 'no campo inteiro'], ['Recarrega em', dec(C.SKILL.cd / ritmoSkill()) + ' s']], eu.skill > 0 ? `Pronta em ${Math.ceil(faltaSkill())} s.` : ''); }
  if (c === 'evoluir') return selB && selB.p === eu ? dicaEvoluir(selB) : ''; if (c === 'vender') return cartao('Vender', 'V', 'Devolve metade do ouro gasto nela e libera o quadro.');
  if (c === 'heroi') return cartao('Casa de herói', 'I', 'Ponha a casa num quadro e escolha qual herói da sua raça ela vai chamar. Ele solta magia sozinho e volta depois de cair.', [['Heróis', herois.map(k => C.defDe(eu.raca, k).nome).join(', ')], ['Você tem', `${herois.filter(minhas).length} de 3`], heroiLivre() && ['Preço', preco(J.custo(eu, heroiLivre()))]], semHeroi());
  const q = CMD.find(q => q.k === c) || herois.includes(c) && { t: String(herois.indexOf(c) + 1), D: C.defDe(eu.raca, c) }; if (!q) return ''; const D = q.D;
  if (c === 'carta') return cartao('Cartinha', 'C', 'Abre as três opções que estão esperando por você.');
  if (c === 'wisp') return cartao(trabalhador(eu.lado).nome, q.t, D.texto + ' Vem da raça do castelo do time.', [['Você tem', String(eu.wisps)], ['Inicial e comprados', (eu.compras || 1) + '/' + WISP.max], ['Das cartas', String(eu.wisps - (eu.compras || 1))], ['Cada um colhe', dec(C.RENDA.wisp, 1) + ' por segundo'], ['Preço', preco(J.custo(eu, c))]], semWisp());
  if (q.p) { const n = eu.pesq[c]; return cartao(D.nome, q.t, D.texto, [['Nível', String(n)], ['Agora', '+' + n * (c === 'muralha' ? 40 : 8) + '%'], c === 'muralha' && ['Torres', J.castelos[eu.lado].torres + ' de ' + C.MAX_TORRES], ['Preço', preco(J.custo(eu, c))]], falta(J.custo(eu, c))); }
  const custo = J.custo(eu, c), tem = minhas(c); if (D.casa) return cartao(D.nome, q.t, D.texto, [...fichaCasa(D), ['Você tem', D.max ? `${tem} de ${D.max}` : String(tem)], ['Preço', preco(custo)]], porque(c));
  return cartao(D.nome, q.t, sobre(D) + D.texto, [...fichaTropa(D, 1 + eu.m.nv, eu), ['Preço', preco(custo)]], porque(c));
}
let alvoB = null; const semBonus = 'Do time inimigo. Não pode ser atacada.';
function balao(el) { const b = $('balao'), h = J ? explica(el.dataset.c, el.dataset.dica) : ''; b.hidden = !h; b.innerHTML = h; b.deTela = false; }
function espia() {
  const b = $('balao'); b.hidden = true; if (!P.req.r || plano) return; const a = alvoEm(); if (!a || a.casa !== undefined) return;
  const h = a.castelo ? explica(null, 'castelo:' + a.lado) : a.casas ? '' : a.guarda ? cartao(a.D.nome, '', a.lado === eu.lado ? a.D.texto : 'Do time inimigo. Não pode ser atacada.', [['Dano', `${dec(a.dano)} a cada ${dec(a.D.cad, 1)} s`], ['Alcance', dec(a.D.alc, 1)], ['Nível de Torres', String(J.castelos[a.lado].muralha)]]) : a.D && a.gasto === undefined ? cartao(a.D.nome + (a.nv > 1 ? ' ' + Racas.romano(a.nv) : ''), '', a.p === eu ? 'Sua tropa.' : `De ${esc(a.p.nome)}, ${a.lado === eu.lado ? 'do seu time' : 'inimigo'}.`, [['Vida', `${dec(Math.ceil(a.hp))} de ${dec(a.vida)}`], ...fichaTropa(a.D, a.nv, a.p).slice(1, 5)]) : cartao(nomeNv(a), '', a.p === eu ? 'Sua. Clique para evoluir ou vender.' : `De ${esc(a.p.nome)}, ${a.lado === eu.lado ? 'do seu time' : 'inimigo'}.`, [['Vida', `${dec(Math.ceil(a.hp))} de ${dec(a.vida)}`], a.obra > 0 && ['Obra', dec(Math.ceil(a.obra)) + ' s']]);
  if (h) { b.innerHTML = h; b.hidden = false; b.deTela = true; }
}
const escreve = (e, t) => { if (e.textContent !== t) e.textContent = t; }, troca = (e, h) => { if (e.dataset.h !== h) { e.innerHTML = h; e.dataset.h = h; } };
function hud() {
  if (!J) return; const s = Math.floor(J.t); escreve($('t-ouro'), String(Math.floor(eu.ouro))); escreve($('t-mad'), String(Math.floor(eu.madeira))); escreve($('t-renda'), `+${dec(eu.renda, 1)}/s`); escreve($('t-rendam'), `+${dec(eu.rendaM, 1)}/s`); escreve($('t-tempo'), Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'));
  for (const l of [0, 1]) { const e = $('cas-' + l), c = J.castelos[e.lado]; troca(e.firstChild, `<span>${l ? 'Inimigo' : 'Seu castelo'}</span><span>${dec(Math.ceil(c.hp))}</span>`); e.querySelector('u').style.width = c.hp / c.vida * 100 + '%'; e.classList.toggle('aperto', !J.fim && J.t - c.ult < 1.5); }
  const n = J.un.filter(u => u.p === eu && !u.morto).length, v = cabem(); escreve($('h-tropas'), `${n} em campo, ${v ? (v === 1 ? 'cabe' : 'cabem') + ' mais ' + v : 'base cheia'}`);
  for (const c of CMD) { if (c.k === 'heroi') { const b = $('c-heroi'), q = herois.filter(minhas).length, ok = !J.fim && !semHeroi(); troca(b.querySelector('small'), q > 2 ? 'completo' : curto(J.custo(eu, heroiLivre()))); escreve(b.querySelector('em'), q ? String(q) : ''); b.classList.toggle('pode', ok); b.classList.toggle('nao', !ok); b.setAttribute('aria-pressed', plano === 'heroi' || escolhe); continue; } const b = $('c-' + c.k), custo = J.custo(eu, c.k), ok = !J.fim && !(c.k === 'wisp' ? semWisp() : c.p ? falta(custo) : porque(c.k)), q = c.k === 'wisp' ? eu.wisps : c.p ? eu.pesq[c.k] : minhas(c.k); troca(b.querySelector('small'), c.k === 'wisp' && (eu.compras || 1) >= WISP.max ? 'Máximo' : curto(custo)); escreve(b.querySelector('em'), q ? String(q) : ''); b.classList.toggle('pode', ok); b.classList.toggle('nao', !ok); if (!c.p) b.setAttribute('aria-pressed', plano === c.k); }
  { const b = $('c-skill'), ok = !J.fim && !J.semSkill(eu), k = eu.skill > 0; escreve(b.querySelector('small'), k ? Math.ceil(faltaSkill()) + ' s' : 'pronta'); b.style.setProperty('--falta', Math.min(1, eu.skill / C.SKILL.cd) * 360 + 'deg'); b.classList.toggle('pode', ok); b.classList.toggle('nao', !ok); if (!k && !pronta && !Rede.refazendo) { msg(`${C.SKILLS[eu.raca].nome} está pronta (F).`, 'bom'); som('nivel', .5); } pronta = !k; } if (!$('placar').hidden) $('placar').innerHTML = tabela(); ficha(); if (alvoB) balao(alvoB); else espia(); cartas();
}
const nomeNv = b => `${b.D.nome} ${Racas.romano(b.nv)}`;
// o que a construção rende neste nível
const pct = v => dec(v * 100, 2) + '%', GANHOS = { dano: ['Mais dano', pct], vida: ['Mais vida', pct], cad: ['Ataque mais rápido', pct], vel: ['Anda mais rápido', pct], premio: ['Mais ouro por abate', pct], nasce: ['Nascem mais rápido', pct], volta: ['Chance de levantar', pct], critico: ['Chance de bater dobrado', pct], veneno: ['Dano por segundo', v => dec(v, 2)], regen: ['Vida recuperada por segundo', pct], ouro: ['Ouro por segundo', v => dec(v, 2)], madeira: ['Madeira por segundo', v => dec(v, 2)] };
const efeitos = (b, nv) => {   // [nome, valor] de tudo o que a construção faz num nível. As contas são as mesmas do sim.js
  const D = b.D, e = C.NIVEL.efeito[nv - 1], l = []; if (D.torre) return [['Dano', dec(D.dano * C.NIVEL.torre[nv - 1])]]; if (b.k === 'mercado') l.push(['Ouro por segundo', dec(C.RENDA.mercado * e, 2)]);
  for (const k in D.bonus || {}) l.push([GANHOS[k][0], GANHOS[k][1](D.bonus[k] * e)]); if (D.cura) l.push(['Cura por segundo', pct(D.cura * e)]); if (D.minado) l.push(['Dano da explosão', dec(D.minado * e)]); if (D.sucata) l.push(['Preço devolvido', pct(D.sucata * e)]); if (D.cova) l.push(['Um esqueleto a cada', D.cova + 1 - nv + ' quedas']); if (D.lerdo) l.push(['Inimigo mais lento', pct(D.lerdo + .05 * (nv - 1))]); return l; };
const rende = b => b.nv < 2 ? b.D.texto : 'Neste nível: ' + efeitos(b, b.nv).map(([n, v]) => `${n[0].toLowerCase() + n.slice(1)}, <b>${v}</b>`).join('; ') + '.';
function dicaEvoluir(b) {
  const c = J.custoNivel(b); if (b.nv >= C.NIVEL.max || !c) return cartao('Evoluir', 'G', 'Já está no nível máximo.', b.D.casa ? efeitos(b, b.nv) : []); const p = v => dec((v - 1) * 100);
  if (!b.D.casa) return cartao('Evoluir', 'G', `${b.D.heroi ? 'O herói fica' : 'As próximas tropas saem'} com ${p(C.NIVEL.vida[b.nv - 1])}% mais vida e ${p(C.NIVEL.dano[b.nv - 1])}% mais dano.`, [['Preço', preco(c)]]);
  const vai = efeitos(b, b.nv + 1); return cartao('Evoluir', 'G', b.D.torre ? 'A torre atira mais forte.' : 'O efeito dela fica mais forte.', [...efeitos(b, b.nv).map(([n, v], i) => [n, `${v} → ${vai[i][1]}`]), ['Preço', preco(c)]]);
}
function ficha() { if (escolhe && (marcada === null || !livre(marcada))) { escolhe = false; marcada = null; } if (selB && selB.vivo === false) selB = null; if (selU && selU.morto) selU = null; }
function dadosFicha() {
  if (J.fim) return null; if (escolhe) return { t: 'Casa de herói', x: 'Qual herói ela vai chamar?', l: [], larg: 104, bt: herois.map((h, i) => { const D = C.defDe(eu.raca, h), p = porque(h), [a, m] = P.preco(minhas(h) ? 'já é seu' : curto(J.custo(eu, h))); return { id: h, t: String(i + 1), img: h, a, m, nv: '', ok: p ? 0 : 1 }; }) };
  const b = selB; if (!b || b.castelo || b.p !== eu) return null; const c = J.custoNivel(b), max = b.nv >= C.NIVEL.max || !c, tropa = !b.D.casa, F = tropa ? fichaTropa(b.D, b.nv + eu.m.nv, eu) : null, vivo = b.D.heroi && b.heroi && !b.heroi.morto, resta = Math.max(0, b.obra > 0 ? b.obra : b.cd), [a, m] = P.preco(max ? 'máximo' : curto(c));
  return { t: nomeNv(b), x: P.rico(tropa ? `Vida <b>${F[0][1]}</b>, dano <b>${F[1][1]}</b>, sai ${F[5][1]}` : b.D.torre ? `Dano <b>${dec(b.D.dano * C.NIVEL.torre[b.nv - 1])}</b> a cada ${dec(b.D.cad, 1)} s. ${b.D.texto}` : rende(b)), l: b.obra > 0 || tropa ? [vivo ? [`${b.D.nome} está em campo`, ''] : [b.obra > 0 ? 'Fica pronta em' : b.D.heroi ? b.heroi ? 'Volta em' : 'Chega em' : 'Próxima leva em', Math.ceil(resta) + ' s']] : [], larg: 150, bt: [{ id: 'evoluir', t: 'G', ic: 'estrela', cor: '#ffd84a', a, m, nv: '', ok: !max && !falta(c) ? 1 : 0 }, { id: 'vender', t: 'V', ic: 'moeda', cor: '#ff9a6b', a: performance.now() < vender ? 'Vender mesmo?' : '+' + Math.floor(b.gasto * C.VENDA), m: '', nv: '', ok: 1 }] };
}
const tabela = () => ({ cab: ['Jogador', 'Raça', 'Cartas', 'Abates', 'Gasto'], l: J.js.map(p => ({ cor: p.cor, eu: p === eu ? 1 : 0, c: [p.nome, RACAS[p.raca].nome, p.pegou.map(k => RAR[CARTAS[k].r][1]), String(p.abates), dec(p.gasto)] })) });
// o canto do 2x2 debaixo do mouse, em quadradinhos do território: [i, j, lugar ou -1]; null quando está longe dele
const cantoEm = g => { const T = J.terra, i = Math.round((eu.dir * g.x + C.CASTELO_X) / C.QUADRO + T.L) - 1, j = Math.round(g.z / C.QUADRO + T.A) - 1, dentro = (a, b) => a >= 0 && b >= 0 && a < T.W && b < T.H && T.cel[b * T.W + a]; return dentro(i, j) || dentro(i + 1, j) || dentro(i, j + 1) || dentro(i + 1, j + 1) ? [i, j, i < 0 || j < 0 || i >= T.W || j >= T.H ? -1 : T.ind[j * T.W + i]] : null; };
const casaEm = g => { const q = cantoEm(g); return q && q[2] >= 0 ? q[2] : null; };
const nd = () => [0, 0];
function alvoEm() {
  const u = P.sob(o => o.D && !o.morto && o.gasto === undefined && o.p, o => 22 * Math.max(1, o.r * 1.3)); if (u) return u; const g = M.chao(); if (!g) return null;
  for (const c of J.castelos) if (Math.hypot(c.x - g.x, c.z - g.z) < c.r + .6) return c; for (const b of [...J.predios, ...J.guardas]) if (Math.max(Math.abs(b.x - g.x), Math.abs(b.z - g.z)) < 1.6) return b; const c = casaEm(g); return c === null ? null : { casa: c };
}
function clicou(x, y, mais) {
  if (Rede.refazendo || J.votando()) return; const g = M.chao(...nd(x, y)); if (!g) return;
  if (plano) { const q = cantoEm(g), c = q && q[2]; if (!q) { plano = null; hud(); return; } if (c < 0) return nega('Não cabe aqui: a construção ocupa 2x2, dentro do território.'); if (!livre(c)) return nega('Já tem construção aqui.'); if (plano === 'heroi') { escolher(c); hud(); return; } if (constroi(plano, c) && !mais) plano = null; hud(); return; }
  const a = alvoEm(x, y); selB = selU = null; marcada = null; escolhe = false; vender = 0; if (!a) { hud(); return; } if (a.casa !== undefined) { if (livre(a.casa)) { marcada = a.casa; som('ordem'); msg('Agora escolha no painel o que construir aqui.'); } } else if (a.guarda) som('ordem'); else if (a.castelo || a.gasto !== undefined) { selB = a; som('ordem'); } else { selU = a; som('ordem'); } hud();
}
const cancela = () => { const tinha = plano || selB || selU || marcada !== null; plano = selB = selU = marcada = null; escolhe = false; hud(); return tinha; };
const frente = () => { let x = eu.lado ? 999 : -999; for (const u of J.un) if (!u.morto && u.lado === eu.lado) x = eu.lado ? Math.min(x, u.x) : Math.max(x, u.x); M.vista.x = Math.abs(x) > 998 ? J.castelos[eu.lado].x : x; M.vista.z = 0; };
let ultAtaque = -99;
function eventos() {
  const F = M.F, v = M.vista, volume = (x, z) => Math.max(0, 1 - Math.hypot(x - v.x, z - v.z) / 32), po = M.po;
  for (const e of J.ev) { const n = e.x !== undefined ? volume(e.x, e.z) : 1, meu = e.p === eu;
    switch (e.t) {
      case 'golpe': if (n) { po(e.x, 1.1, e.z, 2, F.golpe); if (!e.pr) po(e.x, 1, e.z, 1, F.sangue); som('golpe', n * .5); } break;
      case 'acerto': if (n) { if (e.atq === 'cerco') { po(e.x, .5, e.z, 8, F.fumaca); po(e.x, .5, e.z, 7, F.faisca); som('boom', n * .45); } else if (e.atq === 'magia') po(e.x, 1, e.z, 3, F.golpe); } break;
      case 'area': if (n) { M.onda(e.x, e.z, e.r, e.torre || e.u.D.atq === 'cerco' ? '#ffb040' : '#ffe6a0', .35); if (e.torre) po(e.x, .5, e.z, 5, F.poeira); else if (e.u.D.explode) { po(e.x, .6, e.z, 16, F.fogo); po(e.x, .6, e.z, 10, F.faisca); som('boom', n * .7); } } break;
      case 'raio': M.raio(e.a, e.b); break; case 'critico': if (n) po(e.x, 1.2, e.z, 4, F.crit); break; case 'esquiva': if (n) po(e.x, 1, e.z, 2, F.nevoa); break;
      case 'morte': { const q = volume(e.u.x, e.u.z); if (q) { po(e.u.x, .8, e.u.z, 5, F.sangue); po(e.u.x, .2, e.u.z, 3, F.poeira); som('morte', q * .5); } if (e.u.D.heroi && e.u.p === eu) msg(`${e.u.D.nome} caiu. Volta em ${e.u.D.t} s.`, 'ruim'); break; }
      case 'heroi': po(e.u.x, 1, e.u.z, 18, F.faisca); M.onda(e.u.x, e.u.z, 2.4, '#ffe27a', .6); if (e.u.p === eu) { msg(`${e.u.D.nome} entrou em campo.`, 'bom'); som('poder', .6); } else if (e.u.lado !== eu.lado) msg(`${e.u.p.nome} chamou um herói: ${e.u.D.nome}.`, 'ruim'); break;
      case 'feitico': { const q = volume(e.x, e.z), m = e.u.D.magia, k = m.tipo === 'cura' ? F.cura : m.tipo === 'grito' ? F.faisca : m.tipo === 'invoca' ? F.alma : m.lento ? F.gelo : m.veneno ? F.fogo : F.golpe; if (q) { M.onda(e.x, e.z, e.r, M.COR[e.u.D.raca], .55); for (let i = 0; i < 6; i++) po(e.x + Math.sin(i * 1.05) * e.r * .6, .6, e.z + Math.cos(i * 1.05) * e.r * .6, 3, k); som(m.tipo === 'area' ? 'boom' : 'poder', q * .35); } break; }
      case 'levanta': case 'invoca': if (n) po(e.x, .6, e.z, 9, F.alma); break; case 'cura': if (n) po(e.x, 1.1, e.z, 3, F.cura); break;
      case 'nasce': { const q = volume(e.b.x, e.b.z); if (q) po(e.b.x + e.b.p.dir * 1.9, .3, e.b.z, 3, F.poeira); break; }
      case 'constroi': M.predio(e.b); if (meu) { ocupa.delete(e.b.c); if (marcada === e.b.c) marcada = null; som('compra'); } if (volume(e.b.x, e.b.z)) po(e.b.x, .4, e.b.z, 12, F.poeira); break;
      case 'evolui': M.predio(e.b); po(e.b.x, 1.6, e.b.z, 14, F.faisca); M.onda(e.b.x, e.b.z, 2.6, '#ffd84a', .5); if (meu) som('nivel', .7); break;
      case 'vende': M.tirar(e.b, false); po(e.b.x, .8, e.b.z, 14, F.ouro); if (meu) som('ouro'); break;
      case 'queda': M.tirar(e.b, true); po(e.b.x, 1, e.b.z, 20, F.tijolo); po(e.b.x, 1, e.b.z, 14, F.fumaca); som('queda', Math.max(.15, volume(e.b.x, e.b.z))); if (e.b.p === eu) msg(`Você perdeu uma construção: ${e.b.D.nome}.`, 'ruim'); break;
      case 'pesquisa': if (e.k === 'muralha') { const c = J.castelos[e.p.lado]; M.castelo(c); M.onda(c.x, c.z, 6, '#c6a5ff', .7); } if (e.p.lado === eu.lado) { const n = eu.pesq[e.k]; som('nivel', .7); msg(`${meu ? '' : e.p.nome + ': '}${PESQUISAS[e.k].nome} no nível ${n}, para o time todo.`, 'bom'); } break;
      case 'skill': { const S = C.SKILLS[e.p.raca], cor = M.COR[e.p.raca], q = { humano: F.cura, orc: F.fogo, morto: F.alma, elfo: F.veneno, troll: F.cura }[e.p.raca]; if (q) for (const [x, z] of e.alvos.slice(0, 50)) if (volume(x, z)) { po(x, .8, z, 6, q); M.onda(x, z, 1.3, cor, .6); if (e.p.raca === 'humano') M.raio([x, z - 5], [x, z]); }
        const c = J.castelos[e.p.lado]; M.onda(c.x, 0, 12, cor, .8); M.clarao(cor); som('poder', 1); if (e.p.raca === 'mino' || e.p.raca === 'orc') som('ataque', .6); msg(`${meu ? 'Você' : e.p.nome} usou ${S.nome}!`, e.p.lado === eu.lado ? 'bom' : 'ruim'); break; }
      case 'estrondo': if (n) { M.onda(e.x, e.z, e.r, '#ff9a3c', .45); po(e.x, .6, e.z, 16, F.fogo); po(e.x, .6, e.z, 10, F.faisca); po(e.x, .4, e.z, 8, F.fumaca); som('boom', n * .6); } break; case 'atropelo': if (n) { po(e.x, .5, e.z, 6, F.poeira); som('golpe', n * .4); } break;
      case 'premio': if (meu && n > .35) { flutua(e.x, e.z, '+' + Math.max(1, Math.round(e.g)), '', 2.6); som('ouro', n * .18); } break;
      case 'wisp': if (meu) som('poder', .35); break;
      case 'oferta': if (meu && toque() === false && !eu.pegas) msg('Aperte 1, 2 ou 3 para escolher a cartinha.', 'bom'); break;
      case 'carta': { const q = CARTAS[e.k];
        if (q.torres) {
          const c = J.castelos[e.p.lado];
          for (const b of c.postos.slice(c.torres - q.torres, c.torres)) M.onda(b.x, b.z, 4, RAR[q.r][1], .8);
          if (eu.lado === c.lado) msg(e.p.nome + ' • ' + q.nome + ' na muralha (' + c.torres + '/' + C.MAX_TORRES + ')', 'bom');
        }
        for (const b of eu.casas) if (b && b.p === e.p) po(b.x, 1.6, b.z, 4, F.faisca); if (meu) { som(q.r > 1 ? 'poder' : 'nivel'); if (!q.torres) msg('Cartinha: ' + q.nome + '.', 'bom'); } else if (q.r > 1) msg(`${e.p.nome} pegou uma ${RAR[q.r][0].toLowerCase()}: ${q.nome}.`, e.p.lado === eu.lado ? 'bom' : 'ruim'); break; }
      case 'bum': if (n) { M.onda(e.x, e.z, e.r || 2.6, '#ff9a3c', .3); po(e.x, .6, e.z, e.r ? 26 : 9, F.fogo); som('boom', n * (e.r ? .7 : .3)); } break; case 'bencao': if (n) { M.onda(e.x, e.z, 2.2, '#bfffd0', .6); po(e.x, 1.6, e.z, 3, F.cura); } break;
      case 'furia': msg('Hora da fúria! Castelos e construções estão mais frágeis.', 'ruim'); som('ataque'); break; case 'ruina': msg('Os castelos começaram a ruir. Quem tiver mais vida vence.', 'ruim'); som('ataque'); break;
      case 'castelo': po(e.c.x, 2, 0, 40, F.fogo); po(e.c.x, 2, 0, 40, F.tijolo); po(e.c.x, 2, 0, 30, F.fumaca); som('queda', 1); M.vista.x = e.c.x; M.vista.z = 0; break;
      case 'votou': if (e.q === 'castelo') tema = { tons: tons(), itens: [...(tema ? tema.itens : []), ...enfeites(e.lado)] }; if (e.lado === eu.lado) { const B = C.BONUS[e.raca][e.q]; msg(`${e.q === 'castelo' ? 'Castelo' : 'Torres e muralha'}: ${B.nome}, ${B.curto}.${e.sorteio ? ' Deu empate e foi no sorteio.' : ''}`, 'bom'); som('nivel', .7); } break;
      case 'fim': acabou(); break;
    } }
  J.ev.length = 0; const c = J.castelos[eu.lado]; if (!J.fim && c.ult > ultAtaque + 14) { ultAtaque = c.ult; if (J.t - c.ult < 1) { msg('Seu castelo está sendo atacado!' + (!J.semSkill(eu) ? ` ${C.SKILLS[eu.raca].nome} está pronta (F).` : ''), 'ruim'); som('ataque'); } }
}
function acabou() {
  const v = J.fim.lado === eu.lado; plano = marcada = selB = selU = null; som(v ? 'vitoria' : 'derrota'); hud();
  setTimeout(() => { $('f-tit').textContent = v ? 'Vitória!' : 'Derrota'; $('f-txt').textContent = v ? `O castelo ${TIME[1 - eu.lado].toLowerCase()} caiu em ${$('t-tempo').textContent}, com ${dec(J.castelos[eu.lado].hp / J.castelos[eu.lado].vida * 100)}% do seu ainda de pé.` : `Seu castelo caiu em ${$('t-tempo').textContent}. O outro ainda tinha ${dec(J.castelos[1 - eu.lado].hp / J.castelos[1 - eu.lado].vida * 100)}% da vida.`; $('fim').hidden = false; }, 2600);
}

/* ---- o que o Godot desenha ---- */
const DT = C.DT, F = P.F, COR = { anjo: '#ffdf91', humano: '#ffe27a', orc: '#9fd8ff', morto: '#6ff5da', elfo: '#9dff8a', anao: '#59c8ff', demonio: '#ff8a2a', goblin: '#b6ff3a', troll: '#6dffb0', mino: '#ffd08a' }, lado = l => l === eu.lado ? 0 : 1, casaMod = (r, k) => r + '_' + ({ mercado: 'loja' }[k] || Racas.casaDe(r, k) || k), cor = p => p.i < 0 ? J.js.length + p.lado : p.i;
let matas = [], bandos = [];
// um trabalhador a pé: g é o relógio dele, v vai de 0 (saindo da base) a 1 (na árvore)
function lenha(l, w, p, modelo, vivo) {
  const c = J.castelos[p.lado], a = w.a, TROCA = 9, ANDA = 1.3, GOLPE = 1.75, LADO = .7;
  if (vivo) { w.v = Math.min(1, w.v + DT * .6); w.g += DT; }
  const volta = Math.floor(w.g / TROCA), u = w.g - volta * TROCA, s = volta % 2 ? -1 : 1, muda = Math.max(0, (u - TROCA + ANDA) / ANDA), chega = w.v < 1;
  const ang = Math.atan2(c.x - a.x, -a.z) + s * LADO * (1 - 2 * muda), r = 1 + 1.3 * a.s + (1 - w.v) * 5, x = a.x + Math.sin(ang) * r, z = a.z + Math.cos(ang) * r; if (!perto(x, z)) return;
  const anda = chega || muda > 0, rumo = ang + (!chega && muda > 0 ? -s * Math.PI / 2 : Math.PI), f = anda ? 0 : u % GOLPE / GOLPE;
  l.push([P.id(w), P.mod(modelo), c2(x), 0, c2(z), c2(Math.atan2(Math.sin(rumo), Math.cos(rumo))), 1, anda ? 1 : 2, c3(f), p.i, -1, 0, 0, 0, 0, 0, 0]);
  if (vivo && !anda && f > .47 && f - DT / GOLPE <= .47) M.po(x - Math.sin(ang) * .9, 1, z - Math.cos(ang) * .9, 3, F.lasca);
}
function perto(x, z) { const v = M.vista; return Math.abs(x - v.x) < v.vd * 1.55 + 8 && Math.abs(z - v.z) < v.vd * .95 + 10; }
function gente(vivo) {
  const l = [], rot = (dx, dz) => c2(Math.atan2(dx, dz));
  for (const u of J.un) {
    if (!perto(u.x, u.z)) continue; const D = u.D, i = P.nota(u), s = (1 + (u.nv - 1) * .07) * (u.filho ? .92 : 1); let pose = 0, f = 0, y = D.voa ? 2.3 : 0;
    if (u.morto) { pose = 3; f = c2(u.morto); if (D.voa) y *= Math.max(0, 1 - (u.morto / .5) ** 2); } else if (!u.anda && u.alvo && u.cd > 0) { pose = 2; f = c2(1 - u.cd / D.cad); f = f < .4 ? f / .4 * .47 : .47 + (f - .4) / .6 * .53; } else if (u.anda) pose = 1;
    if (vivo && !u.morto) { const r = Math.random(), x = u.x, z = u.z; if (u.veneno > 0 && r < DT * 6) M.po(x, y + 1, z, 1, u.venenoP && u.venenoP.raca === 'demonio' ? F.fogo : F.veneno); if (u.lento > 0 && r < DT * 6) M.po(x, y + .4, z, 1, F.gelo); if (u.atord > 0 && r < DT * 8) M.po(x, y + 2, z, 1, F.golpe); if (u.salvo > 0 && r < DT * 12) M.po(x, y + 1, z, 1, F.ouro); if (u.cresce > 0 && r < DT * 7) M.po(x, y + 1, z, 1, F.cura); if (u.grito > 0 && r > 1 - DT * 7) M.po(x, y + 1.6, z, 1, F.fogo); }
    const barra = !u.morto && (u.hp < u.vida || u === selU || D.heroi); l.push([i, P.mod(D.k), c2(u.x), c2(y), c2(u.z), rot(u.dx, u.dz), c2(s * (1 - Math.max(0, u.nasc) * 1.8)), pose, c3(f), u.p.i, barra ? c3(u.hp / u.vida) : -1, D.heroi ? 3.6 : c2(2.6 * Math.min(1.35, s) + (D.r > .75 ? .5 : 0)), D.heroi ? 1.8 : D.r > .75 ? 1.3 : .9, lado(u.lado), u.atord > 0 && !u.morto ? 1 : 0, u === selU ? 1 : 0, c2(D.r + .22), D.heroi && !u.morto && !(u.nasc > 0) ? u.p.raca : 0]);
  }
  for (const q of J.magias) if (q.k === 'manada') for (let i = 0; i < 27; i++) { const x = q.x - q.p.dir * ((i % 3) * 2.6 + (i * 7 % 5) * .5), z = (i / 26 - .5) * 2 * (J.HZ - 1); if (!perto(x, z)) continue; l.push([900000 + P.id(q) * 40 + i, P.mod('touro'), c2(x), .15, c2(z), c2(q.p.dir * Math.PI / 2), 1.35, 1, 0, q.p.i, -1, 0, 0, 0, 0, 0, 0]); if (vivo && Math.random() < DT * 14) M.po(x, .3, z, 1, F.poeira); }
  // trabalhadores: cada um escolhe uma árvore em volta da base do time. Os de luz giram nela; os outros chegam a pé, batem e de tempos em tempos mudam de lado
  for (const p of J.js) { const b = bandos[p.i], m = matas[p.lado], T = trabalhador(p.lado).id; while (b.length < p.wisps) b.push({ a: m[(p.vaga * 7 + b.length * 11 + p.i) % m.length], v: J.t < 2 || b.length + 1 < p.wisps ? 1 : 0, g: b.length * 2.4 });
    for (const w of b) { if (!FLUTUA[T]) { lenha(l, w, p, T, vivo); continue; } if (vivo) { w.v = Math.min(1, w.v + DT * .45); w.g += DT * 1.5; } const k = w.v * w.v * (3 - 2 * w.v), r = 1.35 * w.a.s, c = J.castelos[p.lado], x = c.x + (w.a.x + Math.sin(w.g) * r - c.x) * k, z = (w.a.z + Math.cos(w.g) * r) * k, y = 1.6 + Math.sin(w.g * 2.3) * .35 + (1 - k) * 4; if (!perto(x, z)) continue; l.push([P.id(w), P.mod(T), c2(x), c2(y), c2(z), c2(w.g % 6.283), .5, 0, 0, p.i, -1, 0, 0, 0, 0, 0, 0]); if (vivo) { const s = Math.random(); if (s < DT * 3) M.po(x, y, z, 1, F.brilho); else if (k === 1 && s < DT * 4.2) M.po(w.a.x, 1.1, w.a.z, 2, F.lasca); } } }
  return l;
}
// Recorta os trechos sob cada torre. Os painéis restantes dividem o vão
// por igual, com a fachada para fora e um pequeno encaixe nas juntas.
function paineis(c) {
  if (c.paineis && c.paineis.total === c.torres) return c.paineis.lista;
  const lista = [], passo = C.GUARDA.passo;
  for (const { em, dist, s } of c.alas) {
    const torres = Math.floor((c.torres + (s < 0 ? 1 : 0)) / 2);
    for (let i = 0; i < torres; i++) {
      const de = i * passo + .96, ate = i+1 === torres ? dist : (i+1)*passo - .96;
      const n = Math.max(1, Math.round((ate - de) / 3.1));
      for (let k = 0; k < n; k++) {
        const a = em(de + (ate-de)*k/n), b = em(de + (ate-de)*(k+1)/n);
        const dx = b.x-a.x, dz = b.z-a.z;
        lista.push({ x: (a.x+b.x)/2, z: (a.z+b.z)/2, rot: Math.atan2(-dz,dx) + (s*c.dir > 0 ? Math.PI : 0), largura: Math.hypot(dx,dz) + .24 });
      }
    }
  }
  c.paineis = { total: c.torres, lista };
  return lista;
}
function obras(vivo) {
  const l = [];
  for (const b of J.predios) {
    const ob = b.obra > 0, e = ob ? .35 + .65 * (1 - b.obra / C.tObra(b.D)) : 1, rot = b.p.dir * Math.PI / 2, co = b.p.i; l.push([P.nota(b), P.mod(casaMod(eu && b.p.raca, b.k), b.nv), c2(b.x), 0, c2(b.z), c3(rot), .36, c3(e), 1, co, b.hp < b.vida ? c3(b.hp / b.vida) : -1, 3.9, 2, lado(b.lado), J.t - b.ult < .15 ? 1 : 0, b === selB ? 1.95 : 0]);
    if (vivo && perto(b.x, b.z)) { if (b.hp < b.vida * .5 && Math.random() < DT * 5) M.po(b.x, 1.8, b.z, 1, Math.random() < .5 ? F.fogo : F.fumaca); if (ob && Math.random() < DT * 5) M.po(b.x, .3, b.z, 1, F.poeira); }
    if (!b.D.casa && !ob) l.push([P.id(b) + .5, P.mod(b.k), c2(b.x + b.p.dir * 1.15), 0, c2(b.z + 1.1), c3(rot), .5, 1, 1, co, -1, 0, 0, 0, 0, 0]);   // quem sai daqui fica na porta
  }
  for (const c of J.castelos) { const r = c.raca.castelo || c.dono.raca, cai = J.fim && c.hp <= 0 ? .2 : 1; l.push([P.nota(c), P.mod(r + '_sede', Math.min(5, 1 + c.muralha)), c2(c.x), 0, c.z, c3(c.dir * Math.PI / 2), .84, cai, 1, J.js.length + c.lado, c3(c.hp / c.vida), 7.8, 5.4, lado(c.lado), J.t - c.ult < .15 ? 1 : 0, c === selB ? 4.3 : 0]); if (vivo && (cai < 1 || c.hp < c.vida * .5) && Math.random() < DT * (cai < 1 ? 30 : 7)) M.po(c.x + (Math.random() - .5) * 5, cai < 1 ? 1.5 : 4, (Math.random() - .5) * 5, 2, Math.random() < .5 ? F.fogo : F.fumaca); }
  for (const c of J.castelos) {
    const raca = c.raca.torres || c.dono.raca, nv = C.visualDefesa(c.muralha);
    const modelo = P.mod(Muralhas.modelo(raca), nv), altura = Muralhas.altura(raca, nv), largura = Muralhas.largura(raca, nv);
    for (const m of paineis(c)) l.push([P.id(m), modelo, c2(m.x), 0, c2(m.z), c3(m.rot), 1, altura, c3(m.largura / largura), J.js.length + c.lado, -1, 0, 0, 0, 0, 0]);
  }
  for (const g of J.guardas) l.push([P.nota(g), P.mod((J.castelos[g.lado].raca.torres || g.p.raca) + '_torre', g.nv), c2(g.x), 0, c2(g.z), c3(g.rot), .8, 1.15, 1, J.js.length + g.lado, -1, 0, 0, 0, 0, 0]);
  return l;
}
function tiros(vivo) {
  const l = []; for (const f of J.voo) { const k = f.k; if (k > 1) continue; const D = f.torre ? f.torre.D || {} : f.u.D, v = f.v && !f.v.morto && f.v.vivo !== false && f.atq !== 'cerco', ax = v ? f.v.x : f.ax, az = v ? f.v.z : f.az, y0 = f.torre ? f.torre.castelo ? 4.4 : 3.4 : f.voa ? 3.1 : 1.3, y1 = f.alvoVoa ? 3.1 : 1, arq = f.atq === 'cerco' ? 5 : f.torre ? .2 : .8, x = f.x + (ax - f.x) * k, z = f.z + (az - f.z) * k, y = y0 + (y1 - y0) * k + Math.sin(k * Math.PI) * arq; if (!perto(x, z)) continue; const raca = D.raca || f.torre && J.castelos[f.torre.lado].raca.torres;
    if (f.atq === 'furo') l.push([P.id(f), 'flecha', c2(x), c2(y), c2(z), '#ffffff', f.torre && f.torre.castelo ? 1.7 : 1.1]); else if (f.atq === 'magia') { l.push([P.id(f), 'magia', c2(x), c2(y), c2(z), COR[raca] || '#ffe27a', D.area || D.heroi ? 1.4 : .9]); if (vivo && Math.random() < DT * 22) M.po(x, y, z, 1, raca === 'demonio' ? F.fogo : raca === 'morto' ? F.alma : F.golpe); } else { l.push([P.id(f), 'pedra', c2(x), c2(y), c2(z), '#7a7c80', 1.15]); if (vivo && Math.random() < DT * 20) M.po(x, y, z, 1, raca === 'orc' ? F.fogo : raca === 'morto' ? F.alma : F.fumaca); } }
  for (const q of J.magias) { if (!['queda', 'bomba', 'obus'].includes(q.k)) continue; const S = C.SKILLS[q.p.raca], f = Math.max(0, q.t) / S.cai, bomba = q.k === 'bomba', x = q.x + (bomba ? 0 : -q.p.dir * f * 7), y = bomba ? 2.9 : f * 24 + .4; l.push([P.id(q), q.k === 'queda' ? 'meteoro' : 'bomba', c2(x), c2(y), c2(q.z), q.k === 'queda' ? '#ff6a1e' : '#2a2a2e', q.k === 'queda' ? 1.7 : bomba ? 1.3 : 1.9]); if (vivo) M.po(x, y, q.z, 2, bomba ? F.faisca : Math.random() < .6 ? F.fogo : F.fumaca); }
  return l;
}
function mm() {
  const l = []; for (const b of [...J.predios, ...J.guardas]) l.push([c2(b.x), c2(b.z), 4, b.p.cor, 1, '']); for (const u of J.un) if (!u.morto && !u.D.heroi) l.push([c2(u.x), c2(u.z), u.D.r > .75 ? 4 : 3, u.lado === 0 ? '#9cc4ff' : '#ffa898', 0, '']);
  for (const c of J.castelos) l.push([c2(c.x), 0, 12, CORES[c.lado * 3], 1, '#ffffff']); for (const u of J.un) if (!u.morto && u.D.heroi) l.push([c2(u.x), c2(u.z), 8, u.lado === 0 ? '#3f86ff' : '#ff5a45', 2, '']); return l;
}
// a grade só aparece na hora de construir
function quadros() {   // o território em quadradinhos do mundo: 0 fora, 1 livre, 2 ocupado
  const T = J.terra, tom = J.tomado(eu.lado).slice(); for (const [c, ate] of ocupa) if (ate > performance.now()) { const [i, j] = T.q[c]; for (const k of [0, 1, T.W, T.W + 1]) tom[j * T.W + i + k] = 1; }
  let t = ''; for (let j = 0; j < T.H; j++) for (let i = 0; i < T.W; i++) { const k = j * T.W + (eu.dir > 0 ? i : T.W - 1 - i); t += T.cel[k] ? tom[k] ? 2 : 1 : 0; }
  return { x: Math.round(-eu.dir * C.CASTELO_X / C.QUADRO) - T.L, z: -T.A, w: T.W, h: T.H, cel: C.QUADRO, t };
}
const alvoDe = (i, j) => { const T = J.terra, a = Math.round(C.CASTELO_X / C.QUADRO), x = eu.dir > 0 ? i - T.L - a : a + T.L - i - 2, z = j - T.A; return [x, z, x + 2, z + 2]; };
function guia() {
  const k = plano || (escolhe ? 'heroi' : null), m = []; if (selB && !selB.castelo && selB.D && (selB.D.torre || selB.D.raio)) m.push([c2(selB.x), c2(selB.z), selB.D.torre ? selB.D.alc : selB.D.raio, '#fff0b0', .5, 0, .97]);
  if (!k && marcada === null) return m.length ? { marcas: m } : null; const g = { marcas: m, livres: quadros(), ok: 1 }; let q = marcada === null ? null : [...J.terra.q[marcada], marcada]; if (plano) q = P.req.r ? cantoEm({ x: P.req.r[0], z: P.req.r[1] }) : null; if (!q) return g;
  g.alvo = alvoDe(q[0], q[1]); g.ok = q[2] >= 0 && livre(q[2]) ? 1 : 0; if (!plano) return g; const x = c2((g.alvo[0] + 1) * C.QUADRO), z = c2((g.alvo[1] + 1) * C.QUADRO), D = plano === 'heroi' ? null : C.defDe(eu.raca, plano), r = D && (D.torre ? D.alc : D.raio); if (r) m.push([x, z, r, '#fff0b0', .5, 0, .97]);
  return Object.assign(g, { mod: P.mod(casaMod(eu.raca, plano === 'heroi' ? heroiLivre() || herois[0] : plano), 1), x, z, rot: c3(eu.dir * Math.PI / 2), esc: .36 });
}
// o chão da base no tema da raça que deu o castelo: quatro tons, a cor do desenho, o desenho (0 liso, 1 calçamento, 2 lajes, 3 manchas de terra, 4 tábuas, 5 labirinto) e o que enfeita a borda
const NEUTRO = [['#8f8674', '#9b927f', '#a69d8a', '#b2a996'], '#857c6b', 0, []], CHAO = {
  humano: [['#a39a86', '#aea591', '#b9b09c', '#c4bba7'], '#7f7765', 1, ['lt_flor', 'lt_tufo']], orc: [['#a2592f', '#ae6436', '#b96f3e', '#c57b48'], '#8f4c28', 3, ['lt_pedra', 'lt_pedram']],
  morto: [['#565a63', '#60646e', '#6a6f79', '#757a85'], '#4b5059', 3, ['lt_pantano1', 'lt_pedra']], elfo: [['#3f9a52', '#49a85b', '#55b566', '#66c274'], '#a6e07a', 0, ['lt_flor', 'lt_flor', 'lt_tufo']],
  anao: [['#7c8794', '#8793a0', '#939fac', '#a0acb8'], '#55606c', 2, ['lt_pedran', 'lt_neve1']], demonio: [['#4a2c2c', '#553232', '#603938', '#6b4140'], '#3d2424', 3, ['lt_pedra', 'lt_paredao']],
  goblin: [['#8a6a3c', '#967444', '#a27f4d', '#ae8a57'], '#5d4524', 4, ['lt_pedram', 'lt_tufo']], troll: [['#5b6b38', '#657640', '#708148', '#7c8d52'], '#3f4c26', 0, ['lt_pantano1', 'lt_pantano2', 'lt_tufo']],
  anjo: [['#aaacba', '#babcc9', '#cad0d9', '#e0daca'], '#878da6', 2, ['lt_pedran', 'lt_neve1']],
  mino: [['#c09a62', '#cba56c', '#d5b077', '#dfbb84'], '#94703f', 5, ['lt_outono1', 'lt_pedra']] };
let tema = null;   // o que mudou no chão desde o último pedido, para o Godot repintar
const temaDe = l => CHAO[J.castelos[l].raca.castelo] || NEUTRO, linhaDe = q => [...q[0], q[1], q[2]];
const tons = () => { const b = [temaDe(0), temaDe(1)], esc = q => [q[0].map(c => '#' + [1, 3, 5].map(i => Math.round(parseInt(c.slice(i, i + 2), 16) * .8).toString(16).padStart(2, '0')).join('')), q[1], 0]; return [['#4f9a38', '#5aa840', '#67b549', '#76c455'], ['#a8834e', '#b48f58', '#be9a63', '#c9a66f'], ...b.map(linhaDe), ...b.map(esc).map(linhaDe)]; };
// quanto o ponto está dentro do território: acima de zero, dentro. A borda é arredondada e passa um pouco dos quadradinhos
function fundura(c, x, z) {
  const T = J.terra, u = (c.dir * x + C.CASTELO_X) / C.QUADRO + T.L, v = z / C.QUADRO + T.A, tem = (i, j) => i >= 0 && j >= 0 && i < T.W && j < T.H && (T.cel[j * T.W + i] || Math.abs(i + .5 - T.L) < 3 && Math.abs(j + .5 - T.A) < 3); let m = 9;
  for (let j = Math.floor(v) - 3; j <= v + 3; j++) for (let i = Math.floor(u) - 3; i <= u + 3; i++) if (tem(i, j)) m = Math.min(m, Math.hypot(Math.max(0, i - u, u - i - 1), Math.max(0, j - v, v - j - 1))); return 1.15 + Math.sin(x * .9 + z * .4) * .22 + Math.sin(z * 1.1 - x * .5) * .22 - m;
}
function enfeites(l) {   // pedras, flores e mato do tema, só na faixa de fora, onde não se constrói
  const c = J.castelos[l], q = temaDe(l)[3], n = P.ruido, r = []; if (!q.length) return r;
  for (let k = 0; k < 5200 && r.length < 130; k++) { const x = c.x + (n(k, 21, l) * 2 - 1) * (J.HX + 4), z = (n(k, 22, l) * 2 - 1) * (J.HZ + 4), f = fundura(c, x, z); if (c.muros.some(m => Math.hypot(x - m.x,z - m.z) < 2.2) || f > .3 || f < -.75 || (x - c.x) * c.dir > 0 && Math.abs(z) < J.LZ * .66) continue; const m = q[k % q.length], leve = m === 'lt_flor' || m === 'lt_tufo'; if (!leve && r.some(a => Math.hypot(a[1] - x, a[3] - z) < 2.4)) continue; r.push([m, c2(x), 0, c2(z), c2(n(k, 23, 1) * 6.28), c2((leve ? .7 : /pedra/.test(m) ? .5 : /paredao/.test(m) ? .32 : .55) + n(k, 24, 1) * .3)]); }
  return r;
}
const TIPO = { tropas: 'Tropas', base: 'Base', pesq: 'Time' };
function voto() {
  const c = J.castelos[eu.lado]; if (!J.votando() || J.fim) return null;
  if (!c.falta) return { espera: true, c: [], t: [], falta: Math.ceil(J.castelos[1 - eu.lado].falta) };
  const g = (q, casa) => c.racas.map(r => { const B = C.BONUS[r][q], v = J.js.filter(p => p.lado === eu.lado && c.voto[q][p.i] === r).map(p => p === eu ? 'você' : p.nome); return { r, mod: r + casa, n: B.nome, b: B.curto, d: `${RACAS[r].nome}. ${B.texto}`, v: v.length ? `${v.length} voto${v.length > 1 ? 's' : ''}: ${v.join(', ')}` : 'sem votos', meu: c.voto[q][eu.i] === r ? 1 : 0 }; });
  return { falta: Math.ceil(c.falta), c: g('castelo', '_sede'), t: g('torres', '_torre') };
}
function painelHud() {
  $('placar').hidden = true; hud(); const gr = ['tropas', 'base', 'pesq'].map(g => ({ id: g, nome: TIPO[g], sub: g === 'tropas' ? $('h-tropas').textContent : '', bt: CMD.filter(c => c.g === g).map(c => P.bt(c, c.k === 'heroi' ? { ic: 'coroa', cor: '#d09010' } : c.k === 'wisp' ? { img: trabalhador(eu.lado).id } : c.p ? { ic: c.k === 'armas' ? 'armas' : c.k, cor: { armas: '#b0483a', couraca: '#4a78b0', muralha: '#8a7a5a' }[c.k] } : { img: c.g === 'base' ? casaMod(eu.raca, c.k) + '@1' : c.k })) }));
  const upgrades = gr.find(g => g.id === 'pesq');
  upgrades.col = 3; upgrades.larg = 84;
  upgrades.sub = 'Torres da muralha · ' + J.castelos[eu.lado].torres + '/' + C.MAX_TORRES;
  for (const b of upgrades.bt) b.rotulo = PESQUISAS[b.id].nome;
  const so = [], b = $('c-skill'); if (!J.fim) { so.push({ id: 'skill', t: 'F', ic: DESENHO_SKILL[eu.raca], cor: COR[eu.raca], a: $('c-skill').querySelector('small').textContent, m: '', nv: '', ok: b.cls.has('pode') ? 1 : 0, h: c3(Math.min(1, eu.skill / C.SKILL.cd)) }); if (!$('c-carta').hidden) so.push({ id: 'carta', t: 'C', ic: 'estrela', cor: '#ffb13d', a: 'Cartinha', m: '', nv: String(eu.ofertas.length), ok: 1 }); }
  const o = eu.ofertas[0], cs = [eu.lado, 1 - eu.lado].map((l, i) => [`${i ? 'Inimigo' : 'Seu castelo'}  ${dec(Math.ceil(J.castelos[l].hp))}`, c3(J.castelos[l].hp / J.castelos[l].vida), CORES[l * 3], 'd:castelo:' + l]);
  return { rec: [['ouro', $('t-ouro').textContent, $('t-renda').textContent, 'd:ouro'], ['madeira', $('t-mad').textContent, $('t-rendam').textContent, 'd:madeira'], ['trabalho', String(eu.wisps), '', 'c:wisp']], tempo: [$('t-tempo').textContent, ''], ba_topo: cs, gr, so, fi: dadosFicha(), vo: voto(),
    ca: $('cartas').hidden ? null : { t: 'Escolha uma cartinha' + (eu.ofertas.length > 1 ? ` (${eu.ofertas.length} esperando)` : ''), dp: 1, l: o.map(k => { const q = CARTAS[k]; return { n: q.nome, r: RAR[q.r][0], cor: RAR[q.r][1], x: q.texto, ic: DESENHO[k] }; }) },
    mi: Object.keys(CARTAS).filter(k => eu.cartas[k]).map(k => ['d:carta:' + k, DESENHO[k], RAR[CARTAS[k].r][1], eu.cartas[k]]), ba: P.balao(), pl: placar ? tabela() : null, mm: mm(), fim: $('fim').hidden ? null : { t: $('f-tit').textContent, x: $('f-txt').textContent, tab: tabela() } };
}
function abrir(m) {
  J = C.novo(m.net || { jogadores: [{ nome: m.nome, raca: m.raca, lado: m.lado }], n: m.n, dif: m.dif, semente: m.semente }); anda = m.net ? P.passos(J, m.net) : null; eu = J.js[J.meu]; M = P.mundo(); M.COR = COR; M.chao = () => P.req.r ? { x: P.req.r[0], z: P.req.r[1] } : null; M.casaX = -eu.dir * C.CASTELO_X; M.casa = () => { M.vista.x = M.casaX; M.vista.z = 0; }; M.vista = { x: M.casaX, z: 0, d: 48, vd: 48 };
  tema = null; pausa = false; plano = marcada = casa = selB = selU = null; vender = 0; ocupa.clear(); ultAtaque = -99; adiada = false; ofertas = 0; cartaAte = 0; pronta = false; placar = false; alvoB = null; ultObra = ultGuia = '';
  const t = Object.keys(RACAS[eu.raca].tropas); herois = Object.keys(RACAS[eu.raca].herois); escolhe = false; CMD = [...t.map((k, i) => ({ g: 'tropas', k, t: TECLAS[i], D: RACAS[eu.raca].todas[k] })), { g: 'tropas', k: 'heroi', t: 'I', D: { nome: 'Casa de herói', curto: 'Herói', heroi: 1 } }, { g: 'base', k: 'mercado', t: 'S', D: COMUNS.mercado }, ...Object.keys(RACAS[eu.raca].casas).map((k, i) => ({ g: 'base', k, t: 'AHJ'[i], D: RACAS[eu.raca].casas[k] })), { g: 'base', k: 'wisp', t: 'D', D: WISP, p: 1 }, ...Object.keys(PESQUISAS).map((k, i) => ({ g: 'pesq', k, t: 'ZXC'[i], D: PESQUISAS[k], p: 1 }))];
  for (const l of [0, 1]) $('cas-' + l).lado = l ? 1 - eu.lado : eu.lado; msg(`Você é o time ${TIME[eu.lado].toLowerCase()}, ${eu.lado ? 'à direita' : 'à esquerda'}. A tropa anda e luta sozinha.`); msg('Clique numa tropa do painel e depois num lugar livre do quadriculado.', 'bom');
  const LX = J.LX, LZ = J.LZ, X0 = Math.ceil(LX + 24), Z0 = Math.ceil(LZ + 26), n = P.ruido, itens = [], arv = [];
  const base = J.castelos.map(c => (x, z) => Math.abs(x - c.x) > J.HX + 5 || Math.abs(z) > J.HZ + 5 ? -9 : fundura(c, x, z));
  const terra = (x, z) => { let t = (LZ * .62 + Math.sin(x * .45) * .8 + Math.sin(x * .17 + 2) * 1.2 - Math.abs(z)) * .5 + .1; const l = x < 0 ? 0 : 1, b = base[l](x, z); if (b > 0) return b > .45 ? 2 + l : 4 + l; if ((x - J.castelos[l].x) * J.castelos[l].dir < 0) t = 0; return t > .5 ? 1 : 0; };
  for (let k = 0; k < 6500 && arv.length < 1100; k++) { const x = (n(k, 1, 3) * 2 - 1) * (X0 - 1), z = (n(k, 2, 5) * 2 - 1) * (Z0 - 1), f = Math.max(Math.abs(x) - LX, Math.abs(z) - LZ); if (f > 1.6) { const a = { x, z, s: 1 + n(k, 4, 4) * .9 }; arv.push(a); itens.push(['lt_floresta' + (1 + Math.floor(n(k, 3, 7) * 3)), c2(x), 0, c2(z), c2(n(k, 1, 1) * 6.28), c2(a.s * .92)]); } }
  for (let k = 0; k < 2600; k++) { const l = k % 2, c = J.castelos[l], x = c.x + (n(k, 31, 3) * 2 - 1) * (J.HX + 2), z = (n(k, 32, 5) * 2 - 1) * (J.HZ + 2), f = base[l](x, z); if (f > -1.6 || terra(x, z) || c.muros.some(m => Math.hypot(x - m.x,z - m.z) < 2.5)) continue; const atras = f < -2.4 && (x - c.x) * c.dir < J.HX * .55; if (atras && !arv.some(a => Math.hypot(a.x - x, a.z - z) < 2.6)) { const a = { x, z, s: 1 + n(k, 4, 4) * .8 }; arv.push(a); itens.push(['lt_floresta' + (1 + Math.floor(n(k, 3, 7) * 3)), c2(x), 0, c2(z), c2(n(k, 1, 1) * 6.28), c2(a.s * .9)]); } else if (k % 3 === 0) itens.push([n(k, 5, 5) > .85 ? 'lt_flor' : 'lt_tufo', c2(x), 0, c2(z), c2(k % 6.28), c2(.5 + n(k, 7, 7) * .4)]); }
  for (const l of [0, 1]) itens.push(...enfeites(l));
  for (let k = 0; k < 40; k++) itens.push(['lt_pedra', c2((n(k, 6, 3) * 2 - 1) * LX), 0, c2((k % 2 ? 1 : -1) * (LZ + .9 + n(k, 3, 1))), c2(k % 6.28), c2(.5 + n(k, 9, 1) * .7)]);
  for (let k = 0; k < 1700; k++) { const x = (n(k, 8, 1) * 2 - 1) * LX, z = (n(k, 9, 2) * 2 - 1) * LZ; if (Math.abs(z) > LZ * .68 && Math.abs(x) < C.CASTELO_X - J.HX) itens.push([n(k, 5, 5) > .93 ? 'lt_flor' : 'lt_tufo', c2(x), 0, c2(z), c2(k % 6.28), c2(.45 + n(k, 7, 7) * .4)]); }
  matas = [0, 1].map(l => { const c = J.castelos[l], f = a => Math.max(Math.abs(a.x - c.x) - J.HX, Math.abs(a.z) - J.HZ) + (Math.abs(a.x) > LX ? -3 : a.z > 0 ? 2.5 : 0); return arv.filter(a => Math.abs(a.x - c.x) < J.HX + 7).sort((a, b) => f(a) - f(b)).slice(0, 90); }); bandos = J.js.map(() => []);
  return { dt: DT, cores: [...J.js.map(p => p.cor), CORES[0], CORES[3]], meu: eu.i, mapa: { chao: P.grade(-X0, -Z0, X0, Z0, .5, terra), tons: tons(), ceu: '#2f6b3a', itens, vista: [M.vista.x, 0, 48, 16, 74], lim: [-LX + 8, -LZ + 3, LX - 8, LZ - 1], mini: [-LX - 1, -LZ - 1, LX + 1, LZ + 1] }, hud: painelHud(), ob: obras(false), u: gente(false), p: [] };
}
let ultObra = '', ultGuia = '', anda = null;
function tecla(m) {
  const k = m.k; if (k === ' ') return Math.abs(M.vista.x - M.casaX) < 12 ? frente() : M.casa(); if (/^[123]$/.test(k) && escolhe) return comando(herois[k - 1]); if (/^[123]$/.test(k) && !$('cartas').hidden) return pegarCarta(k - 1); if (k === 'C' && eu.ofertas.length) return comando('carta');
  const c = CMD.find(c => c.t === k), q = c ? c.k : { F: 'skill', G: 'evoluir', V: 'vender' }[k]; if (q) comando(q);
}
function pedido(m) {
  if (m.v) { M.vista.x = m.v[0]; M.vista.z = m.v[1]; M.vista.vd = m.v[2]; } const vx = M.vista.x, vz = M.vista.z; if (m.sobre !== undefined) alvoB = m.sobre ? { dataset: { [m.sobre[0] === 'c' ? 'c' : 'dica']: m.sobre.slice(2) } } : null; const r = { t: m.t };
  switch (m.t) {
    case 'q': P.passa(m.dt); if (anda) anda(m.net || []); else for (let i = 0; i < m.n; i++) J.passo(); eventos(); uiT += m.dt; r.u = gente(true); r.p = tiros(true); if (uiT > .15) { uiT = 0; r.hud = painelHud(); } { const s = obras(true), h = JSON.stringify(s); if (h !== ultObra) { ultObra = h; r.ob = s; } } break;
    case 'cmd': if (m.k.startsWith('voto:')) { const [, q, raca] = m.k.split(':'); if (ordena({ t: 'voto', q, raca })) som('ordem'); } else comando(m.k); break;
    case 'clique': if (m.b === 2) cancela(); else clicou(0, 0, m.shift); break;
    case 'carta': if (m.i < 0) adiada = true; else pegarCarta(m.i); break;
    case 'tecla': if (m.k === 'P') r.menu = 1; else tecla(m); break; case 'esc': if (!cancela()) r.menu = 1; break; case 'placar': placar = !!m.liga; break; case 'pausa': pausa = !!m.liga; break;
  }
  if (tema) { r.tema = tema; tema = null; } if (m.t !== 'q') r.hud = painelHud(); { const g = guia(), h = JSON.stringify(g); if (h !== ultGuia) { ultGuia = h; r.guia = g; } } r.cur = plano ? 'mira' : ''; if (M.vista.x !== vx || M.vista.z !== vz) r.cam = [c2(M.vista.x), c2(M.vista.z)]; return r;
}
module.exports = { abrir, pedido, get J() { return J; }, get eu() { return eu; } };
