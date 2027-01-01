// Regras do Troll and Elves, sem tela. Roda igual no navegador, no servidor e nos testes.
// Construções, preços, danos, itens e mapas são os do modo "Troll vs Elves 4" do Dota 2: os números ficam em elfos_tabela.js e os layouts em elfos_mapas.js.
// Todos na sala calculam a mesma partida: aqui só entram + - * / e raiz quadrada, que dão o mesmo resultado em qualquer máquina.
// Nada de Math.random, seno, potência ou hypot neste arquivo.
(g => {
  const no = typeof module !== 'undefined' && module.exports, T0 = no ? require('./elfos_tabela.js') : g.TabelaElfos, DESENHOS = no ? require('./elfos_mapas.js') : g.MapasElfos, Itens = no ? require('./itens.js') : g.Itens;
  const DT = .1, L = 1.6, U = L / 64;   // L: lado de um quadro. U: uma medida do Dota na nossa (64 dela são um quadro)
  const MATA = 0, ESTRADA = 1, CLAREIRA = 2, TOCA = 3, ARVORE = 4, VEDADO = 5;   // ESTRADA: chão fora das bases. CLAREIRA: dentro de uma base. ARVORE: de colher, barra o caminho e a vista. VEDADO: a entrada das bases, onde não se constrói
  const LB = 64000;   // quanto vale em ouro uma madeira na cabana do Troll
  /* A velocidade da partida, como no mapa do Dota: o relógio anda igual. vezes: o que todos ganham de ouro e madeira. troll: ouro com que ele começa.
     cedo: até quando quem cai só volta como Anjo. teto: o máximo de ouro e de madeira que se guarda. anda: a maior velocidade. golpe e volta: quanto enche e quanto sobra da barra antifeed. recarga: das magias e dos itens do Troll */
  const VELOCIDADES = { 1: { vezes: 1, troll: 0, cedo: 300, teto: 1e6, anda: 550, golpe: 2, volta: .75, recarga: 1 }, 2: { vezes: 2, troll: 300, cedo: 240, teto: 1e6, anda: 650, golpe: 2.5, volta: .5, recarga: .5 }, 4: { vezes: 4, troll: 800, cedo: 180, teto: 2e6, anda: 900, golpe: 3, volta: 0, recarga: .35 } };

  /* ---- mapas ---- */
  const MAPAS = {}; for (const k in DESENHOS) { const d = DESENHOS[k]; MAPAS[k] = { nome: d.nome, tema: d.tema, tam: d.duelo ? 'Duelo' : 'Grande', elfos: d.duelo ? 1 : 11, ideal: d.duelo ? [1, 1] : [3, 11], duelo: !!d.duelo, bases: d.bases.length }; }

  /* ---- construções: o texto é nosso, os números vêm da tabela. tam: quadros de lado; max: quantas por Elfo; ve: até onde enxerga ---- */
  const OBRAS = {
    muro: { nome: 'Muralha', tam: 2, max: 2, ve: 900, texto: 'Fecha a base. O Troll precisa derrubar; os Elfos passam. Cada golpe dele enche a barra antifeed: cheia, ela deixa de dar ouro a ele por 1 minuto.' },
    casa: { nome: 'Tenda', tam: 4, max: 1, ve: 900, texto: 'Dá ouro o tempo todo, e cada nível dá o dobro. Vira Quartel e, no fim, Banco.' },
    torre: { nome: 'Torre', tam: 2, max: 30, ve: 650, texto: 'Atira no Troll. Evolui por caminhos diferentes, cada um com um poder.' },
    mercador: { nome: 'Mercador', tam: 4, max: 2, ve: 450, texto: 'Troca ouro por madeira e libera quase tudo. O preço é o mesmo para todos: sobe quando alguém compra e cai quando alguém vende.' },
    guilda: { nome: 'Guilda dos Trabalhadores', tam: 4, max: 2, ve: 450, texto: 'Treina o trabalhador, que conserta a base. Cada Elfo tem um.' },
    natureza: { nome: 'Mãe Natureza', tam: 4, max: 3, ve: 450, texto: 'Cria os wisps, que tiram madeira das árvores, e os Wisps Dourados, que viram Minas de Ouro.' },
    mina: { nome: 'Mina de Ouro', tam: 2, max: 15, ve: 0, direto: true, texto: 'Dá ouro até acabar. Cada uma gasta um Wisp Dourado e se paga em madeira.' },
    lab: { nome: 'Laboratório', tam: 4, max: 2, ve: 450, texto: 'Libera a Muralha Dracônica, as torres da 9 em diante e o trabalhador 5.' },
    bandeira: { nome: 'Bandeira', tam: 1, max: 1, ve: 900, texto: 'Marca a base como sua: ninguém mais constrói nela. É de graça, e a Pedra 4 precisa dela.' }
  };
  for (const k in OBRAS) OBRAS[k].nv = T0.OBRAS[k];
  const { WISPS, TRABALHADORES, ITENS, LOJAS } = T0; for (const k of ['disable_repair', 'disable_repair_2']) ITENS[k].unico = 'reparo';
  // que cara tem o tiro de cada torre, e o que o poder dela faz em palavras
  const tiroDe = n => n.fim ? 'raio' : n.veneno ? 'veneno' : n.gelo ? 'gelo' : n.critico ? 'espinho' : n.auraArm ? 'acido' : n.pilha ? 'raio' : n.cabeca || n.auraAlc || n.lamina ? 'flecha' : 'pedra', tamDe = (k, n) => n && n.tam || OBRAS[k].tam;
  const alcDe = nv => { const n = OBRAS.torre.nv[nv - 1]; return n.alc + (n.maisAlc || 0); };
  const ALC = nv => alcDe(nv) * U;

  /* ---- magias: alvo = 'chao', 'obra', 'troll' (quem estiver perto do clique) ou nada. vezes: quanto dura cada vez seguida no mesmo alvo ---- */
  const MAGIAS = {
    elfo: {
      raiz: { nome: 'Raízes', texto: 'Prende o Troll, que também não bate nem fica invisível. Repetidas no mesmo Troll, duram menos.', cd: 32, alc: 450, alvo: 'troll', vezes: [4.5, 2.5, 2, .3], esquece: 25 },
      silencio: { nome: 'Silêncio', texto: 'O Troll não usa magia nem item por 1,5 s.', cd: 45, alc: 600, alvo: 'troll', dur: 1.5 },
      glifo: { nome: 'Glifo', texto: 'A construção não perde vida por 12 s. Repetido na mesma, dura menos.', cd: 300, alc: 400, alvo: 'obra', vezes: [12, 8, 4, 2], esquece: 120 },
      salto: { nome: 'Salto', texto: 'Some e aparece adiante, até por cima das árvores.', cd: 32, alc: 1000, alvo: 'chao' },
      onda: { nome: 'Onda de Fúria', texto: 'Empurra para longe os Elfos e Anjos que estiverem colados em você.', cd: 3, raio: 300 }
    },
    troll: {
      revela: { nome: 'Revelar Área', texto: 'Mostra por 15 s tudo o que houver num círculo enorme, em qualquer lugar do mapa. Guarda 2 cargas.', cd: 60, alvo: 'chao', raio: 2400, dur: 15, cargas: 2 },
      sumir: { nome: 'Invisibilidade', texto: 'Fica invisível e muito mais rápido por 20 s, ou até bater. Só a Torre da Visão enxerga.', cd: 25, dur: 20, vel: 300 },
      teleporte: { nome: 'Teleporte', texto: 'Depois de 2,8 s parado, volta para a base.', cd: 40, canal: 2.8 },
      onda: { nome: 'Onda de Fúria', texto: 'Empurra para longe os Elfos e Anjos que estiverem colados em você.', cd: 3, raio: 150 }
    },
    hiena: { teleporte: { nome: 'Teleporte', texto: 'Depois de 2,8 s parado, volta para a base.', cd: 40, canal: 2.8 } },
    fada: {
      salto: { nome: 'Salto', texto: 'Some e aparece adiante, até por cima das árvores.', cd: 32, alc: 1000, alvo: 'chao' },
      pressa: { nome: 'Pressa', texto: 'Corre muito mais por 5 s.', cd: 45, dur: 5, vel: 500 },
      atordoa: { nome: 'Atordoar', texto: 'O Troll para por 1 s.', cd: 300, alc: 600, alvo: 'troll', dur: 1 },
      esconde: { nome: 'Esconder', texto: 'Depois de 1 s parado, fica invisível até se mexer.', cd: 0, canal: 1 },
      rouba: { nome: 'Roubar Ouro', texto: 'Do lado da cabana do Troll, rouba ouro para os Elfos a cada segundo. Só depois de 5 minutos de partida.', cd: 0, alc: 300, canal: 1 }
    }
  };
  // de que raça é cada boneco deste jogo, e qual boneco dela é usado
  const ELENCO = { elfo: ['elfo', 'druida'], fada: ['elfo', 'fada'], wisp: ['elfo', 'wisp'], trab: ['elfo', 'pm_elfo_engenheiro_1'], troll: ['troll', 'brigao'], hiena: ['troll', 'hiena'] };
  const TROLL = { vida: 500, dano: 5, vel: 380, ve: 1200, longe: 370, alc: 1.7, bate: 1.7, solta: 30, duelo: 60 }, ENT = { vida: 1, vel: 360, ve: 1200, conserta: 2, mao: 5 }, HIENA = { vida: 500, dano: 5, vel: 330, ve: 800, volta: 60, parte: .4, cedo: .2 }, FADA = { vida: 25, regen: .1, vel: 300, ve: 1400, volta: 10 };
  // a cabana do Troll: o que cada nível custa e quanto dá a cada Troll e Lobo por segundo. cad: soma no ritmo de todos; troca: passa sozinha o ouro que sobra para madeira
  const CABANA = [{ ganha: 1 }, { ouro: 190, ganha: 2 }, { ouro: 320, ganha: 4 }, { ouro: 480, ganha: 8 }, { madeira: 96, ganha: 1024, cad: 200, troca: 1 }, { madeira: 256, ganha: 2048, cad: 200, troca: 1 }], CABANA1 = [{ ganha: 1 }, { ouro: 180, ganha: 2 }, { ouro: 300, ganha: 4 }, { ouro: 480, ganha: 8 }, { ouro: 1200, ganha: 16 }];
  for (const l of [CABANA, CABANA1]) for (const n of l) { n.ouro ||= 0; n.madeira ||= 0; }
  const FONTE = { raio: 900, cura: .004 / .03 }, CAD = [20, 600], TIRO = 1250, WISP = { vel: 240, max: 15, dura: 900, ate: 2400 }, DOURADO = { madeira: 2, dura: 300, max: 15, vida: 10, arm: 10 }, CONSTRUTOR = { vel: 270, ve: 400 };
  const INICIO = { ouro: 30 }, MADEIRA = { base: 150, sobe: 5, menos: 15, min: 10 }, VENDA = .5, ANTIFEED = { dura: 60 }, CAIU = { ouro: .1, bandeira: 60 };
  const CORES = ['#2f6fe0', '#22a6c9', '#7b5be0', '#37a04a', '#e0b52e', '#d13f8c', '#8fce3a', '#5b8fd6', '#c77bff', '#2fc49a', '#f0a04a'], COR_TROLL = ['#d8342c', '#e8622a'];
  const NOMES = ['Dona Figueira', 'Seu Ipê', 'Zé Jatobá', 'Tia Peroba', 'Cida Samambaia', 'Vovó Raiz', 'Chico Galho', 'Beto Broto', 'Rita Mangue', 'Juca Pinheiro', 'Nega Aroeira', 'Tonho Casca'], NOMES_T = ['Grumbo', 'Zanzibuka', 'Rasga-Mato'];
  const lista = (n, f) => Array.from({ length: n }, (_, i) => f(i)), armadura = a => a >= 0 ? 1 / (1 + .06 * a) : 2 - 1 / (1 - .06 * a);   // quanto do golpe passa por esta defesa

  /* ---- abre o desenho de um mapa: sempre o mesmo para o mesmo nome ---- */
  const prontos = {}, B64 = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
  function montarMapa(nome) {
    if (prontos[nome]) return prontos[nome]; const d = DESENHOS[nome], { W, H } = d, t = new Uint8Array(W * H), de = new Uint8Array(W * H), arvores = [], valor = {}; for (let i = 0; i < 64; i++) valor[B64[i]] = i;
    for (let q = 0; q < W * H; q++) t[q] = valor[d.chao[Math.floor(q / 6)]] >> q % 6 & 1 ? ESTRADA : MATA; const chaoEm = (i, j) => i >= 0 && j >= 0 && i < W && j < H && t[j * W + i] !== MATA && t[j * W + i] !== ARVORE;
    { const [a, b, c, e] = d.loja; for (let j = b; j < e; j++) for (let i = a; i < c; i++) if (i >= 0 && j >= 0 && i < W && j < H && t[j * W + i] === ESTRADA) t[j * W + i] = TOCA; } for (const [a, b, c, e] of d.vedado) for (let j = b; j < e; j++) for (let i = a; i < c; i++) if (t[j * W + i] === ESTRADA) t[j * W + i] = VEDADO;
    { let q = 0; for (const s of d.arvores.split(' ')) { q += parseInt(s, 36); const a = { i: q % W, j: Math.floor(q / W), base: -1 }; arvores.push(a); for (const k of [0, 1, W, W + 1]) t[q + k] = ARVORE; } }
    // as bases: o lado de dentro é o chão que o Troll só alcança passando pelas muralhas
    const clareiras = []; d.bases.forEach(b => {
      if (!b.muros) return; const c = { id: clareiras.length, r: b.r, muros: b.muros, muro: b.muros[0], lado: b.lado, area: 0 }, [dx, dz] = [[0, -1], [0, 1], [-1, 0], [1, 0]][b.lado], u = b.muros[1] || b.muros[0], mx = (b.muros[0][0] + u[0]) / 2 + 1, mz = (b.muros[0][1] + u[1]) / 2 + 1;
      const veda = new Set(); for (const [i, j] of b.muros) for (const k of [0, 1, W, W + 1]) veda.add(j * W + i + k); const bom = (i, j) => chaoEm(i, j) && !veda.has(j * W + i), dois = (i, j) => bom(i, j) && bom(i - 1, j) && bom(i, j - 1) && bom(i - 1, j - 1);
      const perto = (x, z, s) => { let m = null, md = 1e9; for (let r = 2; r < 7; r++) for (let k = -3; k <= 3; k++) { const i = Math.round(x + dx * r * s + dz * k), j = Math.round(z + dz * r * s + dx * k), v = (r - 3) * (r - 3) + k * k; if (v < md && dois(i, j)) { md = v; m = [i, j]; } } return m; }, den = perto(mx, mz, -1), fora = perto(mx, mz, 1); if (!den || !fora) return;
      const x0 = Math.min(...b.r.map(r => r[0])) - 5, z0 = Math.min(...b.r.map(r => r[1])) - 5, x1 = Math.max(...b.r.map(r => r[2])) + 5, z1 = Math.max(...b.r.map(r => r[3])) + 5, visto = new Set([den[1] * W + den[0]]), fila = [den], dela = [];
      while (fila.length) { const [i, j] = fila.pop(); for (const [a, q] of [[i, j], [i - 1, j], [i, j - 1], [i - 1, j - 1]]) { const k = q * W + a; if (!de[k] && t[k] !== TOCA) { de[k] = c.id + 1; dela.push(k); } } for (const [a, q] of [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]) if (a > x0 && q > z0 && a < x1 && q < z1 && !visto.has(q * W + a) && dois(a, q)) { visto.add(q * W + a); fila.push([a, q]); } }
      if (dela.length < 60) { for (const k of dela) de[k] = 0; return; } let sx = 0, sz = 0; for (const k of dela) { if (t[k] === ESTRADA) t[k] = CLAREIRA; sx += k % W; sz += Math.floor(k / W); } for (const k of veda) if (!de[k]) de[k] = c.id + 1;
      c.area = dela.length; c.x = (sx / dela.length + .5) * L; c.z = (sz / dela.length + .5) * L; c.porta = [fora[0] * L, fora[1] * L]; c.dentro = [den[0] * L, den[1] * L]; c.frente = den; c.porte = c.area < 260 ? 'pequena' : c.area < 520 ? 'grande' : 'enorme'; c.chao = dela.sort((a, b) => a - b); clareiras.push(c);
    });
    for (const a of arvores) { const q = a.j * W + a.i; for (const k of [q - 1, q + 2, q - W, q + 1 - W, q + W + W, q + W + W + 1, q + W - 1, q + W + 2]) if (de[k]) a.base = de[k] - 1; }
    const alto = new Float32Array((W + 1) * (H + 1)), cota = new Float32Array(W * H), torto = new Uint8Array(W * H), [X, Z, X2, Z2] = d.loja, casas = d.casas.map(([k, i, j, n, giro]) => ({ k, i, j, n, giro, x: (i + n / 2) * L, z: (j + n / 2) * L })), cab = casas.find(c => c.k === 'cabana');
    return prontos[nome] = { nome, D: MAPAS[nome], W, H, t, de, alto, cota, torto, altura: () => 0, clareiras, arvores, elfos: d.elfos, anjos: d.anjos, toca: { x: cab.x, z: cab.z, r: FONTE.raio * U, X, Z, IX: X2 - X, IZ: Z2 - Z, casas }, LX: W * L, LZ: H * L };
  }

  /* jogadores: pessoas na sala, em ordem. lado: 'elfo', 'troll' ou nada (sorteia). elfos e trolls: quantos de cada na partida
     bots: o computador completa as vagas; sem isso elas ficam vazias, e só o lado sem ninguém ganha um computador */
  function novo({ mapa = 'atenas', elfos = 3, trolls = 1, dif = 1, semente = Math.floor(Date.now() % 1e9), jogadores = [], lado = 'elfo', humano = true, bots = true, vel = 1 } = {}) {
    if (!Object.hasOwn(VELOCIDADES, vel)) vel = 1; const V = VELOCIDADES[vel];
    if (!Object.hasOwn(MAPAS, mapa)) mapa = 'atenas'; const M = montarMapa(mapa), { W, H, t: chao } = M, NIVEIS = M.D.duelo ? CABANA1 : CABANA; trolls = trolls === 2 && !M.D.duelo ? 2 : 1; elfos = Math.max(1, Math.min(M.D.elfos, Math.floor(elfos) || 1)); let s = semente >>> 0 || 1;
    const rnd = () => { s = s + 0x6D2B79F5 | 0; let q = Math.imul(s ^ s >>> 15, 1 | s); q = q + Math.imul(q ^ q >>> 7, 61 | q) ^ q; return ((q ^ q >>> 14) >>> 0) / 4294967296; }, mistura = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    const J = { t: 0, passos: 0, mapa, M, dif, vel, V, semente, js: [], obras: [], voo: [], luz: [], ev: [], fim: null, preco: MADEIRA.base, cabana: 1, NIVEIS, versao: 1, rnd }; let ids = 1, av = 1;   // luz: círculos revelados. av: muda quando alguma torre nasce, evolui ou cai (refaz as auras)
    const dono = new Array(W * H).fill(null), dentro = (i, j) => i >= 0 && j >= 0 && i < W && j < H, quadro = v => Math.floor(v / L);
    const solo = (i, j) => dentro(i, j) && chao[j * W + i] !== MATA && chao[j * W + i] !== ARVORE, livre1 = (i, j) => solo(i, j) && !dono[j * W + i], livre3 = (i, j) => solo(i, j) && (!dono[j * W + i] || dono[j * W + i].k === 'muro'), livre2 = (i, j) => livre1(i, j) && livre1(i - 1, j) && livre1(i, j - 1) && livre1(i - 1, j - 1);   // 2: centro no canto (i, j)
    const passa = { 1: livre1, 2: livre2, 3: livre3 };   // 1: um quadro livre. 2: Troll e Lobo, que não cabem em vão de 1 quadro. 3: Elfo, para quem a Muralha é um portão
    J.passa = (tam, i, j) => passa[tam](i, j);

    /* ---- quem joga de quê ---- */
    const quem = (jogadores.length ? jogadores : humano ? [{ nome: 'Você', lado }] : []).map(q => ({ ...q, humano: true })), T = [], E = [], resto = [];
    for (const q of quem) (q.lado === 'troll' && T.length < trolls ? T : q.lado === 'elfo' && E.length < elfos ? E : resto).push(q); for (const q of mistura(resto)) (T.length < trolls && (E.length >= elfos || rnd() < trolls / (trolls + elfos)) ? T : E.length < elfos ? E : T).push(q);
    const nomes = mistura(NOMES.slice()), nomesT = mistura(NOMES_T.slice()); while (T.length < (bots ? trolls : 1)) T.push({ nome: nomesT.pop() }); while (E.length < (bots ? elfos : 1)) E.push({ nome: nomes.pop() });
    // a ordem dos jogadores é a da sala: as pessoas primeiro
    for (const q of [...quem.filter(q => T.includes(q) || E.includes(q)), ...T.filter(q => !q.humano), ...E.filter(q => !q.humano)]) {
      const troll = T.includes(q), v = troll ? T.indexOf(q) : E.indexOf(q), p = { i: J.js.length, v, nome: q.nome, lado: troll ? 'troll' : 'elfo', papel: troll ? 'troll' : 'elfo', cor: troll ? COR_TROLL[v] : CORES[v], humano: !!q.humano, bot: false, ouro: troll ? M.D.duelo ? TROLL.duelo + (vel === 4 ? V.troll : 0) : V.troll : INICIO.ouro, madeira: 0, bolsa: Itens.nova(), troca: true, vidas: 1, quedas: 0, renda: 0, rendaM: 0, ganho: 0, ganhoTotal: 0, abates: 0, obras: [], wisps: [], dourados: [], trab: null, treina: null, semBandeira: -99, u: null, morreu: 0, escolher: 0, ia: { pensa: 1 + rnd(), base: null, alvo: null, visto: {}, medo: -99, brio: .2 + rnd() * .2, perda: 0, hp: 0, viu: 0, luta: -99, muro: null, ronda: [], rumo: null, sem: -99 } };
      J.js.push(p);
    }
    const elfosDe = () => J.js.filter(p => p.lado === 'elfo'), trollsDe = () => J.js.filter(p => p.lado === 'troll'), nE = E.length, nT = T.length;
    J.meu = J.js.findIndex(p => p.humano); if (J.meu < 0) J.meu = 0;
    // a dificuldade mexe só com o computador do outro lado: o aliado joga sempre no normal. Sem ninguém jogando, ela vale para o Troll
    const contra = p => { const g = J.js.filter(q => q.humano), lado = q => q.eraElfo ? 'elfo' : q.lado; return !(p.humano && !p.bot) && (g.length ? !g.some(q => lado(q) === lado(p)) : p.lado === 'troll'); }, folga = p => contra(p) ? [.7, 1, 1.8, 2.75][dif] : 1;
    J.recarga = (p, s) => p.papel === 'troll' ? s * V.recarga : s;
    const ganha = (p, o) => { p.ouro = Math.min(V.teto, p.ouro + o); p.ganho += o; }, poeM = (p, m) => { p.madeira = Math.min(V.teto, p.madeira + m); };
    // quanto alguém do lado do Troll tem ao todo, em ouro: bolso, madeira e itens
    const valor = J.valor = p => p.ouro + p.madeira * LB + p.bolsa.reduce((s, q) => s + (q ? ITENS[q.k].ouro + ITENS[q.k].madeira * LB : 0), 0);

    /* ---- corpo ---- */
    const feito = (k, p, x, z, tam) => ({ id: ids++, p, k, x, z, px: x, pz: z, dx: 0, dz: 1, tam, vida: 1, hp: 1, cd: 0, golpe: 0, preso: 0, mudo: 0, para: 0, some: 0, lento: 0, pressa: 0, venenos: [], gelos: [], pilha: 0, pilhaAte: 0, raizes: 0, raizAte: 0, canal: 0, faz: '', cargas: null, cds: {}, ordem: null, rota: null, versao: 0, nov: 0, alvo: null, anda: 0, ult: -99, morto: 0, conserta: null, ef: { arm: 0, cad: 0, regen: 0 } });
    function corpo(p, x, z) { const [a, b] = achaLivre(p.lado === 'troll' ? 2 : 1, x, z, 14) || [x / L, z / L], tam = p.lado === 'troll' ? 2 : 3, u = feito(p.papel, p, tam === 2 ? a * L : (a + .5) * L, tam === 2 ? b * L : (b + .5) * L, tam); p.u = u; if (p.papel === 'troll') u.cargas = { revela: { n: 2, t: 0 } }; contas(p, true); return u; }
    function contas(p, cheio) {
      const u = p.u, B = (k, m = 0) => Itens.soma(p.bolsa, ITENS, k) + m, cab = NIVEIS[J.cabana - 1];
      if (p.lado === 'troll') { const D = p.papel === 'troll' ? TROLL : HIENA; p.st = { vida: D.vida + B('vida'), dano: D.dano + B('dano'), cad: Math.min(CAD[1], 100 + B('cad') + (cab.cad || 0)), regen: B('regen'), arm: B('arm'), vel: Math.min(V.anda, D.vel + B('vel')), magica: Math.min(75, B('magica')), semReparo: Itens.maior(p.bolsa, ITENS, 'semReparo') }; }
      else { const D = p.papel === 'fada' ? FADA : ENT; p.st = { vida: D.vida, dano: 0, cad: 100, regen: D.regen || 0, arm: 0, vel: D.vel, magica: 0, semReparo: 0 }; }
      if (u) { const f = cheio ? 1 : u.hp / u.vida; u.vida = p.st.vida; u.hp = u.vida * f; }
      p.renda = 0; p.rendaM = 0; if (p.papel === 'elfo') { for (const b of p.obras) if (!b.obra) p.renda += (nivel(b).ganha || 0) * vel; for (const w of p.wisps) if (w.colhe) p.rendaM += WISPS[w.nv - 1].colhe * vel; } else if (p.lado === 'troll') p.renda = cab.ganha * vel;
    }
    const chefe = () => trollsDe().find(p => p.papel === 'troll' && vivo(p)) || trollsDe().find(p => p.papel === 'troll'), nivel = b => OBRAS[b.k].nv[b.nv - 1], vivo = p => !!p.u && !p.u.morto;
    const d2 = (a, b) => { const x = a.x - b.x, z = a.z - b.z; return x * x + z * z; }, perto = (a, b, r) => d2(a, b) < r * r, dist = (a, b) => Math.sqrt(d2(a, b));
    // da borda da construção, que ocupa n x n quadros
    const meio = (k, i, j, n = OBRAS[k].tam) => ({ x: (i + n / 2) * L, z: (j + n / 2) * L, n }), beira = (u, b) => { const h = b.n * L / 2, x = Math.max(0, Math.abs(u.x - b.x) - h), z = Math.max(0, Math.abs(u.z - b.z) - h); return x * x + z * z; };
    // as auras das torres do mesmo time alcançam umas às outras; a mesma aura não soma duas vezes
    function aura(b) { if (b.av === av) return b.au; b.av = av; const a = b.au = { alc: 0, dano: 0, cad: 0 }; for (const q of J.obras) { if (q.k !== 'torre' || q.obra) continue; const n = nivel(q); if (!n.auraAlc && !n.auraDano && !n.auraCad) continue; const d = d2(q, b), cabe = l => l && d <= l[1] * U * l[1] * U ? l[0] : 0; a.alc = Math.max(a.alc, cabe(n.auraAlc)); a.dano = Math.max(a.dano, cabe(n.auraDano)); a.cad = Math.max(a.cad, cabe(n.auraCad)); } return a; }
    const alcance = J.alcance = b => (alcDe(b.nv) + aura(b).alc) * U, ritmo = b => Math.min(CAD[1], 100 + aura(b).cad + (b.mira ? [28, 56, 84, 110, 138, 166, 194, 222, 250, 278][b.mira.n - 1] || 0 : 0)) / 100 / (nivel(b).cad || 1);
    const danoDe = b => { const n = nivel(b); return n.dano ? ((n.dano[0] + n.dano[1]) / 2 + aura(b).dano) * ritmo(b) : 0; };

    /* ---- enxergar: raio, com mata ou árvore no meio tapando ---- */
    function limpo(ax, az, bx, bz) { let i = quadro(ax), j = quadro(az); const m = quadro(bx), n = quadro(bz), a = i, b = j; if (!dentro(i, j) || !dentro(m, n)) return false; const di = Math.abs(m - i), dj = Math.abs(n - j), si = i < m ? 1 : -1, sj = j < n ? 1 : -1; let e = di - dj; while (i !== m || j !== n) { const q = 2 * e; if (q > -dj) { e -= dj; i += si; } if (q < di) { e += di; j += sj; } if (i === m && j === n) return true; const c = chao[j * W + i]; if ((c === MATA || c === ARVORE) && (Math.abs(i - a) > 1 || Math.abs(j - b) > 1)) return false; } return true; }
    const alcanceDe = u => (u.k === 'troll' ? TROLL.ve : u.k === 'elfo' ? ENT.ve : u.k === 'hiena' ? HIENA.ve : u.k === 'trab' ? CONSTRUTOR.ve : FADA.ve) * U, enxerga = (u, a) => perto(u, a, alcanceDe(u)) && (u.k === 'troll' && perto(u, a, TROLL.longe * U) || limpo(u.x, u.z, a.x, a.z));
    const olhoDe = b => b.obra ? 200 * U : (b.k === 'torre' && nivel(b).ve || OBRAS[b.k].ve) * U; J.limpo = limpo; J.alcanceDe = alcanceDe; J.enxerga = enxerga; J.olhoDe = olhoDe;
    const clareado = (lado, a) => J.luz.some(q => q.lado === lado && perto(q, a, q.r));
    // o lado vê este corpo ou construção agora? Guarda a resposta até o próximo passo
    J.ve = (lado, a) => { if (a.p.lado === lado) return true; if (a.visto !== J.passos) { a.visto = J.passos; a.vendo = olha(lado, a); } return a.vendo; };
    function olha(lado, a) {
      const some = a.some > 0; if (!some && clareado(lado, a)) return true;
      if (!some) for (const p of J.js) if (p.lado === lado && (vivo(p) && enxerga(p.u, a) || p.trab && enxerga(p.trab, a))) return true;
      if (lado === 'troll') return false;
      for (const b of J.obras) { if (some && (b.k !== 'torre' || b.obra || !nivel(b).ve)) continue; const r = olhoDe(b); if (r && perto(b, a, r) && limpo(b.x, b.z, a.x, a.z)) return true; } return false;
    }

    /* ---- caminho: A* nos quadros, depois estica a linha ---- */
    const G = new Int32Array(W * H), DE = new Int32Array(W * H), VEZ = new Int32Array(W * H), FEITO = new Int32Array(W * H); let vez = 0;
    function reta(tam, ax, az, bx, bz) { const f = passa[tam], x = bx - ax, z = bz - az, d = Math.sqrt(x * x + z * z), n = Math.max(1, Math.ceil(d / .5)); for (let k = 0; k <= n; k++) { const px = ax + x * k / n, pz = az + z * k / n; if (tam !== 2) { const q = .34; if (!f(quadro(px - q), quadro(pz - q)) || !f(quadro(px + q), quadro(pz - q)) || !f(quadro(px - q), quadro(pz + q)) || !f(quadro(px + q), quadro(pz + q))) return false; } else { const q = 1.2, a = quadro(px - q), b = quadro(px + q), c = quadro(pz - q), e = quadro(pz + q); for (let j = c; j <= e; j++) for (let i = a; i <= b; i++) if (!livre1(i, j)) return false; } } return true; }
    const noDe = (tam, v) => tam !== 2 ? quadro(v) : Math.round(v / L), pos = (tam, i) => tam !== 2 ? (i + .5) * L : i * L;
    function achaLivre(tam, x, z, raio = 9) { const f = passa[tam], i = noDe(tam, x), j = noDe(tam, z); if (f(i, j)) return [i, j]; let m = null, md = 1e9; for (let b = j - raio; b <= j + raio; b++) for (let a = i - raio; a <= i + raio; a++) if (f(a, b)) { const d = (pos(tam, a) - x) * (pos(tam, a) - x) + (pos(tam, b) - z) * (pos(tam, b) - z); if (d < md) { md = d; m = [a, b]; } } return m; }
    // caminho do Troll como se as construções desse para atravessar (com custo): diz qual é a primeira no meio do caminho
    const semObra = (i, j) => { for (let b = -1; b < 1; b++) for (let a = -1; a < 1; a++) if (!solo(i + a, j + b)) return false; return true; }, obraEm = (i, j) => dono[j * W + i] || dono[j * W + i - 1] || dono[(j - 1) * W + i] || dono[(j - 1) * W + i - 1];
    // ilhas de chão ligado, refeitas quando algo é erguido ou cai: se o alvo está noutra ilha, o caminho vai direto ao ponto alcançável mais perto dele, sem varrer o mapa todo
    const ILHA = { 1: new Int32Array(W * H), 2: new Int32Array(W * H), 3: new Int32Array(W * H) }, ilhaV = { 1: 0, 2: 0, 3: 0 }, pilha = [];
    function ilhas(tam) { const I = ILHA[tam]; if (ilhaV[tam] === J.versao) return I; ilhaV[tam] = J.versao; I.fill(0); const f = passa[tam]; let n = 0; for (let q = 0; q < W * H; q++) { if (I[q] || !f(q % W, Math.floor(q / W))) continue; n++; I[q] = n; pilha.push(q); while (pilha.length) { const k = pilha.pop(), i = k % W, j = (k - i) / W; if (!I[k + 1] && f(i + 1, j)) { I[k + 1] = n; pilha.push(k + 1); } if (!I[k - 1] && f(i - 1, j)) { I[k - 1] = n; pilha.push(k - 1); } if (!I[k + W] && f(i, j + 1)) { I[k + W] = n; pilha.push(k + W); } if (!I[k - W] && f(i, j - 1)) { I[k - W] = n; pilha.push(k - W); } } } return I; }
    const barreira = (u, X, Z) => rota(2, u.x, u.z, X, Z, true);
    function rota(tam, x, z, X, Z, fura) {   // devolve a lista de pontos; sem caminho, vai até o mais perto que dá
      const f = fura ? semObra : passa[tam], de = achaLivre(tam, x, z, 3), at = fura ? [noDe(2, X), noDe(2, Z)] : achaLivre(tam, X, Z); if (!de || !at) return []; const A = de[1] * W + de[0], hq = [], hf = []; let [ti, tj] = at, fim = A, melhor = 1e9, mesma = true; vez++;
      if (!fura) { const I = ilhas(tam), n = I[A], ci = ti, cj = tj; mesma = I[cj * W + ci] === n; if (!mesma) { let m = 1e9; for (let r = 1; r * 10 < m && r < W + H; r++) for (let b = -r; b <= r; b++) { const beira = b === r || b === -r, j = cj + b; if (j < 0 || j >= H) continue; for (let a = -r; a <= r; a += beira ? 1 : 2 * r) { const i = ci + a; if (i < 0 || i >= W || I[j * W + i] !== n) continue; const x = Math.abs(a), z = Math.abs(b), d = x > z ? x * 10 + z * 4 : z * 10 + x * 4; if (d < m) { m = d; ti = i; tj = j; } } } } }
      const h = q => { const a = Math.abs(q % W - ti), b = Math.abs(Math.floor(q / W) - tj); return a > b ? a * 10 + b * 4 : b * 10 + a * 4; };
      const entra = (q, v) => { let i = hq.length; hq.push(q); hf.push(v); while (i) { const p = i - 1 >> 1; if (hf[p] <= v) break; hq[i] = hq[p]; hf[i] = hf[p]; i = p; } hq[i] = q; hf[i] = v; }, sai = () => { const r = hq[0], q = hq.pop(), v = hf.pop(), n = hq.length; if (n) { let i = 0; for (;;) { let c = i * 2 + 1; if (c >= n) break; if (c + 1 < n && hf[c + 1] < hf[c]) c++; if (hf[c] >= v) break; hq[i] = hq[c]; hf[i] = hf[c]; i = c; } hq[i] = q; hf[i] = v; } return r; };
      G[A] = 0; DE[A] = -1; VEZ[A] = vez; entra(A, h(A));
      while (hq.length) { const q = sai(); if (FEITO[q] === vez) continue; FEITO[q] = vez; const d = h(q); if (d < melhor) { melhor = d; fim = q; if (!d) break; } const i = q % W, j = (q - i) / W;
        for (let b = -1; b <= 1; b++) for (let a = -1; a <= 1; a++) { if (!a && !b || !f(i + a, j + b) || a && b && (!f(i + a, j) || !f(i, j + b))) continue; const n = q + b * W + a, c = G[q] + (a && b ? 14 : 10) + (fura && obraEm(i + a, j + b) ? 45 : 0); if (FEITO[n] === vez || VEZ[n] === vez && G[n] <= c) continue; VEZ[n] = vez; G[n] = c; DE[n] = q; entra(n, c + h(n)); } }
      if (fura) { let b = null; for (let q = fim; q !== -1; q = DE[q]) { const o = obraEm(q % W, Math.floor(q / W)); if (o) b = o; } return b; }
      const l = []; for (let q = fim; q !== -1; q = DE[q]) l.push([pos(tam, q % W), pos(tam, Math.floor(q / W))]); l.reverse(); if (!melhor && mesma && tam !== 2 && passa[tam](quadro(X), quadro(Z))) l[l.length - 1] = [X, Z];
      const r = []; let ax = x, az = z, k = 0; while (k < l.length) { let m = k; for (let n = Math.min(l.length - 1, k + 14); n > k; n--) if (reta(tam, ax, az, l[n][0], l[n][1])) { m = n; break; } r.push(l[m]); [ax, az] = l[m]; k = m + 1; } return r;
    }
    J.rota = rota;
    function irPara(u, x, z) { u.meta = [x, z]; u.versao = J.versao; u.nov = 1.2; u.rota = rota(u.tam, u.x, u.z, x, z); }
    // de onde dá para bater numa construção: o quadro ao alcance dela mais perto de quem vai. Ir para o centro dela levaria ao outro lado da mata
    function irBater(u, b, alc) {
      const t = u.tam, I = ilhas(t), de = achaLivre(t, u.x, u.z, 3), n = de ? I[de[1] * W + de[0]] : 0; let m = null, md = 1e9; if (n) for (let j = Math.max(0, b.j - 3); j <= Math.min(H - 1, b.j + b.n + 3); j++) for (let i = Math.max(0, b.i - 3); i <= Math.min(W - 1, b.i + b.n + 3); i++) { if (I[j * W + i] !== n) continue; const x = pos(t, i), z = pos(t, j), d = (x - u.x) * (x - u.x) + (z - u.z) * (z - u.z); if (d < md && beira({ x, z }, b) <= alc * alc * .95 && acerta(x, z, b)) { md = d; m = [x, z]; } }
      if (m) irPara(u, m[0], m[1]); else irPara(u, b.x, b.z); return !!m;
    }
    // o golpe precisa de linha livre: mata ou outra construção no meio seguram. (x, z) é de onde se bate
    function acerta(x, z, a) {
      const h = a.n ? a.n * L / 2 - .1 : 0, X = Math.max(a.x - h, Math.min(a.x + h, x)), Z = Math.max(a.z - h, Math.min(a.z + h, z)), fim = quadro(Z) * W + quadro(X), dx = X - x, dz = Z - z, n = Math.max(1, Math.ceil(Math.sqrt(dx * dx + dz * dz) / .3));
      for (let k = 1; k <= n; k++) { const q = quadro(z + dz * k / n) * W + quadro(x + dx * k / n); if (chao[q] === MATA) return false; if (dono[q] && dono[q] !== a && dono[q] !== dono[fim]) return false; } return true;
    }
    J.acerta = acerta;
    const parar = u => { u.rota = null; u.meta = null; };
    // em quanto cada um anda agora: soma a pressa e a invisibilidade, e tira o gelo
    const velDe = u => { if (u.k === 'trab') return CONSTRUTOR.vel * U; const M1 = MAGIAS[u.p.papel]; let v = u.p.st.vel + (u.some > 0 && M1.sumir ? M1.sumir.vel : 0) + (u.pressa > 0 ? MAGIAS.fada.pressa.vel : 0), g = 0; for (const q of u.gelos) g += q.v; return Math.max(100, Math.min(V.anda, v) * (1 - Math.min(.9, g / 100)) * (u.lento > 0 ? .5 : 1)) * U; }; J.velDe = velDe;
    function andar(u) {
      u.px = u.x; u.pz = u.z; u.anda = 0; if (!u.rota || u.preso > 0 || u.para > 0) return; if (u.versao !== J.versao && u.meta && ((u.nov -= DT) < .9 || u.rota.length && !reta(u.tam, u.x, u.z, u.rota[0][0], u.rota[0][1]))) irPara(u, u.meta[0], u.meta[1]);   // algo mudou no mapa: refaz o caminho logo, e já, se foi erguido bem na frente
      let falta = velDe(u) * DT;
      while (falta > 0 && u.rota && u.rota.length) { const [x, z] = u.rota[0], a = x - u.x, b = z - u.z, d = Math.sqrt(a * a + b * b); if (d <= falta) { u.x = x; u.z = z; falta -= d; u.rota.shift(); if (d > .001) { u.dx = a / d; u.dz = b / d; } u.anda = 1; continue; } u.dx = a / d; u.dz = b / d; u.x += u.dx * falta; u.z += u.dz * falta; u.anda = 1; break; }
      if (u.rota && !u.rota.length) parar(u); if (u.anda && u.k === 'fada') u.some = 0;
    }

    /* ---- construções ---- */
    const quantas = (p, k) => { let q = 0; for (const b of p.obras) if (b.k === k) q++; return q; }, maior = (p, k) => { let q = 0; for (const b of p.obras) if (b.k === k && !b.obra) q = Math.max(q, nivel(b).nv); return q; };
    J.maior = maior; J.nivel = nivel; J.danoDe = danoDe; J.quantas = quantas;
    // o que falta do que isto pede: [tipo, nível, quantas, nome] ou nada
    J.pede = (p, n) => { for (const r in n.pede || {}) { const [nv, q, nome] = n.pede[r]; let c = 0; for (const b of p.obras) if (b.k === r && !b.obra && nivel(b).nv >= nv) c++; if (c < q) return [r, nv, q, nome]; } return null; };
    const temDe = (p, o, m) => p.ouro >= o && p.madeira >= m, paga = (p, o, m) => { if (!temDe(p, o, m)) return false; p.ouro -= o; p.madeira -= m; return true; };
    // constrói-se em qualquer chão livre, menos na entrada das bases, na base do Troll e na base marcada por outro Elfo
    const donoDaBase = J.donoDaBase = id => { if (id < 0) return null; for (const b of J.obras) if (b.k === 'bandeira' && M.de[b.j * W + b.i] === id + 1) return b.p; return null; }, baseEm = (i, j) => M.de[j * W + i] - 1; J.baseEm = baseEm;
    J.chaoDeObra = (x, z) => dentro(x, z) && (chao[z * W + x] === ESTRADA || chao[z * W + x] === CLAREIRA); J.livre = livre1; J.quadroLivre = (x, z) => J.chaoDeObra(x, z) && !dono[z * W + x];
    J.cabe = (k, i, j, n = Object.hasOwn(OBRAS, k) ? OBRAS[k].tam : 0, p = null) => { if (!n || !Number.isInteger(i) || !Number.isInteger(j)) return false; const c = meio(k, i, j, n); for (let b = 0; b < n; b++) for (let a = 0; a < n; a++) if (!J.quadroLivre(i + a, j + b)) return false; if (p) { const b = baseEm(i, j), d = donoDaBase(b); if (d && d !== p || k === 'bandeira' && (b < 0 || d)) return false; } for (const q of J.js) if (q.lado === 'troll' && vivo(q) && beira(q.u, c) < 1.2) return false; return true; };
    J.porqueErguer = (p, k) => p.papel !== 'elfo' || !vivo(p) || !Object.hasOwn(OBRAS, k) || k === 'mina' ? 'nao' : quantas(p, k) >= OBRAS[k].max ? 'max' : k === 'bandeira' && J.t - p.semBandeira < CAIU.bandeira ? 'espera' : J.pede(p, OBRAS[k].nv[0]) ? 'pede' : ''; J.podeErguer = (p, k) => !J.porqueErguer(p, k);
    J.minaLivre = (p, nv) => { const n = OBRAS.mina.nv[nv - 1]; return !!n && p.obras.filter(b => b.k === 'mina' && b.nv === nv).length < n.max && quantas(p, 'mina') < OBRAS.mina.max; };
    function erguer(p, k, i, j, nv = 1) {
      const n = OBRAS[k].nv[nv - 1], tam = tamDe(k, n); if (k === 'mina' ? !J.minaLivre(p, nv) || !p.dourados.length : !J.podeErguer(p, k)) return false; if (!J.cabe(k, i, j, tam, p) || !paga(p, n.ouro, n.madeira)) return false; const c = meio(k, i, j, tam); if (k === 'mina') { const w = p.dourados.reduce((m, w) => d2(w, c) < d2(m, c) ? w : m); some1(w); }
      const b = { id: ids++, p, k, i, j, n: tam, x: c.x, z: c.z, nv, vida: n.vida, hp: n.vida * .4, obra: Math.max(DT, n.t), dur: Math.max(DT, n.t), sobe: null, cd: 0, duro: 0, glifos: 0, glifoAte: 0, semReparo: 0, mana: 0, seco: 0, ult: -99, gasto: n.ouro, tem: n.tem || 0, foco: null, mira: null, vista: false, morta: false };
      p.obras.push(b); J.obras.push(b); for (let q = 0; q < b.n; q++) for (let r = 0; r < b.n; r++) dono[(j + q) * W + i + r] = b; J.versao++; av++;
      for (const q of J.js) for (const u of [q.u, q.trab]) if (u && !u.morto && u.tam !== 2 && !passa[u.tam](quadro(u.x), quadro(u.z))) { const l = achaLivre(u.tam, u.x, u.z); if (l) { u.x = pos(1, l[0]); u.z = pos(1, l[1]); u.versao = 0; } }
      J.ev.push({ t: 'constroi', p, b }); return b;
    }
    function tirar(b, ev) { if (b.morta) return; b.morta = true; b.p.obras.splice(b.p.obras.indexOf(b), 1); J.obras.splice(J.obras.indexOf(b), 1); for (let q = 0; q < b.n; q++) for (let r = 0; r < b.n; r++) dono[(b.j + q) * W + b.i + r] = null; if (b.k === 'bandeira') b.p.semBandeira = J.t; if (b.k === 'guilda' && !quantas(b.p, 'guilda')) b.p.treina = null; J.versao++; av++; contas(b.p); J.ev.push({ t: ev, b }); }
    // para o que esta construção pode evoluir: [número na lista, o nível]
    J.vias = b => (nivel(b).vai || []).map(v => [v, OBRAS[b.k].nv[v - 1]]);
    J.porqueEvoluir = (b, v) => { const n = OBRAS[b.k].nv[v - 1]; return !n || !(nivel(b).vai || []).includes(v) ? 'nao' : b.obra || b.sobe ? 'obra' : J.pede(b.p, n) ? 'pede' : ''; };

    /* ---- wisps: cada um fica com uma árvore só para ele. Os dourados esperam ao lado da Mãe Natureza até virarem mina ---- */
    const ARV = new Map(); for (const a of M.arvores) for (const [x, y] of [[0, 0], [1, 0], [0, 1], [1, 1]]) if (!ARV.has((a.j + y) * W + a.i + x)) ARV.set((a.j + y) * W + a.i + x, a); const usada = new Set(), chave = a => a.j * W + a.i;
    const naturezaDe = J.natureza = p => p.obras.find(b => b.k === 'natureza' && !b.obra);
    const arvoreDe = J.arvoreDe = (p, i, j) => { const a = Number.isInteger(i) && Number.isInteger(j) && dentro(i, j) && ARV.get(j * W + i); return a && !usada.has(chave(a)) ? a : null; };
    const arvoreLivre = (p, de) => { const base = M.de[quadro(de.z) * W + quadro(de.x)] - 1; let m = null, md = 1e18; for (const a of M.arvores) { const x = (a.i + 1) * L - de.x, z = (a.j + 1) * L - de.z, d = x * x + z * z + (a.base >= 0 && a.base === base ? 0 : 400); if (d < md && !usada.has(chave(a))) { md = d; m = a; } } return m; };
    function some1(w) { w.morta = true; const l = w.ouro ? w.p.dourados : w.p.wisps, i = l.indexOf(w); if (i >= 0) l.splice(i, 1); if (w.arv) usada.delete(chave(w.arv)); }
    function colher(w, x, z, a) { if (w.arv) usada.delete(chave(w.arv)); w.arv = a; usada.add(chave(a)); w.i = a.i; w.j = a.j; w.colhe = false; w.dx = x; w.dz = z; w.x = (a.i + 1) * L; w.z = (a.j + 1) * L; const c = w.x - x, b = w.z - z; w.sai = J.t; w.chega = J.t + Math.sqrt(c * c + b * b) / (WISP.vel * U); }
    J.semWisp = (p, nv) => { const b = naturezaDe(p); return !b ? 'arvore' : nv > 8 ? 'nao' : p.wisps.length >= WISP.max ? 'cheio' : nv < 7 && J.t > WISP.ate / vel ? 'tarde' : ''; };
    const novoWisp = (p, nv, x, z) => ({ id: ids++, k: 'wisp', p, nv, n: 1, x, z, vida: nv ? WISPS[nv - 1].vida : DOURADO.vida, hp: nv ? WISPS[nv - 1].vida : DOURADO.vida, arm: nv ? WISPS[nv - 1].arm || 0 : DOURADO.arm, ate: nv && nv < 7 ? J.t + WISP.dura : nv ? 1e9 : J.t + DOURADO.dura, ult: -99, arv: null, morta: false });
    function compraWisp(p, nv) { if (p.papel !== 'elfo' || !Number.isInteger(nv) || !WISPS[nv - 1] || J.semWisp(p, nv)) return false; const b = naturezaDe(p), a = arvoreLivre(p, b); if (!a || !paga(p, WISPS[nv - 1].ouro, 0)) return false; const w = novoWisp(p, nv, b.x, b.z); colher(w, b.x, b.z, a); p.wisps.push(w); contas(p); J.ev.push({ t: 'wisp', p, w, b }); return true; }
    J.semDourado = p => !naturezaDe(p) ? 'arvore' : p.dourados.length + quantas(p, 'mina') >= DOURADO.max ? 'cheio' : '';
    function compraDourado(p) { if (p.papel !== 'elfo' || J.semDourado(p) || !paga(p, 0, DOURADO.madeira)) return false; const b = naturezaDe(p), n = p.dourados.length, l = achaLivre(1, b.x + (n % 5 - 2) * L, b.z + (b.n / 2 + .6 + Math.floor(n / 5)) * L, 6) || [b.i, b.j], w = novoWisp(p, 0, (l[0] + .5) * L, (l[1] + .5) * L); w.ouro = true; w.i = l[0]; w.j = l[1]; w.colhe = true; w.sai = w.chega = J.t; w.dx = w.x; w.dz = w.z; p.dourados.push(w); J.ev.push({ t: 'wisp', p, w, b }); return true; }

    /* ---- o trabalhador: um por Elfo, conserta sozinho o que estiver quebrado perto ---- */
    J.porqueTreinar = (p, nv) => { const n = TRABALHADORES[nv - 1]; return !n || n.t === undefined ? 'nao' : !p.obras.some(b => b.k === 'guilda' && !b.obra) ? 'guilda' : p.trab ? 'tem' : p.treina ? 'treina' : J.pede(p, n) ? 'pede' : ''; };
    function nasce(p, nv) { const b = p.obras.find(b => b.k === 'guilda') || p.u, l = achaLivre(1, b.x, b.z + 2.6 * L, 12) || [quadro(p.u.x), quadro(p.u.z)], n = TRABALHADORES[nv - 1], u = feito('trab', p, pos(1, l[0]), pos(1, l[1]), 3); u.nv = nv; u.vida = u.hp = n.vida; p.trab = u; J.ev.push({ t: 'treinou', p, u }); }
    function serve(p) {   // o passo do trabalhador
      const u = p.trab, n = TRABALHADORES[u.nv - 1]; u.px = u.x; u.pz = u.z; u.conserta = null; const O = u.ordem; if (O && O.t === 'ir') { andar(u); if (!u.rota) u.ordem = null; return; }
      let b = O && O.b && !O.b.morta && O.b.hp < O.b.vida ? O.b : null; if (!b) { u.ordem = null; if (J.passos % 5 === u.id % 5 || u.serve) { let m = null, f = .999; for (const q of p.obras) if (!q.obra && !(q.semReparo > 0) && q.hp / q.vida < f && perto(q, u, 40)) { f = q.hp / q.vida; m = q; } u.serve = m; } b = u.serve && !u.serve.morta ? u.serve : null; }
      if (!b) { andar(u); return; } if (beira(u, b) > 5) { if (!u.rota || (u.nov -= DT) <= 0) { irPara(u, b.x, b.z); u.nov = 1.5; } andar(u); return; } parar(u); arruma(u, b, n.conserta);
    }
    function arruma(u, b, pct) { if (b.obra || b.hp >= b.vida || b.semReparo > 0) return; u.conserta = b; u.dx = b.x - u.x || .01; u.dz = b.z - u.z; b.hp = Math.min(b.vida, b.hp + b.vida * pct / 100 * DT); if (J.passos % 8 === 0) J.ev.push({ t: 'conserto', b }); }

    J.perigo = (u, x, z, folga = 0) => { const l = J.obras.filter(b => { if (b.k !== 'torre' || b.obra || !b.vista || !nivel(b).dano) return false; const r = alcance(b) + folga; return (b.x - x) * (b.x - x) + (b.z - z) * (b.z - z) < r * r; }); return { torres: l, dps: l.reduce((s, b) => s + danoDe(b), 0) * armadura((u.p.st.arm || 0) + u.ef.arm) - u.p.st.regen }; };
    // o mercado: compra de 10 em 10, e cada dezena muda o preço da seguinte
    J.contaMadeira = q => { let s = 0, m = 0; const n = Math.abs(q) / 10; for (let i = 0; i < n; i++) { s += J.preco + m; if (q > 0) m += MADEIRA.sobe; else if (J.preco + m - MADEIRA.sobe > MADEIRA.min) m -= MADEIRA.sobe; } return q > 0 ? [s, m] : [Math.max(0, s + m - n * 10), m]; }; J.precoMadeira = q => J.contaMadeira(q)[0];

    /* ---- golpes ---- */
    function ferirObra(b, d, p) {   // devolve o dano que entrou: cada ponto vira um de ouro, a não ser com a barra antifeed cheia
      if (b.morta || b.duro > 0) return 0; const e = Math.min(b.hp, d * armadura(nivel(b).arm || 0)); b.hp -= e; b.ult = J.t; b.p.ia.medo = J.t; let o = Math.floor(e);
      if (b.k === 'muro' && nivel(b).mana) { if (b.seco > J.t) o = 0; else if ((b.mana += V.golpe) >= nivel(b).mana) { b.mana = nivel(b).mana * V.volta; b.seco = J.t + ANTIFEED.dura; J.ev.push({ t: 'seco', b, p }); } }
      if (p.st.semReparo) b.semReparo = Math.max(b.semReparo, p.st.semReparo); ganha(p, o * vel * folga(p)); if (b.hp <= .001) tirar(b, 'queda'); return o;
    }
    function ferirWisp(w, d, p) { if (w.morta) return 0; const e = Math.min(w.hp, d * armadura(w.arm)); w.hp -= e; w.ult = J.t; ganha(p, Math.floor(e) * vel * folga(p)); if (w.hp > .001) return e; some1(w); contas(w.p); J.ev.push({ t: 'apaga', w, p }); return e; }
    function ferirTrab(u, d, p) { u.hp -= d * armadura(TRABALHADORES[u.nv - 1].arm); u.ult = J.t; if (u.hp > 0 || u.morto) return; u.morto = DT; u.p.trab = null; J.ev.push({ t: 'morte', u, por: p }); }
    function ferir(u, d, por, magico) {
      if (u.morto || J.fim) return; if (u.k === 'trab') return ferirTrab(u, d, por); u.hp -= magico ? d * (1 - (u.p.st.magica || 0) / 100) : d * armadura(u.p.st.arm + u.ef.arm); u.ult = J.t; if (u.canal && u.faz !== 'teleporte') u.canal = 0; if (u.hp > 0) return; u.hp = 0; u.morto = DT; parar(u); u.ordem = null; J.ev.push({ t: 'morte', u, por }); const p = u.p; p.morreu = J.t; p.quedas++; if (por) por.abates++;
      if (p.papel === 'troll') p.vidas = 0;
      else if (p.papel === 'hiena') { p.volta = J.t + HIENA.volta * p.quedas; if (por) ganha(por, Math.max(valor(p) * .7, J.t)); }
      else if (p.papel === 'fada') { p.volta = J.t + FADA.volta * p.quedas; if (por) ganha(por, Math.max(p.ouro, J.t) / 4); p.ouro = 0; }
      else { p.vidas = 0; if (por) ganha(por, p.ouro * CAIU.ouro); p.ouro = p.madeira = 0; for (const b of p.obras.slice()) tirar(b, 'murcha'); for (const w of [...p.wisps, ...p.dourados]) some1(w); p.trab = p.treina = null; p.quedas = 0; p.escolher = J.t + (J.t < V.cedo ? 3 : 12); }
      acabou();
    }
    function acabou() { if (J.fim) return; const e = J.js.some(p => p.papel === 'elfo' && p.vidas > 0), t = J.js.some(p => p.papel === 'troll' && p.vidas > 0); if (!e) J.fim = { lado: 'troll', t: J.t, por: 'caca' }; else if (!t) J.fim = { lado: 'elfo', t: J.t, por: 'queda' }; if (J.fim) J.ev.push({ t: 'fim' }); }
    // o Elfo que caiu volta de outro jeito: o Lobo ajuda o Troll, o Anjo ajuda os Elfos. Antes de 5 minutos, só Anjo
    const naLoja = (i, j) => i >= M.toca.X && j >= M.toca.Z && i < M.toca.X + M.toca.IX && j < M.toca.Z + M.toca.IZ, naToca = J.naToca = p => vivo(p) && naLoja(quadro(p.u.x), quadro(p.u.z));
    const ceu = () => { const l = M.anjos.length ? M.anjos : M.clareiras.map(c => [Math.floor(c.porta[0] / L), Math.floor(c.porta[1] / L)]), [i, j] = l[Math.floor(rnd() * l.length)]; return [(i + .5) * L, (j + .5) * L]; };
    function renascer(p, papel) {
      const m = chefe(); p.escolher = 0; p.papel = papel; p.eraElfo = true; p.lado = papel === 'hiena' ? 'troll' : 'elfo'; p.ouro = p.madeira = 0; if (papel === 'hiena') { p.cor = COR_TROLL[0]; p.bolsa = Itens.nova(); const v = m ? valor(m) * (J.t <= 600 ? HIENA.cedo : HIENA.parte) : 0; p.madeira = Math.min(V.teto, Math.floor(v / LB)); p.ouro = Math.min(V.teto, Math.floor(v - Math.floor(v / LB) * LB)); corpo(p, M.toca.x, M.toca.z + 4); } else corpo(p, ...ceu()); J.ev.push({ t: 'renasce', p });
    }

    /* ---- ordens: a única porta de entrada, conferida aqui dentro ---- */
    const num = v => typeof v === 'number' && Number.isFinite(v), noMapa = m => num(m.x) && num(m.z) && m.x >= 0 && m.z >= 0 && m.x <= M.LX && m.z <= M.LZ, obraDe = id => Number.isInteger(id) ? J.obras.find(b => b.id === id) : null;
    const pertoDaCabana = p => vivo(p) && (J.cabana >= 5 || perto(p.u, M.toca, 1000 * U) || naToca(p)); J.pertoDaCabana = pertoDaCabana;
    const ordem = J.ordem = (i, m) => {
      const p = J.js[i]; if (!p || J.fim || !m) return false; const u = p.u;
      if (m.t === 'bot') { p.bot = !!m.v; return true; }
      if (m.t === 'papel') { if (!p.escolher || !['hiena', 'fada'].includes(m.v) || m.v === 'hiena' && J.t < V.cedo) return false; renascer(p, m.v); return true; }
      if (u.morto) return false;
      if (p.lado === 'troll') switch (m.t) {   // a loja e a bolsa
        case 'item': { if (!Object.hasOwn(ITENS, m.k) || !naToca(p) || Itens.recusa(p.bolsa, ITENS, m.k)) return false; const I = ITENS[m.k]; if (!paga(p, I.ouro, I.madeira)) return false; Itens.poe(p.bolsa, m.k); contas(p); J.ev.push({ t: 'item', p, k: m.k }); return true; }
        case 'vendeItem': { if (!naToca(p)) return false; const q = Itens.tira(p.bolsa, m.v); if (!q) return false; p.ouro = Math.min(V.teto, p.ouro + ITENS[q.k].ouro); poeM(p, ITENS[q.k].madeira); contas(p); J.ev.push({ t: 'vendeu', p, k: q.k }); return true; }
        case 'trocaItem': return Itens.troca(p.bolsa, m.v, m.w);
        case 'usaItem': { const q = Itens.certo(p.bolsa, m.v) && p.bolsa[m.v], I = q && ITENS[q.k]; if (!I || !I.usa || q.cd > 0 || u.mudo > 0 || !noMapa(m)) return false; q.cd = J.recarga(p, I.cd); J.luz.push({ lado: p.lado, x: m.x, z: m.z, r: I.raio * U, ate: J.t + I.dur }); J.ev.push({ t: 'usou', p, k: q.k, x: m.x, z: m.z, r: I.raio * U }); return true; }
        case 'cabana': { const n = NIVEIS[J.cabana]; if (!n || p.papel !== 'troll' || !pertoDaCabana(p) || !paga(p, n.ouro, n.madeira)) return false; J.cabana++; for (const q of trollsDe()) if (q.u) contas(q); J.ev.push({ t: 'cabana', p }); return true; }
        case 'troca': p.troca = !!m.v; return true;
        case 'madeira': { if (![1, 8, -1, -8].includes(m.q) || !pertoDaCabana(p)) return false; if (m.q > 0 ? !paga(p, m.q * LB, 0) : !paga(p, 0, -m.q)) return false; if (m.q > 0) poeM(p, m.q); else p.ouro = Math.min(V.teto, p.ouro - m.q * LB); J.ev.push({ t: 'madeira', p, q: m.q }); return true; }
      }
      switch (m.t) {
        case 'ir': if (!noMapa(m) || u.canal && u.faz === 'teleporte') return false; u.canal = 0; u.ordem = { t: 'ir' }; u.alvo = null; u.golpe = 0; irPara(u, m.x, m.z); return true;
        case 'parar': u.ordem = null; u.alvo = null; u.golpe = 0; u.canal = 0; parar(u); return true;
        // bater: numa construção ou num corpo (id), ou ir batendo até o ponto
        case 'bater': { if (p.lado !== 'troll' || u.canal) return false; if (m.id !== undefined) { const o = obraDe(m.id), luz = o ? null : J.js.flatMap(q => [...q.wisps, ...q.dourados]).find(w => w.id === m.id), a = o && (o.vista || J.ve('troll', o)) ? o : luz ? vale(luz) && luz : J.js.flatMap(q => [q.u, q.trab]).find(q => q && q.id === m.id && q.p.lado === 'elfo' && !q.morto); if (!a) return false; if (a !== u.alvo) u.golpe = 0; u.ordem = { t: 'bater', a }; u.alvo = a; return true; } if (!noMapa(m)) return false; u.ordem = { t: 'cacar', x: m.x, z: m.z }; irPara(u, m.x, m.z); return true; }
        case 'magia': return magia(p, m);
      }
      if (p.papel !== 'elfo') return false;
      switch (m.t) {
        case 'constroi': { if (!J.podeErguer(p, m.k) || !J.cabe(m.k, m.i, m.j, undefined, p)) return false; const n = OBRAS[m.k].nv[0]; if (!temDe(p, n.ouro, n.madeira)) return false; const c = meio(m.k, m.i, m.j); if (beira(u, c) < ENT.mao * ENT.mao) return !!erguer(p, m.k, m.i, m.j); u.ordem = { t: 'constroi', k: m.k, i: m.i, j: m.j, c }; irPara(u, c.x, c.z); return true; }
        // quem põe a mina é o Wisp Dourado: o Elfo não precisa ir lá
        case 'mina': return Number.isInteger(m.nv) && !!erguer(p, 'mina', m.i, m.j, m.nv);
        case 'conserta': { const b = obraDe(m.id); if (!b) return false; u.ordem = { t: 'conserta', b }; if (beira(u, b) > ENT.mao * ENT.mao * .5) irPara(u, b.x, b.z); if (p.trab && b.p === p) p.trab.ordem = { t: 'conserta', b }; return true; }
        case 'evolui': { const b = obraDe(m.id); if (!b || b.p !== p || J.porqueEvoluir(b, m.v)) return false; const n = OBRAS[b.k].nv[m.v - 1]; if (!paga(p, n.ouro, n.madeira)) return false; b.gasto += n.ouro; b.sobe = { v: m.v, falta: n.t, dur: n.t }; J.ev.push({ t: 'sobe', p, b }); return true; }
        case 'vende': { const b = obraDe(m.id), w = !b && [...p.wisps, ...p.dourados].find(w => w.id === m.id); if (w) { some1(w); contas(p); J.ev.push({ t: 'vendido', p, w }); return true; } if (!b || b.p !== p) return false; p.ouro = Math.min(V.teto, p.ouro + Math.floor(b.gasto * VENDA)); tirar(b, 'vende'); return true; }
        case 'madeira': { if (![10, 200, -10, -200].includes(m.q) || !maior(p, 'mercador')) return false; const [o, d] = J.contaMadeira(m.q); if (m.q > 0 ? !paga(p, o, 0) : !paga(p, 0, -m.q)) return false; if (m.q > 0) poeM(p, m.q); else p.ouro = Math.min(V.teto, p.ouro + o); J.preco = Math.max(MADEIRA.min, J.preco + d); J.ev.push({ t: 'madeira', p, q: m.q }); return true; }
        case 'wisp': return compraWisp(p, m.nv);
        case 'dourado': return compraDourado(p);
        case 'wispSobe': { const w = Number.isInteger(m.id) && p.wisps.find(w => w.id === m.id), n = w && w.nv >= 8 && WISPS[w.nv]; if (!n || !paga(p, n.ouro, 0)) return false; w.nv++; w.vida = w.hp = n.vida; w.arm = n.arm || 0; contas(p); J.ev.push({ t: 'colher', p, w }); return true; }
        case 'colher': { const w = Number.isInteger(m.id) && p.wisps.find(w => w.id === m.id), a = w && arvoreDe(p, m.i, m.j); if (!a) return false; const k = w.chega > J.t ? (J.t - w.sai) / (w.chega - w.sai) : 1; colher(w, w.dx + (w.x - w.dx) * k, w.dz + (w.z - w.dz) * k, a); contas(p); J.ev.push({ t: 'colher', p, w }); return true; }
        case 'treina': { if (!Number.isInteger(m.nv) || J.porqueTreinar(p, m.nv)) return false; const n = TRABALHADORES[m.nv - 1]; if (!paga(p, n.ouro, n.madeira)) return false; p.treina = { nv: m.nv, falta: n.t, dur: n.t }; return true; }
        case 'trabSobe': { const n = p.trab && TRABALHADORES[p.trab.nv]; if (!n || J.pede(p, n) || !paga(p, n.sobe[0], n.sobe[1])) return false; p.trab.nv++; J.ev.push({ t: 'treinou', p, u: p.trab }); return true; }
        case 'dispensa': if (!p.trab) return false; p.trab.morto = DT; J.ev.push({ t: 'morte', u: p.trab, por: null }); p.trab = null; return true;
        case 'trab': if (!p.trab || !noMapa(m)) return false; p.trab.ordem = { t: 'ir' }; irPara(p.trab, m.x, m.z); return true;
      }
      return false;
    };
    // quanto dura a magia que vai perdendo força quando cai de novo no mesmo alvo
    const seguida = (a, n, ate, D) => { if (J.t > a[ate]) a[n] = 0; const d = D.vezes[Math.min(a[n], D.vezes.length - 1)]; a[n]++; a[ate] = J.t + D.esquece; return d; };
    function magia(p, m) {
      const u = p.u, D = Object.hasOwn(MAGIAS[p.papel], m.k) && MAGIAS[p.papel][m.k], R = (D && D.raio || 0) * U, A = (D && D.alc || 0) * U; if (!D || (u.cds[m.k] || 0) > 0 || u.canal || u.mudo > 0 || u.para > 0 || J.t < TROLL.solta && p.papel === 'troll' && m.k !== 'revela') return false; const C = D.cargas && u.cargas && u.cargas[m.k]; if (C && C.n <= 0) return false; let x = m.x, z = m.z, b = null, a = null;
      if (D.alvo === 'obra') { b = obraDe(m.id); if (!b || b.p.lado !== p.lado || beira(u, b) > A * A) return false; x = b.x; z = b.z; }
      else if (D.alvo) { if (!noMapa(m)) return false; if (D.alvo === 'troll') { let md = 25; for (const q of J.js) if (q.lado !== p.lado && vivo(q) && J.ve(p.lado, q.u)) { const d = (q.u.x - x) * (q.u.x - x) + (q.u.z - z) * (q.u.z - z); if (d < md) { md = d; a = q.u; } } if (!a || !perto(a, u, A + 1)) return false; x = a.x; z = a.z; } else if (A) { const i = x - u.x, c = z - u.z, d = Math.sqrt(i * i + c * c); if (d > A) { x = u.x + i / d * A; z = u.z + c / d * A; } } }
      if (m.k === 'raiz') { a.preso = Math.max(a.preso, seguida(a, 'raizes', 'raizAte', D)); a.some = 0; a.canal = 0; a.golpe = 0; } else if (m.k === 'silencio') { a.mudo = Math.max(a.mudo, D.dur); a.canal = 0; } else if (m.k === 'atordoa') { a.para = Math.max(a.para, D.dur); a.canal = 0; a.golpe = 0; } else if (m.k === 'glifo') b.duro = Math.max(b.duro, seguida(b, 'glifos', 'glifoAte', D));
      else if (m.k === 'salto') { if (u.preso > 0) return false; const l = achaLivre(1, x, z, 5); if (!l) return false; J.ev.push({ t: 'some', x: u.x, z: u.z }); u.x = u.px = pos(1, l[0]); u.z = u.pz = pos(1, l[1]); parar(u); u.ordem = null; x = u.x; z = u.z; if (u.k === 'fada') u.some = 0; }
      else if (m.k === 'onda') { for (const q of J.js) if (q !== p && q.lado === 'elfo' && vivo(q) && perto(q.u, u, R)) { const v = q.u, i = v.x - u.x, c = v.z - u.z, d = Math.sqrt(i * i + c * c) || 1, l = achaLivre(1, v.x + i / d * 300 * U, v.z + c / d * 300 * U, 5); if (l) { v.x = v.px = pos(1, l[0]); v.z = v.pz = pos(1, l[1]); parar(v); } } x = u.x; z = u.z; }
      else if (m.k === 'revela') J.luz.push({ lado: p.lado, x, z, r: R, ate: J.t + D.dur }); else if (m.k === 'sumir') { u.some = D.dur; u.alvo = null; u.golpe = 0; } else if (m.k === 'pressa') u.pressa = D.dur;
      else { if (m.k === 'rouba' && (J.t < V.cedo || !perto(u, M.toca, A + 4))) return false; u.canal = D.canal; u.faz = m.k; parar(u); u.ordem = null; u.alvo = null; u.golpe = 0; }
      if (C) { if (C.n === D.cargas) C.t = J.recarga(p, D.cd); C.n--; } else u.cds[m.k] = J.recarga(p, D.cd); J.ev.push({ t: 'magia', p, k: m.k, x, z, b, r: R }); return true;
    }
    // o que acontece quando a magia que se faz parado termina
    function canalizou(p, u) {
      if (u.faz === 'teleporte') { J.ev.push({ t: 'some', x: u.x, z: u.z }); const l = achaLivre(2, M.toca.x + (rnd() * 2 - 1) * 8, M.toca.z + (rnd() * 2 - 1) * 8, 12); if (l) { u.x = u.px = l[0] * L; u.z = u.pz = l[1] * L; } parar(u); J.ev.push({ t: 'some', x: u.x, z: u.z }); }
      else if (u.faz === 'esconde') u.some = 1e6;
      else if (u.faz === 'rouba') { const m = chefe(); if (!m) return; const anjos = J.js.filter(q => q.papel === 'fada' && vivo(q) && perto(q.u, u, 2000 * U)).length, v = valor(m); let o = Math.min(J.cabana >= 5 ? 500000 : 50000, Math.ceil(v * .002) + 10); if (anjos > 2) o = Math.ceil(v * .00005) + 1; if (p.quedas > 2) o = Math.ceil(o / (p.quedas - 1)); const l = J.js.filter(q => q.papel === 'elfo' && vivo(q)); for (const q of l) ganha(q, o / l.length); p.ganho += o; J.ev.push({ t: 'roubo', p, o }); if (perto(u, M.toca, MAGIAS.fada.rouba.alc * U + 4)) { u.canal = 1; } }
    }

    /* ---- o passo de cada corpo ---- */
    const reduz = (u, k) => { if (u[k] > 0) u[k] = Math.max(0, u[k] - DT); };
    function viver(p) {
      const u = p.u; if (!u) return; if (u.morto) { u.morto += DT; u.px = u.x; u.pz = u.z; if (p.escolher && J.t >= p.escolher) renascer(p, J.t < V.cedo || p.humano && !p.bot ? 'fada' : rnd() < .5 ? 'hiena' : 'fada'); else if ((p.papel === 'hiena' || p.papel === 'fada') && J.t >= p.volta) { const cds = u.cds; corpo(p, ...(p.papel === 'hiena' ? [M.toca.x, M.toca.z + 4] : ceu())); p.u.cds = cds; J.ev.push({ t: 'renasce', p }); } return; }
      for (const k of ['preso', 'mudo', 'para', 'some', 'lento', 'pressa']) reduz(u, k); for (const k in u.cds) reduz(u.cds, k); Itens.passa(p.bolsa, DT); if (u.venenos.length) u.venenos = u.venenos.filter(t => t > J.t); if (u.gelos.length) u.gelos = u.gelos.filter(q => q.ate > J.t); if (u.cargas) for (const k in u.cargas) { const c = u.cargas[k], D = MAGIAS[p.papel][k]; if (c.n < D.cargas && (c.t -= DT) <= 0) { c.n++; c.t = J.recarga(p, D.cd); } }
      // as auras das torres mexem com quem passa perto
      if (p.lado === 'troll' && J.passos % 5 === u.id % 5) { const e = { arm: 0, cad: 0, regen: 0 }; for (const b of J.obras) { if (b.k !== 'torre' || b.obra) continue; const n = nivel(b); if (n.auraArm && perto(b, u, n.auraArm[1] * U)) e.arm = Math.min(e.arm, -n.auraArm[0]); if (n.furiaTroll && perto(b, u, n.furiaTroll[3] * U)) { e.cad = n.furiaTroll[1]; e.regen = n.furiaTroll[2]; e.mais = n.furiaTroll[0]; } } e.arm += e.mais || 0; u.ef = e; }
      const fonte = p.lado === 'troll' && perto(u, M.toca, FONTE.raio * U) ? u.vida * FONTE.cura : 0; u.hp = Math.min(u.vida, u.hp + ((p.st.regen + u.ef.regen) * Math.max(0, 1 - .05 * u.venenos.length) + fonte) * DT);
      if (u.canal) { u.canal -= DT; u.px = u.x; u.pz = u.z; u.anda = 0; if (u.canal <= 0) { u.canal = 0; canalizou(p, u); } return; } if (u.para > 0) { u.px = u.x; u.pz = u.z; u.anda = 0; return; }
      if (p.lado === 'troll') { if (J.t < TROLL.solta && p.papel === 'troll') { u.px = u.x; u.pz = u.z; u.anda = 0; return; } lutar(p, u); } else if (p.papel === 'elfo') cuidar(p, u); andar(u);
    }
    // alvo que sumiu, caiu ou não dá para ver deixa de valer
    const vale = a => a && !a.morta && !a.morto && (a.k === 'wisp' ? a.colhe && J.ve('troll', a) : a.i !== undefined || J.ve('troll', a));
    function procurar(u, r) { let m = null, md = r * r; for (const q of J.js) for (const v of [q.lado === 'elfo' && vivo(q) ? q.u : null, q.trab]) if (v) { const d = d2(u, v) * .5; if (d < md && J.ve('troll', v) && reta(u.tam, u.x, u.z, v.x, v.z)) { md = d; m = v; } } if (m) return m; for (const b of J.obras) { const d = beira(u, b) * (b.k === 'muro' ? .8 : 1); if (d < md && J.ve('troll', b)) { md = d; m = b; } } for (const q of J.js) for (const l of [q.wisps, q.dourados]) for (const w of l) if (w.colhe) { const d = beira(u, w); if (d < md && J.ve('troll', w)) { md = d; m = w; } } return m; }
    const cadDe = J.cadDe = u => { let g = 0; for (const q of u.gelos) g += q.cad; return Math.max(CAD[0], Math.min(CAD[1], u.p.st.cad + u.ef.cad - g)); };
    function lutar(p, u) {
      const S = p.st, entre = TROLL.bate * 100 / cadDe(u), O = u.ordem; u.cd -= DT;
      if (u.alvo && !vale(u.alvo)) { u.alvo = null; u.golpe = 0; if (O && O.t === 'bater') { if (vale(O.a)) u.alvo = O.a; else u.ordem = { t: 'cacar' }; } }
      if (!u.alvo && (O ? O.t === 'cacar' : !(u.some > 0)) && J.passos % 3 === u.id % 3) { const a = procurar(u, O ? 7 : 3.5); if (a) u.alvo = a; }
      const a = u.alvo; if (!a) { if (O && O.t === 'cacar' && !u.rota) { if (O.x !== undefined && (u.x - O.x) * (u.x - O.x) + (u.z - O.z) * (u.z - O.z) > 9 && !O.fim) { O.fim = true; irPara(u, O.x, O.z); } else u.ordem = null; } return; }
      const obra = a.i !== undefined, d = obra ? beira(u, a) : d2(u, a), alc = TROLL.alc + (obra ? .5 : .9), livre = d <= alc * alc && acerta(u.x, u.z, a);
      if (obra && !livre) u.golpe = 0;   // o golpe é do alvo em que começou: trocar de alvo no meio não o leva para longe
      if (livre || u.golpe) {
        parar(u); const x = a.x - u.x, z = a.z - u.z, q = Math.sqrt(x * x + z * z) || 1; u.dx = x / q; u.dz = z / q; if (u.some > 0) u.some = 0; if (u.preso > 0) { u.golpe = 0; return; }
        if (u.golpe) { if ((u.golpe -= DT) <= 0) { u.golpe = 0; const dano = S.dano * (.95 + rnd() * .1); if (obra) { const e = a.k === 'wisp' ? ferirWisp(a, dano, p) : ferirObra(a, dano, p); J.ev.push({ t: 'golpe', u, a, d: e }); } else if (d <= alc * alc * 1.7 && acerta(u.x, u.z, a)) { ferir(a, dano, p); J.ev.push({ t: 'golpe', u, a, d: 0 }); } } } else if (u.cd <= 0) { u.cd = Math.max(-DT, u.cd) + entre; u.golpe = Math.min(.4, entre * .35); }
        return;
      }
      if (!u.rota || (u.nov -= DT) <= 0) { const da = obra ? irBater(u, a, alc) : (irPara(u, a.x, a.z), true); u.nov = obra ? 1.5 : .5;
        // não chega nele: bate no que estiver no caminho
        const f = u.rota[u.rota.length - 1], X = f ? f[0] : u.x, Z = f ? f[1] : u.z, resto = obra ? beira({ x: X, z: Z }, a) : (X - a.x) * (X - a.x) + (Z - a.z) * (Z - a.z); if (obra ? !da : resto > alc * alc * 1.3 || !acerta(X, Z, a)) { const b = barreira(u, a.x, a.z); if (b && b !== a) { u.alvo = b; b.vista = true; irBater(u, b, alc); } else if (obra || !u.rota.length) { u.alvo = null; if (O && O.t === 'bater') u.ordem = null; } } }
    }
    function cuidar(p, u) {   // o Elfo constrói o que foi pedido e conserta o que estiver ao alcance da mão
      const O = u.ordem; if (O && O.t === 'constroi' && beira(u, O.c) < ENT.mao * ENT.mao) { u.ordem = null; parar(u); if (!erguer(p, O.k, O.i, O.j)) J.ev.push({ t: 'nega', p }); }
      let b = O && O.t === 'conserta' && !O.b.morta ? O.b : null; u.conserta = null; if (b && b.hp >= b.vida) { b = null; u.ordem = null; } if (b && beira(u, b) > ENT.mao * ENT.mao * .5) { if (!u.rota && (u.nov -= DT) <= 0) irPara(u, b.x, b.z); return; } if (b) parar(u);
      if (!b && !u.anda && !u.rota) { let f = .999; for (const q of J.obras) if (!q.obra && !(q.semReparo > 0) && q.hp / q.vida < f && beira(u, q) < ENT.mao * ENT.mao) { f = q.hp / q.vida; b = q; } } if (b) arruma(u, b, ENT.conserta);
    }
    function trabalhar(b) {
      if (b.duro > 0) b.duro = Math.max(0, b.duro - DT); if (b.semReparo > 0) b.semReparo = Math.max(0, b.semReparo - DT); if (b.obra > 0) { b.obra -= DT; b.hp = Math.min(b.vida, b.hp + b.vida * .6 * DT / b.dur); if (b.obra <= 1e-6) { b.obra = 0; av++; contas(b.p); J.ev.push({ t: 'pronta', b }); } return; }
      if (b.sobe && (b.sobe.falta -= DT) <= 1e-6) { const n = OBRAS[b.k].nv[b.sobe.v - 1], f = b.hp / b.vida; b.nv = b.sobe.v; b.sobe = null; b.vida = n.vida; b.hp = n.vida * f; b.mira = null; av++; contas(b.p); J.ev.push({ t: 'evolui', p: b.p, b }); }
      if (b.k !== 'torre') return; const n = nivel(b); if (n.fim) { b.cd -= DT; if (b.cd <= 0) { b.cd += n.fim[1]; for (const q of trollsDe()) if (vivo(q)) ferir(q.u, n.fim[0], b.p, true); } return; } if (!n.dano || (b.cd -= DT) > 0) return;
      const A = alcance(b), l = []; for (const p of J.js) if (p.lado === 'troll' && vivo(p)) { const d = d2(p.u, b); if (d < A * A && J.ve('elfo', p.u)) l.push([d, p.u]); } if (!l.length) { b.cd = .1; b.foco = null; if (b.mira && J.t > b.mira.ate) b.mira = null; return; } l.sort((a, c) => a[0] - c[0] || a[1].id - c[1].id);
      let m = l[0][1]; if (b.foco && l.some(q => q[1] === b.foco)) m = b.foco; else if (n.dano) J.ev.push({ t: 'mira', b, v: m }); b.foco = m; b.vista = b.vista || J.ve('troll', b); if (n.mira) b.mira = b.mira && b.mira.alvo === m && J.t < b.mira.ate ? { alvo: m, n: Math.min(10, b.mira.n + 1), ate: J.t + 10 } : { alvo: m, n: 1, ate: J.t + 10 };
      b.cd = Math.max(-DT, b.cd) + 1 / ritmo(b); for (const [d, v] of n.flechas ? [[d2(m, b), m], ...l.filter(q => q[1] !== m)].slice(0, n.flechas) : [[d2(m, b), m]]) J.voo.push({ b, v, n, x: b.x, z: b.z, k: 0, dur: Math.max(DT, Math.sqrt(d) / (TIRO * U)), d: n.dano[0] + rnd() * (n.dano[1] - n.dano[0]) + aura(b).dano, q: tiroDe(n), nv: b.nv });
      J.ev.push({ t: 'tiro', b, v: m, q: tiroDe(n) });
    }
    function chegou(f) {   // o tiro acerta
      const n = f.n, v = f.v; let d = f.d; if (v.morto) return; if (n.critico && rnd() * 100 < n.critico[0]) d *= n.critico[1] / 100; if (n.veneno) v.venenos.push(J.t + n.veneno); if (n.gelo && rnd() < .2 && v.gelos.length < 60) v.gelos.push(n.gelo > 1 ? { ate: J.t + 4, v: 1, cad: 9 } : { ate: J.t + 3, v: .5, cad: 7 }); if (n.cabeca && rnd() < .05) v.lento = .25;
      if (n.pilha) { if (J.t > v.pilhaAte) v.pilha = 0; v.pilha++; v.pilhaAte = J.t + 3; ferir(v, n.pilha * v.pilha, f.b.p, true); }
      if (n.lamina) { const x = v.x - f.x, z = v.z - f.z, c = Math.sqrt(x * x + z * z) || 1; for (const p of J.js) if (p.lado === 'troll' && vivo(p) && p.u !== v) { const a = p.u.x - v.x, b = p.u.z - v.z, ao = (a * x + b * z) / c, la = Math.abs(a * z - b * x) / c; if (ao > 0 && ao < n.lamina[0] * U && la < n.lamina[1] * U) ferir(p.u, d, f.b.p); } }
      ferir(v, d, f.b.p); J.ev.push({ t: 'acerto', x: v.x, z: v.z, nv: f.nv, q: f.q });
    }

    /* ---- o computador: dá as mesmas ordens que uma pessoa daria ---- */
    const manda = (p, m) => ordem(p.i, m), pronto = (u, k) => !(u.cds[k] > 0) && !(u.cargas && u.cargas[k] && u.cargas[k].n <= 0), naBase = (c, a) => { const i = quadro(a.x), j = quadro(a.z); return dentro(i, j) && M.de[j * W + i] === c.id + 1; };
    // onde pôr uma construção na base: torre perto da entrada, o resto no fundo, sempre encostado em alguma coisa e sem fechar a passagem
    const vagas = {}; function vagaDe(c, k, n, p) {
      const nome = c.id + k + n, v = vagas[nome]; if (v && v.versao === J.versao && v.p === p) return v.l; const serve = (i, j) => J.cabe(k, i, j, n, p), l = []; let m = null; const muro = c.muros[0], [di, dj] = c.frente;
      const andavel = q => { const i = q % W, j = Math.floor(q / W); return M.de[q] === c.id + 1 && livre1(i, j); }, tapa = (q, o) => { const i = q % W - o[0], j = Math.floor(q / W) - o[1]; return i >= 0 && j >= 0 && i < n && j < n; };
      const alaga = o => { const visto = new Set(), f = [dj * W + di]; if (!andavel(f[0]) || o && tapa(f[0], o)) return 0; visto.add(f[0]); while (f.length) { const q = f.pop(); for (const r of [q + 1, q - 1, q + W, q - W]) if (!visto.has(r) && andavel(r) && !(o && tapa(r, o))) { visto.add(r); f.push(r); } } return visto.size; }, todos = alaga(null);
      for (const q of c.chao) { const i = q % W, j = Math.floor(q / W); if (Math.abs(i + n / 2 - di) < n / 2 + 1 && Math.abs(j + n / 2 - dj) < n / 2 + 1) continue; if (!serve(i, j)) continue; let e = 0; for (let a = 0; a < n; a++) for (const [x, z] of [[i + a, j - 1], [i + a, j + n], [i - 1, j + a], [i + n, j + a]]) if (!livre1(x, z)) e++; const x = i + n / 2 - muro[0] - 1, z = j + n / 2 - muro[1] - 1, d = Math.sqrt(x * x + z * z); if (k === 'muro') continue; l.push([k === 'torre' ? d - e / n * .8 : -d * .5 - e / n * 5, i, j]); }
      l.sort((a, b) => a[0] - b[0] || a[2] - b[2] || a[1] - b[1]); for (const [nota, i, j] of l.slice(0, 40)) { if (k === 'torre' && nota > 9) break; if (alaga([i, j]) >= todos - n * n - 3) { m = [i, j]; break; } } vagas[nome] = { versao: J.versao, p, l: m }; return m;
    }
    function pensar(p) {
      if (!vivo(p)) return; const u = p.u; if (p.papel === 'elfo') pensarElfo(p); else if (p.papel === 'troll') pensarTroll(p);
      else if (p.papel === 'hiena') { compras(p); const m = chefe(); if (!m || !vivo(m)) return; if (m.u.alvo && !u.alvo) manda(p, { t: 'bater', id: m.u.alvo.id }); else if (!u.alvo && d2(u, m.u) > 30) manda(p, { t: 'bater', x: m.u.x, z: m.u.z }); }
      else { const t = trollsDe().find(q => vivo(q) && perto(q.u, u, 22) && J.ve('elfo', q.u)); let b = null, f = .6; for (const q of J.obras) if (J.t - q.ult < 6 && q.hp / q.vida < f) { f = q.hp / q.vida; b = q; } if (t && b && pronto(u, 'atordoa') && manda(p, { t: 'magia', k: 'atordoa', x: t.u.x, z: t.u.z })) return; if (t && perto(t.u, u, 10)) { if (pronto(u, 'pressa')) manda(p, { t: 'magia', k: 'pressa' }); manda(p, { t: 'ir', x: Math.max(4, Math.min(M.LX - 4, u.x * 2 - t.u.x)), z: Math.max(4, Math.min(M.LZ - 4, u.z * 2 - t.u.z)) }); return; }
        if (u.canal) return; if (J.t > V.cedo && !trollsDe().some(q => vivo(q) && perto(q.u, M.toca, 30))) { if (!manda(p, { t: 'magia', k: 'rouba' }) && !u.rota) manda(p, { t: 'ir', x: M.toca.x, z: M.toca.z + 5 }); return; } if (b && d2(u, b) > 80 && !u.rota) manda(p, { t: 'ir', x: b.x, z: b.z }); }
    }
    // Elfo: o próximo passo para ter k (no nível nv, se pedido), resolvendo antes o que ele pede
    function passoPara(p, k, nv = 0, prof = 0) {
      if (prof > 8) return null; const l = p.obras.filter(b => b.k === k).sort((a, b) => nivel(b).nv - nivel(a).nv || a.id - b.id); if (!l.length || !nv && quantas(p, k) < OBRAS[k].max) { const n = OBRAS[k].nv[0], f = J.pede(p, n); return f ? passoPara(p, f[0], f[1], prof + 1) : { k, v: 1, ouro: n.ouro, madeira: n.madeira }; }
      return sobePara(p, l[0], prof);
    }
    function sobePara(p, b, prof = 0) { if (b.obra || b.sobe) return null; const v = (nivel(b).vai || []).find(v => OBRAS[b.k].nv[v - 1].nv > nivel(b).nv || b.k !== 'casa'); if (!v) return null; const n = OBRAS[b.k].nv[v - 1], f = J.pede(p, n); return f ? f[0] === b.k && nivel(b).nv >= f[1] ? null : passoPara(p, f[0], f[1], prof + 1) : { k: b.k, b, v, ouro: n.ouro, madeira: n.madeira }; }
    const PESO = { casa: 2.5, muro: 1, torre: .5, mercador: .6, natureza: .5, guilda: 2, lab: .3, wisp: .7, mina: 1.6, trab: .35 };
    function pensarElfo(p) {
      const u = p.u, I = p.ia, trolls = trollsDe().filter(q => vivo(q) && J.t > TROLL.solta - 1 && J.ve('elfo', q.u)).map(q => q.u).sort((a, b) => d2(a, u) - d2(b, u) || a.id - b.id), mau = trolls[0], c = I.base === null ? null : M.clareiras[I.base], aqui = c && naBase(c, u);
      // o Troll alcança mesmo o Elfo? Prende, salta por cima das árvores e procura outro canto
      if (mau && perto(mau, u, 9)) { const r = rota(2, mau.x, mau.z, u.x, u.z), f = r[r.length - 1] || [mau.x, mau.z]; if ((f[0] - u.x) * (f[0] - u.x) + (f[1] - u.z) * (f[1] - u.z) < 9) {
        if (pronto(u, 'raiz')) manda(p, { t: 'magia', k: 'raiz', x: mau.x, z: mau.z }); const a = u.x - mau.x, b = u.z - mau.z, d = Math.sqrt(a * a + b * b) || 1; if (pronto(u, 'salto') && d < 6) manda(p, { t: 'magia', k: 'salto', x: Math.max(4, Math.min(M.LX - 4, u.x + a / d * 24)), z: Math.max(4, Math.min(M.LZ - 4, u.z + b / d * 24)) });
        escolherBase(p, mau); return; } }
      if (!c) { escolherBase(p, mau); return; }
      if (!aqui) { const d = donoDaBase(c.id); if (d && d !== p || J.obras.some(b => b.p !== p && baseEm(b.i, b.j) === c.id)) { escolherBase(p, mau); return; } if (!u.rota && !(u.ordem && u.ordem.t === 'constroi')) manda(p, { t: 'ir', x: c.dentro[0], z: c.dentro[1] }); return; }
      if (u.ordem && u.ordem.t === 'constroi') return; const muros = p.obras.filter(b => b.k === 'muro'), falta = c.muros.find(([i, j]) => !dono[j * W + i]), ergue = (k, v) => !!v && manda(p, { t: 'constroi', k, i: v[0], j: v[1] });
      if (falta && muros.length < 2 && p.ouro >= 4) { const q = meio('muro', falta[0], falta[1]); if (J.cabe('muro', falta[0], falta[1], 2, p)) { manda(p, { t: 'constroi', k: 'muro', i: falta[0], j: falta[1] }); return; } if (mau && beira(mau, q) < 9) return; }
      for (const k of ['casa', 'bandeira']) if (!quantas(p, k) && J.podeErguer(p, k)) { const v = vagaDe(c, k, OBRAS[k].tam, p); if (ergue(k, v)) return; }
      const muro = muros.slice().sort((a, b) => b.ult - a.ult || a.id - b.id)[0], batendo = muro && J.t - muro.ult < 4, f = muro ? muro.hp / muro.vida : 1, torres = p.obras.filter(b => b.k === 'torre'), dps = torres.reduce((s, b) => s + (b.obra ? 0 : danoDe(b)), 0);
      if (batendo) { const q = sobePara(p, muro); if (q && q.b === muro && f < .7 && temDe(p, q.ouro, q.madeira)) { manda(p, { t: 'evolui', id: muro.id, v: q.v }); return; }
        if (f < .35 && pronto(u, 'glifo')) manda(p, { t: 'magia', k: 'glifo', id: muro.id }); if (mau && perto(mau, u, 11) && pronto(u, 'raiz') && (mau.hp < dps * 4 * armadura(mau.p.st.arm + mau.ef.arm) || f < .2)) manda(p, { t: 'magia', k: 'raiz', x: mau.x, z: mau.z }); else if (mau && f < .3 && perto(mau, u, 14) && pronto(u, 'silencio')) manda(p, { t: 'magia', k: 'silencio', x: mau.x, z: mau.z }); }
      if (batendo && f < .9) { if (!(u.ordem && u.ordem.t === 'conserta')) manda(p, { t: 'conserta', id: muro.id }); } else if (!u.rota) { const [a, b] = c.dentro; if ((u.x - a) * (u.x - a) + (u.z - b) * (u.z - b) > 30) manda(p, { t: 'ir', x: a, z: b }); }
      // compras: o que sai mais barato pelo peso; quem apanha dá mais valor a muralha e torre
      const P = J.preco / 10, aperto = J.t - I.medo < 45 ? 1.6 : 1, op = [], poe = (q, w) => { if (q) op.push([q, w]); }, cabeNova = (k, n = OBRAS[k].tam) => vagaDe(c, k, n, p);
      if (quantas(p, 'casa')) poe(passoPara(p, 'casa', 1), PESO.casa); for (const b of muros) poe(sobePara(p, b), PESO.muro * aperto);
      if (torres.length < Math.min(OBRAS.torre.max, 2 + maior(p, 'casa')) && cabeNova('torre')) op.push([{ k: 'torre', v: 1, ouro: 4, madeira: 0 }, torres.length > 3 ? .1 : 1]); for (const b of torres) poe(sobePara(p, b), PESO.torre * aperto);
      if (!quantas(p, 'guilda')) poe(passoPara(p, 'guilda'), PESO.guilda); if (maior(p, 'casa') > 3) { if (!quantas(p, 'mercador')) poe(passoPara(p, 'mercador'), PESO.mercador); else poe(sobePara(p, p.obras.find(b => b.k === 'mercador')), PESO.mercador); if (!quantas(p, 'natureza')) poe(passoPara(p, 'natureza'), PESO.natureza); if (!quantas(p, 'lab')) poe(passoPara(p, 'lab'), PESO.lab); else if (maior(p, 'casa') > 14) poe(sobePara(p, p.obras.find(b => b.k === 'lab')), PESO.lab); }
      for (let nv = 8; nv; nv--) if (!J.semWisp(p, nv) && (WISPS[nv - 1].ouro < p.ouro || nv === 1)) { op.push([{ k: 'wisp', nv, ouro: WISPS[nv - 1].ouro, madeira: 0 }, PESO.wisp]); break; }
      if (naturezaDe(p) && (p.dourados.length || !J.semDourado(p))) for (let nv = OBRAS.mina.nv.length; nv; nv--) { const n = OBRAS.mina.nv[nv - 1]; if (!J.minaLivre(p, nv) || n.madeira > Math.max(p.madeira, 8)) continue; op.push([{ k: 'mina', nv, ouro: 0, madeira: n.madeira + (p.dourados.length ? 0 : DOURADO.madeira) }, PESO.mina]); break; }
      if (p.trab) { const n = TRABALHADORES[p.trab.nv]; if (n && !J.pede(p, n)) op.push([{ k: 'trabSobe', ouro: n.sobe[0], madeira: n.sobe[1] }, PESO.trab]); } else for (let nv = 17; nv > 0; nv -= 4) if (!J.porqueTreinar(p, nv) && TRABALHADORES[nv - 1].ouro <= Math.max(8, p.ouro)) { op.push([{ k: 'treina', nv, ouro: TRABALHADORES[nv - 1].ouro, madeira: 0 }, 1]); break; }
      let m = null, md = 1e18; for (const [q, w] of op) { if (q.ouro > V.teto || (I.sem[q.k] || 0) > J.t) continue; const v = (q.ouro + Math.max(0, q.madeira - p.madeira * .5) * P + 1) / w; if (v < md) { md = v; m = q; } } if (!m) return;
      if (p.madeira < m.madeira && maior(p, 'mercador')) { const q = m.madeira - p.madeira > 150 ? 200 : 10; if (p.ouro >= J.precoMadeira(q) + (m.madeira - p.madeira <= q ? m.ouro : 0)) for (let n = 0; n < 6 && p.madeira < m.madeira; n++) if (!manda(p, { t: 'madeira', q })) break; } if (p.ouro < m.ouro && p.madeira > m.madeira * 2 + 250 && maior(p, 'mercador')) manda(p, { t: 'madeira', q: -200 });
      if (!temDe(p, m.ouro, m.madeira)) return; let fez = false;
      if (m.b) fez = manda(p, { t: 'evolui', id: m.b.id, v: m.v }); else if (m.k === 'wisp') fez = manda(p, { t: 'wisp', nv: m.nv }); else if (m.k === 'treina') fez = manda(p, { t: 'treina', nv: m.nv }); else if (m.k === 'trabSobe') fez = manda(p, { t: 'trabSobe' }); else if (m.k === 'mina') { if (!p.dourados.length) fez = manda(p, { t: 'dourado' }); else { const v = cabeNova('mina', tamDe('mina', OBRAS.mina.nv[m.nv - 1])); fez = !!v && manda(p, { t: 'mina', nv: m.nv, i: v[0], j: v[1] }); } } else fez = ergue(m.k, cabeNova(m.k));
      if (!fez) I.sem[m.k] = J.t + 20;
    }
    // a base mais perto que ninguém tomou, fugindo do Troll e da base dele
    function escolherBase(p, mau) {
      let m = null, md = 1e9; for (const c of M.clareiras) { if (J.js.some(q => q !== p && q.papel === 'elfo' && vivo(q) && (!q.humano || q.bot) && q.ia.base === c.id) || J.obras.some(b => b.p !== p && baseEm(b.i, b.j) === c.id)) continue; let v = dist(p.u, c) * .6 + rnd() * 30 - dist(M.toca, c) * .2; if (mau) v -= dist(mau, c) * 1.2; if (p.ia.base === c.id && mau) v += 60; if (c.porte === 'pequena') v += 30; if (v < md) { md = v; m = c; } }
      if (m) { p.ia.base = m.id; manda(p, { t: 'ir', x: m.dentro[0], z: m.dentro[1] }); }
    }
    /* Troll: caça quem está mais fraco, bate para ganhar ouro, foge quando está para cair. Como a loja devolve o preço cheio, ele refaz a bolsa inteira a cada visita:
       reparte tudo o que tem entre dano, ritmo, defesa, vida e cura */
    const precoDe = k => ITENS[k].ouro + ITENS[k].madeira * LB, FILAS = [['armas', .3], ['ritmo', .2], ['armaduras', .18], ['vida', .14], ['cura', .18]].map(([l, w]) => [LOJAS[l].itens.filter(k => !ITENS[k].semReparo && !ITENS[k].usa && !k.startsWith('troll_')), w]);
    function bolsaPara(total) { const l = []; let sobra = total; for (const [f, w] of FILAS) { let m = null; for (const k of f) if (precoDe(k) <= total * w && (!m || precoDe(k) > precoDe(m))) m = k; l.push(m); if (m) sobra -= precoDe(m); }
      for (let n = 0; n < 40; n++) { let m = -1, mk = null; FILAS.forEach(([f], i) => { const k = l[i] ? f[f.indexOf(l[i]) + 1] : f[0]; if (!k) return; const d = precoDe(k) - (l[i] ? precoDe(l[i]) : 0); if (d <= sobra && (m < 0 || d < m)) { m = d; mk = [i, k]; } }); if (!mk) break; l[mk[0]] = mk[1]; sobra -= m; } let x = null; for (const k of [...FILAS[0][0], 'troll_boots', 'troll_boots_2']) if (precoDe(k) <= sobra && (!x || precoDe(k) >= precoDe(x))) x = k; l.push(x); return l.filter(Boolean); }
    const gasto = p => p.bolsa.reduce((s, q) => s + (q ? precoDe(q.k) : 0), 0);
    function compras(p) {
      if (!naToca(p)) return; const cab = NIVEIS[J.cabana]; if (cab && p.papel === 'troll' && valor(p) > (cab.ouro + cab.madeira * LB) * 2.5) { if (cab.madeira * LB > p.ouro + p.madeira * LB) for (let v = p.bolsa.length - 1; v >= 0 && p.ouro + p.madeira * LB < cab.madeira * LB; v--) manda(p, { t: 'vendeItem', v }); for (let n = 0; n < 200 && p.madeira < cab.madeira; n++) if (!manda(p, { t: 'madeira', q: p.ouro >= 8 * LB ? 8 : 1 })) break; manda(p, { t: 'cabana' }); } if (p.ouro + p.madeira * LB < Math.max(80, gasto(p) * .25)) return;
      const quer = bolsaPara(valor(p)), falta = quer.slice(); for (let v = 0; v < p.bolsa.length; v++) { const q = p.bolsa[v]; if (!q) continue; const i = falta.indexOf(q.k); if (i >= 0) falta.splice(i, 1); else manda(p, { t: 'vendeItem', v }); }
      const M1 = falta.reduce((s, k) => s + ITENS[k].madeira, 0), O1 = falta.reduce((s, k) => s + ITENS[k].ouro, 0); for (let n = 0; n < 200 && p.madeira < M1; n++) if (!manda(p, { t: 'madeira', q: M1 - p.madeira >= 8 && p.ouro >= 8 * LB ? 8 : 1 })) break; for (let n = 0; n < 20 && p.ouro < O1 && p.madeira > M1; n++) if (!manda(p, { t: 'madeira', q: -1 })) break;
      for (const k of falta) manda(p, { t: 'item', k });
    }
    function pensarTroll(p) {
      const u = p.u, I = p.ia, S = p.st, casa = naToca(p); if (u.canal) return; if (casa) compras(p); if (J.t < TROLL.solta) return; const mao = p.ouro + p.madeira * LB, junto = gasto(p), rico = mao > Math.max(100, junto * .8) || p.ouro > V.teto * .6;
      const f = u.hp / u.vida, apanha = J.t - u.ult < 3, alvoObra = u.alvo && u.alvo.i !== undefined ? u.alvo : null, quase = alvoObra && alvoObra.k === 'muro' && alvoObra.hp / alvoObra.vida < .35;
      // Elfo à vista e ao alcance dos pés: vale a corrida
      const pertoDe = J.js.filter(q => q.papel === 'elfo' && vivo(q) && perto(q.u, u, 16) && J.ve('troll', q.u)).map(q => q.u).sort((a, b) => d2(a, u) - d2(b, u) || a.id - b.id)[0]; let pega = null; if (pertoDe) { const r = rota(2, u.x, u.z, pertoDe.x, pertoDe.z), e = r[r.length - 1]; if (e && (e[0] - pertoDe.x) * (e[0] - pertoDe.x) + (e[1] - pertoDe.z) * (e[1] - pertoDe.z) < 5) pega = pertoDe; }
      // perda: quanto de vida some por segundo; resta: em quantos segundos ele cai nesse ritmo
      const passou = Math.max(DT, J.t - I.viu); I.perda = (I.perda * 3 + Math.max(0, I.hp - u.hp)) / (3 + passou); I.hp = u.hp; I.viu = J.t; const resta = u.hp / Math.max(.01, I.perda);
      if (!alvoObra) I.muro = null; else if (!I.muro || I.muro.id !== alvoObra.id || alvoObra.hp < I.muro.hp - alvoObra.vida * .04) I.muro = { id: alvoObra.id, hp: alvoObra.hp, t: J.t }; const empacou = I.muro && J.t - I.muro.t > 25 && mao > Math.max(100, junto * .3);
      if (I.foge) { if (casa ? f > .95 : !apanha && f > .9) I.foge = false; } else if (f < I.brio * (pega ? .5 : quase ? .7 : 1) && apanha || apanha && f < .75 && resta < (pega || quase ? 2.5 : 5)) I.foge = true;
      if (I.foge || !casa && !pega && !quase && (empacou || rico) || casa && f < .85) { if (casa) { if (u.ordem) manda(p, { t: 'parar' }); return; } if (apanha && I.foge && pronto(u, 'sumir')) manda(p, { t: 'magia', k: 'sumir' }); if ((!apanha || !J.obras.some(b => b.k === 'torre' && !b.obra && perto(b, u, alcance(b)))) && pronto(u, 'teleporte') && dist(u, M.toca) > 30) { manda(p, { t: 'magia', k: 'teleporte' }); return; } if (!u.ordem || u.ordem.t !== 'ir' || !u.rota) manda(p, { t: 'ir', x: M.toca.x, z: M.toca.z + 4 }); return; }
      if (pega) { if (!u.ordem || u.alvo !== pega) manda(p, { t: 'bater', id: pega.id }); return; }
      // bases conhecidas: quanto tempo aguenta e quanto leva para abrir. Com outro Troll em jogo, cada um cuida de um Elfo; só se juntam quando sobra um
      const outros = trollsDe().filter(q => q !== p && q.papel === 'troll' && vivo(q)), dele = q => q.u.alvo && q.u.alvo.i !== undefined ? q.u.alvo.p.i : q.humano && !q.bot ? null : q.ia.alvo, sobram = J.js.filter(q => q.papel === 'elfo' && vivo(q)).length, ocupado = q => sobram > 1 && outros.some(o => dele(o) === q.i);
      let m = null, md = -1; const meu = S.dano / (TROLL.bate * 100 / cadDe(u)); for (const q of J.js) { if (q.papel !== 'elfo' || !vivo(q) || ocupado(q)) continue; const l = q.obras.filter(b => b.vista); if (!l.length) continue; const muro = l.filter(b => b.k === 'muro').sort((a, b) => d2(a, u) - d2(b, u) || a.id - b.id)[0], alvo = muro || l[0]; let dps = 0; for (const b of l) if (b.k === 'torre' && !b.obra && perto(b, alvo, alcance(b) + 2)) dps += danoDe(b); dps *= armadura(S.arm); const aguenta = u.vida / Math.max(.4, dps - S.regen), abre = alvo.hp / Math.max(.2, meu * armadura(nivel(alvo).arm || 0) - alvo.vida * .04), v = Math.min(4, aguenta / Math.max(2, abre)) + Math.min(1, aguenta / 60) - dist(u, alvo) / 200 + (I.alvo === q.i ? .25 : 0) - ((I.visto[q.i] || -99) > J.t - 25 ? .8 : 0); if (v > md || !m) { md = v; m = { q, alvo }; } }
      if (m) { I.alvo = m.q.i; if (alvoObra && alvoObra.p === m.q) return; manda(p, { t: 'bater', id: m.alvo.id }); return; } I.alvo = null;
      // ninguém conhecido: revela uma parte do mapa e ronda a entrada das bases, da mais perto para a mais longe
      if (!I.ronda.length) I.ronda = M.clareiras.map(c => c.id); if (pronto(u, 'revela')) { const c = M.clareiras[I.ronda[Math.floor(rnd() * I.ronda.length)]]; manda(p, { t: 'magia', k: 'revela', x: c.x, z: c.z }); }
      if (I.rumo !== null) { const c = M.clareiras[I.rumo]; if ((u.x - c.porta[0]) * (u.x - c.porta[0]) + (u.z - c.porta[1]) * (u.z - c.porta[1]) > 40 && u.rota) return; I.ronda = I.ronda.filter(q => q !== I.rumo); I.rumo = null; if (!I.ronda.length) return; }
      let r = null, rd = 1e9; for (const q of I.ronda) { const c = M.clareiras[q], v = dist(u, c) + outros.reduce((a, o) => a + Math.max(0, 40 - dist(o.u, c)), 0) + rnd() * 12; if (v < rd) { rd = v; r = q; } } I.rumo = r; const c = M.clareiras[r]; manda(p, { t: 'bater', x: c.porta[0], z: c.porta[1] });
    }

    /* ---- começo: o Troll na base dele, cada Elfo num ponto de saída ---- */
    { const l = mistura(M.elfos.slice()); let n = 0; for (const p of J.js) if (p.lado === 'troll') corpo(p, M.toca.x + (p.v ? 3 : 0), M.toca.z + 4.5); else { const [i, j] = l[n++ % l.length]; corpo(p, (i + .5) * L, (j + .5) * L); } }
    J.passo = () => {
      if (J.fim) { J.t += DT; J.passos++; for (const p of J.js) for (const u of [p.u, p.trab]) if (u) { u.px = u.x; u.pz = u.z; u.anda = 0; if (u.morto) u.morto += DT; } return; }
      J.passos++; J.t = J.passos * DT; if (J.luz.length) J.luz = J.luz.filter(q => q.ate > J.t);
      for (const b of J.obras.slice()) if (b.k === 'mina' && !b.obra && (b.tem -= nivel(b).ganha * vel * DT) <= 0) tirar(b, 'esgota');
      for (const p of J.js) {
        const f = folga(p) * DT; if (p.lado === 'troll') { ganha(p, p.renda * f); if (J.cabana >= 5 && NIVEIS[4].troca && p.troca && p.ouro >= LB) { const q = Math.floor(p.ouro / LB); p.ouro -= q * LB; poeM(p, q); } continue; } if (p.papel !== 'elfo' || !p.vidas) continue;
        let muda = false; for (const w of [...p.wisps, ...p.dourados]) { if (!w.colhe && J.t >= w.chega) { w.colhe = true; muda = true; } if (J.t >= w.ate) { some1(w); muda = true; J.ev.push({ t: 'apaga', w, p: null }); } } if (muda) contas(p);
        ganha(p, p.renda * f); p.ganhoTotal += p.renda * f; poeM(p, p.rendaM * f); if (p.treina && (p.treina.falta -= DT) <= 1e-6) { nasce(p, p.treina.nv); p.treina = null; }
      }
      const vz = J.passos % 2 ? J.js.slice().reverse() : J.js; for (const p of vz) { viver(p); if (p.trab) serve(p); } for (const b of J.obras.slice()) if (!b.morta) trabalhar(b);
      if (J.passos % 3 === 0) for (const b of J.obras) if (!b.vista && J.ve('troll', b)) { b.vista = true; J.ev.push({ t: 'achou', b }); }
      for (const f of J.voo) { f.k += DT / f.dur; f.ax = f.v.x; f.az = f.v.z; if (f.k >= 1) { chegou(f); if (J.fim) break; } } J.voo = J.voo.filter(f => f.k < 1 && !f.v.morto);
      if (J.passos === Math.round(TROLL.solta / DT)) J.ev.push({ t: 'solta' });
      for (const p of vz) if (!p.humano || p.bot) if ((p.ia.pensa -= DT) <= 0) { p.ia.pensa = (!contra(p) ? .7 : p.papel === 'elfo' ? [5, 2.8, .7, .3][dif] : [1.3, .7, .45, .2][dif]) * (.7 + rnd() * .6); pensar(p); }
    };
    // resumo da partida num número: duas telas certas dão sempre o mesmo
    J.marca = () => { let h = 7; const m = v => { h = Math.imul(h ^ Math.floor(v * 1000), 16777619) >>> 0; }; for (const p of J.js) { m(p.u.x); m(p.u.z); m(p.u.hp % 1e6); m(p.ouro % 1e6); m(p.madeira % 1e6); p.bolsa.forEach((q, v) => q && m(precoDe(q.k) % 1e6 + v)); if (p.trab) { m(p.trab.x); m(p.trab.z); } } for (const b of J.obras) { m(b.hp % 1e6); m(b.nv); } for (const p of J.js) for (const w of p.wisps) { m(w.i * 1000 + w.j + w.nv / 10); m(w.hp); } m(J.preco); return h; };
    return J;
  }
  /* ---- em palavras, para o painel e para a enciclopédia: [nome, valor] ---- */
  const dec = (n, c = 0) => n.toLocaleString('pt-BR', { maximumFractionDigits: c }), seg = n => dec(n, 2) + ' s', segura = a => a ? ['Defesa', `${dec(a)} (segura ${dec(100 - 100 * armadura(a), 1)}%)`] : null;
  const dadosDe = (k, n, V = VELOCIDADES[1]) => [['Vida', dec(n.vida)], segura(n.arm), n.ganha && ['Dá', dec(n.ganha * V.vezes) + ' de ouro por segundo'], n.tem && ['Tem', dec(n.tem) + ' de ouro'], n.dano && ['Dano', n.dano[0] === n.dano[1] ? dec(n.dano[0]) : `${dec(n.dano[0])} a ${dec(n.dano[1])}`], n.dano && ['Atira a cada', seg(n.cad)], k === 'torre' && ['Alcance', dec(n.alc + (n.maisAlc || 0))], n.mana && ['Antifeed', `${dec(Math.ceil(n.mana / V.golpe))} golpes`], n.t && ['Demora', seg(n.t)]].filter(Boolean);
  const poderes = n => [n.ve && 'Enxerga quem está invisível.', n.mira && 'Mira: no mesmo alvo, atira cada vez mais rápido (até +278 de ritmo).', n.cabeca && 'Tiro na cabeça: 5% de chance de cortar a velocidade do alvo pela metade.', n.veneno && `Veneno: cada tiro tira 5% da cura do alvo por ${n.veneno} s, e vai somando.`, n.gelo && `Gelo: 20% de chance de deixar o alvo mais lento para andar e bater por ${n.gelo > 1 ? 4 : 3} s, e vai somando.`, n.auraAlc && `Aura: as torres perto ganham ${n.auraAlc[0]} de alcance.`, n.auraArm && `Aura: o Troll que chega perto perde ${dec(n.auraArm[0])} de defesa.`, n.auraDano && `Aura: as torres perto ganham ${dec(n.auraDano[0])} de dano.`, n.auraCad && `Aura: as torres perto ganham ${n.auraCad[0]} de ritmo.`, n.lamina && 'O tiro atravessa o alvo e acerta quem estiver atrás.', n.critico && `${n.critico[0]}% de chance de dar ${n.critico[1] / 100} vezes o dano.`, n.flechas && `Atira em ${n.flechas} alvos de uma vez.`, n.pilha && `Cada tiro seguido soma ${n.pilha} de dano mágico.`, n.furiaTroll && `Cuidado: os Trolls perto dela ganham ${dec(n.furiaTroll[0])} de defesa, ${dec(n.furiaTroll[1])} de ritmo e ${dec(n.furiaTroll[2])} de cura.`, n.fim && `Tira ${dec(n.fim[0])} de vida de todos os Trolls a cada ${seg(n.fim[1])}, onde estiverem.`].filter(Boolean);
  const ATRIB = { dano: 'Dano', arm: 'Defesa', vida: 'Vida', regen: 'Cura por segundo', cad: 'Ritmo dos golpes', vel: 'Velocidade' }, dadosItem = k => { const I = ITENS[k]; return [...Object.keys(ATRIB).filter(a => I[a]).map(a => [ATRIB[a], '+' + dec(I[a])]), I.magica && ['Dano mágico', `−${I.magica}%`], I.semReparo && ['Sem conserto', seg(I.semReparo)], I.raio && ['Raio', dec(I.raio)], I.dur && ['Dura', seg(I.dur)], I.cd && ['Recarga', seg(I.cd)]].filter(Boolean); };
  const textoItem = k => ITENS[k].semReparo ? 'O que você bater não pode ser consertado por um tempo. Só cabe um.' : ITENS[k].usa ? 'Use num ponto do mapa para mostrar tudo em volta dele.' : '';
  // a imagem (jogo/miniaturas/itens, feita por cubos/itens.py) e a raridade de cada item: a mesma conta do raridade() de lá
  const RARIDADES = [['Comum', '#8d95a2'], ['Incomum', '#5fc25a'], ['Raro', '#4a9cff'], ['Épico', '#b062ff'], ['Lendário', '#ffab2e'], ['Divino', '#ff4f3e']];
  for (const k in ITENS) { const n = +(/_(\d+)$/.exec(k) || [0, 1])[1], I = ITENS[k], r = /^(disable|troll|reveal)/.test(k) ? n + 2 : n < 4 ? 0 : n < 7 ? 1 : n < 9 ? 2 : n < 11 ? 3 : n < 13 ? 4 : 5; I.img = 'itens/' + k; [I.rar, I.cor] = RARIDADES[r]; }
  // o modelo, o visual (1 a 5) e meia largura dele em metros
  const MT = [[3, 'te_visao', 2.1], [12, 'te_torre4', 2.56], [17, 'te_torre6', 2.56], [19, 'te_torre10', 2.56], [21, 'te_torre8', 2.56], [24, 'te_torre7', 3.25], [27, 'te_torre11', 2.56], [30, 'te_torre5', 2.56], [31, 'te_torre7', 3.25], [37, 'te_torre9', 3.75]], VT = { 1: 1, 2: 3, 3: 5, 4: 1, 5: 1, 6: 2, 7: 2, 8: 2, 9: 3, 10: 3, 11: 4, 12: 5, 13: 3, 14: 4, 15: 4, 16: 5, 17: 5, 18: 4, 20: 4, 22: 4, 23: 4, 25: 4, 26: 4, 28: 4, 36: 4 };
  const passoV = (n, max) => Math.max(1, Math.min(5, Math.ceil(n * 5 / max)));
  function modelo(k, nv) {
    if (k === 'torre') { const [, m, h] = nv === 1 ? MT[1] : MT.find(q => nv <= q[0]); return [m, VT[nv] || 5, h]; }
    if (k === 'casa') return nv < 8 ? ['elfo_lar', passoV(nv, 7), 4.19] : nv < 15 ? ['elfo_quartel', passoV(nv - 7, 7), 4.75] : ['elfo_sede', 5, 4.75];
    if (k === 'muro') return ['te_muro', passoV(nv, 21), 2.56]; const [m, h, max] = { mercador: ['elfo_loja', 4.44, 3], guilda: ['te_oficina', 3.63, 1], natureza: ['elfo_bosque', 4.13, 1], mina: ['elfo_garimpo', 4.44, 10], lab: ['te_lab', 3, 14], bandeira: ['te_bandeira', .9, 1] }[k]; return [m, max > 1 ? passoV(nv, max) : k === 'bandeira' ? 1 : 4, h];
  }
  const MODELO_TROLL = { cabana: ['troll_sede', 4.94], armas: ['troll_arsenal', 4.75], armaduras: ['troll_quartel', 4.81], ritmo: ['troll_loja', 4.31], cura: ['troll_fogueira', 4.69], vida: ['troll_altarh', 4.81] };
  const Elfos = { novo, dadosDe, poderes, dadosItem, textoItem, modelo, MODELO_TROLL, MAX_JOGADORES: 12, MAPAS, OBRAS, ELENCO, WISPS, WISP, DOURADO, TRABALHADORES, CONSTRUTOR, ITENS, LOJAS, Itens, MAGIAS, TROLL, ENT, HIENA, FADA, CABANA, CABANA1, FONTE, TIRO, VELOCIDADES, INICIO, LB, MADEIRA, VENDA, CORES, COR_TROLL, DT, L, U, MATA, ESTRADA, CLAREIRA, TOCA, ARVORE, VEDADO, alcDe, ALC, tiroDe, tamDe, armadura, montarMapa };
  if (no) module.exports = Elfos; else g.Elfos = Elfos;
})(typeof globalThis !== 'undefined' ? globalThis : this);
