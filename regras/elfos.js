// Regras do Troll and Elves, sem tela. Roda igual no navegador, no servidor e nos testes.
// Todos na sala calculam a mesma partida: aqui só entram + - * / e raiz quadrada, que dão o mesmo resultado em qualquer navegador.
// Nada de Math.random, seno, potência ou hypot neste arquivo.
(g => {
  const DT = .1, L = 1.6;   // L: lado de um quadro. O Ent passa num vão de 1 quadro e atravessa a Muralha; o Troll e a Hiena só passam num vão de 2
  const dobra = (a, n) => { let v = a; for (let i = 0; i < n; i++) v *= 2; return v; }, lista = (n, f) => Array.from({ length: n }, (_, i) => f(i));

  /* ---- mapas: blocos separados por estrada, cada um com uma clareira de uma entrada só; a base dos Trolls fica no meio ---- */
  const MAPAS = {
    clareira: { nome: 'Clareira', tam: 'Pequeno', tema: 'floresta', nx: 3, nz: 3, semente: 11, enormes: 1, elfos: 4, ideal: [1, 3], manha: 840, forca: [[1, .6], [2, .95], [3, 1], [4, 1.2]], dupla: 1.3 },
    nevado: { nome: 'Vale Nevado', tam: 'Médio', tema: 'neve', nx: 5, nz: 3, semente: 27, enormes: 2, elfos: 7, ideal: [3, 5], manha: 960, forca: [[1, 1.2], [2, 1.7], [3, 2.3], [5, 4], [7, 4.5]], dupla: 1.2 },
    outono: { nome: 'Bosque de Outono', tam: 'Grande', tema: 'outono', nx: 5, nz: 5, semente: 43, enormes: 4, elfos: 10, ideal: [5, 8], manha: 1080, forca: [[1, 2], [3, 2.3], [5, 3.1], [8, 4.4], [10, 5]] },
    pantano: { nome: 'Pântano Sem Fim', tam: 'Enorme', tema: 'pantano', nx: 7, nz: 5, semente: 58, enormes: 5, elfos: 11, ideal: [8, 11], manha: 1200, forca: [[1, 1.6], [3, 2], [5, 2.6], [8, 5], [11, 5.8]], dupla: 1.05 }
  };
  const PEQUENAS = .36;   // parte das bases de um bloco só que é apertada
  const ANDAR = 2.8, RAMPA = 6, SOBE = 3, PLANO = 4;   // relevo: altura de um andar das ruas, quadros de uma ladeira de rua, quadros da rampa de uma base e chão plano entre a Muralha e a rampa
  const BX = 24, BZ = 24, RUA = 4, BORDA = 3, MATA = 0, ESTRADA = 1, CLAREIRA = 2, TOCA = 3, ARVORE = 4;   // ARVORE: árvore de colher, solta no chão. Barra o caminho, mas não a vista nem o golpe

  /* ---- construções dos Elfos. tam: quadros de lado; ouro e madeira são o preço de cada nível; pede = o que precisa existir antes
     direto: ergue-se vazia e de graça (nível 0); depois se escolhe o nível, paga-se só o preço dele, e ele não muda mais. tem: quanto ouro há no veio ---- */
  const N = (ouro, madeira, vida, o = {}) => ({ ouro, madeira, vida, ...o });
  const OBRAS = {
    muro: { nome: 'Muralha', tam: 2, max: 4, texto: 'Fecha a base. O Troll precisa derrubar; os Elfos passam por ela como num portão.',
      nv: [[4, 100, 1], [8, 160, 1], [16, 250, 2], [32, 380, 2], [64, 560, 2], [128, 900, 4], [256, 1600, 4], [512, 2900, 4], [1024, 5400, 6], [2048, 10240, 6], [4096, 20480, 8, 32], [8192, 40960, 10, 64], [16384, 81920, 12, 128], [32768, 163840, 14, 256], [65536, 300000, 16, 512], [120000, 420000, 20, 1024], [200000, 600000, 25, 1024], [320000, 900000, 32, 2048]]
        .map(([o, v, a, m = 0], i) => N(o, m, v, { arm: a, pede: i >= 15 ? { salao: 5, lab: 1 } : i >= 13 ? { salao: 3 } : i >= 10 ? { salao: 2 } : i >= 5 ? { salao: 1 } : {} })) },
    casa: { nome: 'Casa', tam: 2, max: 1, texto: 'Dá ouro o tempo todo e abriga os wisps. Cada nível rende quase o dobro e abre lugar para mais um wisp. Depois que o Troll é solto, ele vê o Elfo que não tiver Casa. Quem perde a sua tem 1 minuto para pôr outra.',
      nv: lista(10, i => N(i ? dobra(50, i - 1) : 0, i >= 5 ? dobra(32, i - 5) : 0, dobra(40, i), { ganha: [2, 4, 7, 13, 24, 44, 80, 145, 260, 470][i], wisps: 3 + i, pede: [{}, { muro: 1 }, { muro: 3 }, { salao: 1 }, { muro: 7 }, { salao: 3 }, { muro: 9 }, { muro: 11 }, { muro: 12 }, { salao: 5, muro: 13 }][i] })) },
    torre: { nome: 'Árvore Guardiã', tam: 2, max: 10, texto: 'Atira no Troll. São quatro tipos, e no nível 11 cada um vira um de dois.',
      nv: [[16, 8], [24, 17], [40, 32], [80, 56], [160, 98], [320, 165], [640, 310, 16], [1280, 600, 32], [2560, 1160, 64], [5120, 2200, 128], [10240, 3600, 256], [20480, 6600, 512], [40960, 12000, 900], [81920, 22500, 1500], [163840, 42000, 2500]].map(([o, d, m = 0], i) => N(o, m, dobra(20, i), { dano: d, pede: i >= 9 ? { lab: 1 } : i >= 4 ? { salao: Math.min(5, i - 2) } : i >= 2 ? { salao: 1 } : {} })) },
    salao: { nome: 'Salão da Copa', tam: 3, max: 1, texto: 'Libera níveis melhores de tudo. Nele se compra e se vende madeira.', nv: [N(64, 0, 200), N(260, 0, 500, { pede: { muro: 5 } }), N(600, 0, 1200, { pede: { muro: 7 } }), N(1700, 30, 3000, { pede: { muro: 9 } }), N(3200, 70, 6000, { pede: { muro: 11 } })] },
    bosque: { nome: 'Árvore da Vida', tam: 3, max: 1, texto: 'Nela se compram os wisps, que colhem madeira nas árvores de colher da base. O Troll apaga os que alcançar. Cada nível libera wisps melhores. Quantos cabem depende do nível da Casa.', nv: [80, 800, 5000, 14000, 26000].map((o, i) => N(o, 0, dobra(100, i), { pede: { salao: [1, 1, 3, 4, 5][i] } })) },
    oficina: { nome: 'Oficina', tam: 2, max: 1, texto: 'Os consertadores arrumam sozinhos o que estiver quebrado na base.', nv: [[60, .5], [500, .8], [3000, 1.1], [14000, 1.4], [60000, 1.8]].map(([o, c], i) => N(o, 0, dobra(60, i), { conserta: c / 100, pede: i ? { salao: [1, 1, 2, 4, 5][i] } : {} })) },
    // luxo: os níveis além do primeiro ajudam, mas nada depende deles
    poco: { nome: 'Poço da Lua', tam: 2, max: 1, luxo: 1, texto: 'Perto dele você se cura e suas magias voltam mais rápido.', nv: [[300, 2, 4], [1200, 2.3, 5], [5000, 2.6, 6], [20000, 3, 7], [80000, 3.5, 8]].map(([o, v, c], i) => N(o, 0, dobra(300, i), { volta: v, cura: c / 100, raio: 9 + i, pede: { salao: i + 1 } })) },
    visao: { nome: 'Olho da Coruja', tam: 1, max: 2, luxo: 1, texto: 'Enxerga longe e revela o Troll invisível.', nv: [[200, 20], [800, 60], [3000, 150], [12000, 400], [40000, 1000]].map(([o, m], i) => N(o, m, dobra(300, i), { olho: i * 3, pede: { salao: Math.max(2, i + 1) } })) },
    lab: { nome: 'Laboratório', tam: 2, max: 1, luxo: 1, texto: 'Libera os últimos níveis da Muralha, das torres e da Mina de Ouro. Cada nível dele deixa as suas torres 4% mais fortes.', nv: [[6000, 256], [20000, 600], [50000, 1500], [120000, 3000], [250000, 6000]].map(([o, m], i) => N(o, m, dobra(3000, i), { torres: i * .04, pede: { salao: 5 } })) },
    mina: { nome: 'Mina de Ouro', tam: 2, max: 24, direto: true, texto: 'Ponha no chão, clique nela e escolha o nível, que se paga em madeira: aí ela começa a dar ouro, até o veio acabar e o lugar ficar livre.',
      nv: [[30, 3], [90, 8], [260, 19], [750, 45], [2200, 105], [6000, 250], [17000, 610], [45000, 1450]].map(([m, g], i) => N(0, m, dobra(120, i), { ganha: g, tem: g * (360 + 40 * i), pede: i > 5 ? { lab: 1 } : { salao: Math.max(1, i) } })) }
  };
  /* ---- tipos de torre: quatro para erguer, e cada um se divide em dois ao passar para o nível RAMO (de: de quem ele sai). Preço e níveis são os mesmos (OBRAS.torre)
     alc: soma no alcance; cad: um tiro a cada tantos segundos; dano: vezes o da tabela, por segundo; salao: nível do Salão que ela pede
     lento, veneno, racha: o que o tiro deixa no Troll; area: pega quem estiver a até tanto do alvo; tiro: que cara ele tem na tela
     a torre mira antes do primeiro tiro e vai esquentando: começa com TORRE.frio do dano e chega ao total em uns 4 s ---- */
  const VAZIA = N(0, 0, 20), VAZIAS = 4;   // a mina que ainda não tem nível: frágil, não rende, e só cabem tantas esperando
  const RAMO = 11, TIPOS = [
    { nome: 'Árvore Guardiã', curto: 'Dano', tiro: 'pedra', alc: 0, cad: 1, dano: 1, texto: 'Joga pedras. É a que mais machuca no começo.' },
    { nome: 'Sentinela', curto: 'Alcance', tiro: 'flecha', alc: 4.5, cad: 1.8, dano: .75, salao: 1, texto: 'Flechas de muito longe. Protege do fundo da base.' },
    { nome: 'Salgueiro de Gelo', curto: 'Gelo', tiro: 'gelo', alc: .5, cad: 1.2, dano: .5, lento: .25, salao: 1, texto: 'Machuca menos, mas deixa o Troll 25% mais lento.' },
    { nome: 'Cogumelo Venenoso', curto: 'Veneno', tiro: 'veneno', alc: 0, cad: 1.5, dano: .75, veneno: 2.5, salao: 2, texto: 'O veneno ignora o Escudo e não deixa o Troll recuperar vida.' },
    { de: 0, nome: 'Espinheiro', curto: 'Espinheiro', tiro: 'espinho', alc: -2, cad: .4, dano: 1.5, texto: 'Espinhos sem parar. O maior dano de todos, mas só de perto.' },
    { de: 0, nome: 'Carvalho do Trovão', curto: 'Trovão', tiro: 'raio', alc: 1.5, cad: 2.6, dano: 1.15, area: 4, texto: 'Um raio forte de vez em quando. Pega todos que estiverem juntos.' },
    { de: 1, nome: 'Olho de Falcão', curto: 'Falcão', tiro: 'flecha', alc: 8, cad: 2.6, dano: .9, texto: 'O maior alcance de todos: acerta o Troll bem antes de ele chegar.' },
    { de: 1, nome: 'Sentinelas Gêmeas', curto: 'Gêmeas', tiro: 'flecha', alc: 3.5, cad: .7, dano: 1.2, texto: 'Dois arcos. Perde um pouco de alcance e ganha muito dano.' },
    { de: 2, nome: 'Coração do Inverno', curto: 'Inverno', tiro: 'gelo', alc: 1, cad: 1.4, dano: .6, lento: .42, area: 4, texto: 'Deixa 42% mais lentos todos os que estiverem juntos.' },
    { de: 2, nome: 'Lança de Gelo', curto: 'Lança', tiro: 'gelo', alc: 1, cad: 1.6, dano: 1.05, lento: .25, texto: 'Dobra o dano do gelo e continua deixando 25% mais lento.' },
    { de: 3, nome: 'Praga', curto: 'Praga', tiro: 'veneno', alc: .5, cad: 1.5, dano: .95, veneno: 4, area: 3.5, texto: 'O veneno se espalha em volta e dura mais.' },
    { de: 3, nome: 'Esporo Corrosivo', curto: 'Corrosivo', tiro: 'acido', alc: .5, cad: 1.5, dano: .7, veneno: 2.5, racha: .2, texto: 'O Troll atingido toma 20% mais dano de todas as torres.' }
  ];
  const ramosDe = tp => TIPOS.map((t, i) => t.de === tp ? i : -1).filter(i => i >= 0), faixaDe = nv => nv > 10 ? 2 : nv > 5 ? 1 : 0, alcDe = (nv, tp = 0) => [13, 14.5, 16][faixaDe(nv)] + TIPOS[tp].alc;   // o alcance cresce a cada 5 níveis
  /* ---- wisps: se compram na Árvore da Vida, cada nível dela libera tipos melhores (arvore). Voam até uma árvore e ficam colhendo ---- */
  const WISPS = [['Wisp Jovem', 30, .2], ['Wisp Verde', 100, .4], ['Wisp Ligeiro', 330, .85], ['Wisp Radiante', 1100, 1.9], ['Wisp Dourado', 3600, 4.2], ['Wisp da Aurora', 12000, 9.5], ['Wisp Ancestral', 36000, 20], ['Wisp das Estrelas', 100000, 42]].map(([nome, ouro, colhe], i) => ({ nome, ouro, colhe, arvore: [1, 1, 2, 2, 3, 3, 4, 5][i], vida: [12, 25, 60, 150, 380, 950, 2400, 6000][i] })), WISP = { vel: 6, longe: 16 }, COLHER = { pequena: 10, grande: 13, enorme: 20 }, FORA = 1, FILEIRA = 18;   // árvores de colher: no chão de cada base, conforme o tamanho; do lado de fora; e quantas a base tem de ter, contando a fileira da mata em volta
  /* ---- itens do Troll: cada nível custa o dobro. Só se compra na base ---- */
  const ITENS = {
    lamina: { nome: 'Lâmina', max: 14, texto: 'Mais dano. O dano nas construções vira ouro.', custo: n => dobra(100, n), v: n => 3 * (dobra(1, n) - 1), mostra: v => `+${v} de dano` },
    luva: { nome: 'Luvas', max: 6, texto: 'Bate mais rápido.', custo: n => [120, 450, 1500, 5000, 16000, 50000][n], v: n => [0, .2, .45, .75, 1.1, 1.5, 2][n], mostra: v => `+${Math.round(v * 100)}% de ataque` },
    amuleto: { nome: 'Amuleto', max: 14, texto: 'Mais vida.', custo: n => dobra(100, n), v: n => 150 * (dobra(1, n) - 1), mostra: v => `+${v} de vida` },
    colar: { nome: 'Colar', max: 13, texto: 'Recupera vida o tempo todo.', custo: n => dobra(100, n), v: n => 3 * (dobra(1, n) - 1), mostra: v => `+${v} de vida por segundo` },
    escudo: { nome: 'Escudo', max: 8, texto: 'Segura parte do dano das torres.', custo: n => dobra(150, n) * (n > 4 ? 1.5 : 1), v: n => [0, 2, 5, 10, 17, 27, 40, 58, 80][n], mostra: v => `segura ${Math.round(100 - 100 / (1 + .06 * v))}% do dano` },
    botas: { nome: 'Botas', max: 4, texto: 'Anda mais rápido.', custo: n => [200, 800, 3200, 12000][n], v: n => [0, .08, .16, .24, .32][n], mostra: v => `+${Math.round(v * 100)}% de velocidade` }
  };
  /* ---- magias: alvo = 'chao', 'obra' ou nada ---- */
  const MAGIAS = {
    elfo: {
      raiz: { nome: 'Raízes', texto: 'Prende o Troll no chão por 4,5 s.', cd: 34, alc: 15, alvo: 'chao', raio: 3.2, dur: 4.5 },
      casca: { nome: 'Casca de Ferro', texto: 'A construção não perde vida por 6 s.', cd: 110, alc: 20, alvo: 'obra', dur: 6 },
      salto: { nome: 'Passo da Mata', texto: 'Some e aparece adiante, até por cima das árvores.', cd: 28, alc: 13, alvo: 'chao' },
      clarao: { nome: 'Clarão', texto: 'Mostra o Troll invisível e não deixa ele usar magia por 6 s.', cd: 32, alc: 16, alvo: 'chao', raio: 5, dur: 6 }
    },
    troll: {
      vento: { nome: 'Vento', texto: 'Fica invisível e 40% mais rápido por 14 s, ou até bater. Só o Olho da Coruja enxerga.', cd: 38, dur: 14 },
      faro: { nome: 'Faro', texto: 'Marca no minimapa, por 8 s, a casa mais próxima, se houver uma por perto. Para ver a base é preciso ir até lá.', cd: 60, dur: 8, alc: 56 },
      volta: { nome: 'Chamado da Toca', texto: 'Depois de 2,5 s parado, volta para a base.', cd: 50, dur: 2.5 },
      furia: { nome: 'Fúria', texto: 'Por 7 s bate 60% mais rápido e nada o prende.', cd: 75, dur: 7 }
    },
    hiena: { bote: { nome: 'Bote', texto: 'Dispara 70% mais rápido por 4 s.', cd: 18, dur: 4 } },
    fada: {
      brisa: { nome: 'Brisa', texto: 'Deixa o Troll 45% mais lento por 4 s.', cd: 26, alc: 13, alvo: 'chao', raio: 4, dur: 4 },
      reparo: { nome: 'Pó de Fada', texto: 'Conserta 18% da vida de uma construção.', cd: 22, alc: 13, alvo: 'obra' }
    }
  };
  // de que raça é cada boneco deste jogo, e qual boneco dela é usado
  const ELENCO = { elfo: ['elfo', 'ent'], fada: ['elfo', 'fada'], wisp: ['elfo', 'wisp'], troll: ['troll', 'brigao'], hiena: ['troll', 'hiena'] };
  const TROLL = { vida: 460, dano: 5, golpe: .9, ouro: .8, cad: 1, regen: 1.5, vel: 5.7, alc: 1.7, ve: 15, vidas: 2, volta: 15, solta: 32, casa: 60 }, ENT = { vida: 70, vel: 5.1, regen: 1, ve: 14, conserta: .012, mao: 5 };
  const HIENA = { vida: .16, dano: .15, regen: .15, arm: .5, torre: .75, vel: 6.6, volta: 25, ve: 11, alc: 1.7 }, FADA = { vel: 6.5, ve: 11 }, TORRE = { mira: .8, frio: .55, esquenta: .25 }, VE_OBRA = 10, VE_OLHO = 21, OLHO = 15, VE_BASE = 9, DEGRAU = 1.4;   // HIENA: vida, dano, regen e arm são a parte que ela tem do Troll; torre: quanto do tiro entra nela. VE_BASE: de fora, o Troll só vê uma clareira desta distância. DEGRAU: mais alto que isto não se vê de baixo
  const INICIO = { ouro: 32, troll: 60 }, MADEIRA = { base: 24, sobe: 1.022, volta: .004, taxa: .8 }, VENDA = .5;
  const CORES = ['#2f6fe0', '#22a6c9', '#7b5be0', '#37a04a', '#e0b52e', '#d13f8c', '#8fce3a', '#5b8fd6', '#c77bff', '#2fc49a', '#f0a04a'], COR_TROLL = ['#d8342c', '#e8622a'];
  const NOMES = ['Dona Figueira', 'Seu Ipê', 'Zé Jatobá', 'Tia Peroba', 'Cida Samambaia', 'Vovó Raiz', 'Chico Galho', 'Beto Broto', 'Rita Mangue', 'Juca Pinheiro', 'Nega Aroeira', 'Tonho Casca'], NOMES_T = ['Grumbo', 'Zanzibuka', 'Rasga-Mato'];
  // quanto ouro o Troll rende (e, bem de leve, a vida do começo), conforme o mapa e os Elfos por Troll: sai de MAPAS[..].forca, com reta entre os pontos
  const DUPLA = 1.2;   // dois Trolls se ajudam: cada um rende um pouco menos
  const forcaDe = (mapa, r) => { const l = MAPAS[mapa].forca; if (r <= l[0][0]) return l[0][1]; for (let i = 1; i < l.length; i++) if (r <= l[i][0]) { const [a, x] = l[i - 1], [b, y] = l[i]; return x + (y - x) * (r - a) / (b - a); } return l[l.length - 1][1]; };

  /* ---- formatos das bases, desenhados à mão: # mata, . chão, M o lugar da Muralha. A primeira linha encosta na rua.
     Cada um é girado e espelhado ao entrar no mapa. O Troll precisa alcançar todo o chão, e a Muralha precisa fechar a única entrada ---- */
  const FORMATOS = {
    sala: '#####MM#######|#####MM#######|##..........##|##..........##|##..........##|##..........##|##..........##|##..........##|##..........##|##..........##',
    ele: '##MM##########|##MM##########|#.....########|#.....########|#.....########|#.....########|#...........##|#............#|#............#|#............#|#............#',
    cotovelo: '##########...#|##########...#|#####..###...#|###.....###MM#|##.......##MM#|##...........#|#............#|#............#|#...........##|##.........###|###.......####|####.....#####',
    redonda: '######MM######|######MM######|####.....#####|##.........###|#...........##|#............#|#............#|#............#|#............#|#...........##|##.........###|####.....#####',
    te: '######MM######|######MM######|#####....#####|#####....#####|#............#|#............#|#............#|#............#|####......####|####......####|####......####',
    dupla: '##MM##########|##MM##########|#......#######|#......##....#|#......##....#|#............#|#............#|#............#|#......##....#|#......##....#|#......##....#',
    ilha: '#######MM#####|#######MM#####|##..........##|#............#|#............#|#....###.....#|#....####....#|#.....###....#|#............#|#............#|##..........##',
    ferradura: '##MM##########|##MM##########|#....##......#|#....##......#|#....##......#|#....##......#|#....##......#|#....##......#|#............#|#............#|#............#|##..........##',
    escada: '###MM#########|###MM#########|##.......#####|##.......#####|##..........##|####........##|####.........#|#######......#|#######......#|#######......#|#########....#',
    ninho: '######MM######|######MM######|##..........##|##..........##|##..........##|##..........##|##..........##|##..........##|###........###',
    cruz: '######MM######|######MM######|####......####|####......####|#............#|#............#|#............#|#............#|#............#|####......####|####......####',
    beco: '##...#########|##...#########|##...#########|###MM#########|###MM#########|##.........###|#............#|#............#|#............#|##...........#|###.........##',
    esse: '#########MM###|#########MM###|######.......#|######.......#|######.......#|#............#|#...........##|#.......######|#.......######|#............#|#............#|#............#',
    // grandes: a maior parte das bases. Sobra lugar para espalhar mina
    salao: '########MM########|########MM########|#................#|#................#|#................#|#................#|#................#|#................#|#................#|#................#|#................#|#................#|#................#|##..............##',
    quina: '##MM##############|##MM##############|#.........########|#.........########|#.........########|#.........########|#.........########|#................#|#................#|#................#|#................#|#................#|#................#|#................#',
    patio: '########MM########|########MM########|#................#|#................#|#................#|#................#|#................#|#.....######.....#|#.....######.....#|#.....######.....#|#.....######.....#|##....######....##|##....######....##',
    lagoa: '########MM########|########MM########|##..............##|#................#|#................#|#................#|#......####......#|#......####......#|#......####......#|#................#|#................#|#................#|#................#|##..............##',
    degrau: '###MM#############|###MM#############|#..........#######|#..........#######|#..........#######|#..........#######|#................#|#................#|#................#|#................#|#######..........#|#######..........#|#######..........#|#######..........#',
    trevo: '########MM########|########MM########|#####........#####|#####........#####|#####........#####|#................#|#................#|#................#|#................#|#................#|#......####......#|#......####......#|#......####......#|#......####......#',
    arena: '#########MM#######|#########MM#######|#####........#####|###............###|##..............##|#................#|#................#|#................#|#................#|#................#|#................#|##..............##|###............###|#####........#####',
    galeria: '##MM##############|##MM##############|#.....####.......#|#.....####.......#|#.....####.......#|#.....####.......#|#................#|#................#|#................#|#.....####.......#|#.....####.......#|#.....####.......#|#.....####.......#|#.....####.......#',
    // as enormes juntam dois blocos
    vale: '##################MM##################|##################MM##################|######..........................######|##..................................##|#....................................#|#....................................#|#....................................#|#.........#####........#####.........#|#.........#####........#####.........#|#.........#####........#####.........#|#....................................#|#....................................#|#....................................#|##..................................##|######..........................######',
    corrente: '##MM##################################|##MM##################################|#..........###.........###...........#|#..........###.........###...........#|#..........###.........###...........#|#..........###.........###...........#|#....................................#|#....................................#|#....................................#|#....................................#|#..........###.........###...........#|#..........###.........###...........#|#..........###.........###...........#|#..........###.........###...........#|#..........###.........###...........#',
    cobra: '###################################MM#|###################################MM#|########.............####............#|########.............####............#|########.............####............#|########.............####............#|######...............................#|######...............................#|######...............................#|#............###........##############|#............###........##############|#......................###############|#......................###############|#......................###############|#......................###############'
  };
  for (const k in FORMATOS) FORMATOS[k] = FORMATOS[k].split('|');
  const PORTE = { pequena: [], grande: [], enorme: [] }, porteDe = k => { const n = FORMATOS[k][0].length; return n > 18 ? 'enorme' : n > 14 ? 'grande' : 'pequena'; }; for (const k in FORMATOS) PORTE[porteDe(k)].push(k);
  /* ---- monta o mapa: sempre o mesmo para o mesmo nome ---- */
  const prontos = {};
  function montarMapa(nome) {
    if (prontos[nome]) return prontos[nome]; const D = MAPAS[nome], { nx, nz } = D, W = nx * BX - RUA + BORDA * 2, H = nz * BZ - RUA + BORDA * 2, O = BORDA - RUA, t = new Uint8Array(W * H), protege = new Uint8Array(W * H), de = new Uint8Array(W * H); let s = D.semente * 7919 >>> 0, s2 = D.semente * 104729 >>> 0, s3 = D.semente * 15485863 % 2147483647;
    const rnd = () => { s = s + 0x6D2B79F5 | 0; let q = Math.imul(s ^ s >>> 15, 1 | s); q = q + Math.imul(q ^ q >>> 7, 61 | q) ^ q; return ((q ^ q >>> 14) >>> 0) / 4294967296; }, int = (a, b) => a + Math.floor(rnd() * (b - a + 1)), mistura = a => { for (let i = a.length - 1; i > 0; i--) { const j = int(0, i); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    const rnd2 = () => { s2 = Math.imul(s2 ^ s2 >>> 15, 1 | s2) + 0x6D2B79F5 | 0; const q = Math.imul(s2 ^ s2 >>> 13, 0x5bd1e995); return ((q ^ q >>> 15) >>> 0) / 4294967296; }, suave = k => k <= 0 ? 0 : k >= 1 ? 1 : k * k * (3 - 2 * k), rnd3 = () => (s3 = s3 * 16807 % 2147483647) / 2147483647;   // o relevo e as árvores têm cada um o seu sorteio
    const enche = (x, z, w, h, v) => { for (let j = z; j < z + h; j++) for (let i = x; i < x + w; i++) if (i >= 0 && j >= 0 && i < W && j < H) t[j * W + i] = v; }, guarda = (x, z, w, h) => { for (let j = z; j < z + h; j++) for (let i = x; i < x + w; i++) if (i >= 0 && j >= 0 && i < W && j < H) protege[j * W + i] = 1; };
    // ruas só entre os blocos: a beira do mapa é das bases, com a entrada para dentro. O é onde ficaria a rua 0
    for (let i = 1; i < nx; i++) enche(O + i * BX, BORDA, RUA, H - BORDA * 2, ESTRADA); for (let j = 1; j < nz; j++) enche(BORDA, O + j * BZ, W - BORDA * 2, RUA, ESTRADA);
    const mx = (nx - 1) / 2, mz = (nz - 1) / 2, clareiras = [], arvores = [], casas = [], IX = BX - RUA, IZ = BZ - RUA, X0 = b => O + RUA + b * BX, Z0 = b => O + RUA + b * BZ;
    { const X = X0(mx), Z = Z0(mz); enche(X + 2, Z + 2, IX - 4, IZ - 4, TOCA); enche(X + IX / 2 - 2, Z, 4, IZ, TOCA); enche(X, Z + IZ / 2 - 2, IX, 4, TOCA); for (const [a, b, k] of [[2, 2, 'casa'], [IX - 5, 2, 'cabana'], [2, IZ - 5, 'fogueira'], [IX - 5, IZ - 5, 'torre']]) { enche(X + a, Z + b, 3, 3, MATA); casas.push({ k, i: X + a, j: Z + b, x: (X + a + 1.5) * L, z: (Z + b + 1.5) * L }); } guarda(X, Z, IX, IZ); }
    // os terrenos: cada bloco é um; alguns vizinhos se juntam, e a rua entre eles vira mata
    const usado = new Set([mx + mz * nx]), lotes = []; { const pares = []; for (let z = 0; z < nz; z++) for (let x = 0; x < nx; x++) { if (x + 1 < nx) pares.push([x, z, 2, 1]); if (z + 1 < nz) pares.push([x, z, 1, 2]); } mistura(pares); for (const [x, z, a, b] of pares) { if (lotes.length >= D.enormes) break; const q = x + z * nx, r = x + a - 1 + (z + b - 1) * nx; if (usado.has(q) || usado.has(r)) continue; usado.add(q); usado.add(r); lotes.push([x, z, a, b]); if (a === 2) enche(X0(x) + IX, Z0(z), RUA, IZ, MATA); else enche(X0(x), Z0(z) + IZ, IX, RUA, MATA); } }
    for (let z = 0; z < nz; z++) for (let x = 0; x < nx; x++) if (!usado.has(x + z * nx)) lotes.push([x, z, 1, 1]); lotes.sort((a, b) => a[1] - b[1] || a[0] - b[0]);
    const saco = nomes => { let l = []; return () => { if (!l.length) l = mistura(nomes.slice()); return l.pop(); }; }, enormes = saco(PORTE.enorme), grandes = saco(PORTE.grande), pequenas = saco(PORTE.pequena), bocas = [], sos = lotes.filter(l => l[2] + l[3] === 2).length, portes = mistura(lista(sos, i => i < Math.round(sos * PEQUENAS)));
    // a entrada nunca dá para a beira do mapa; quem está encostado nela abre para o lado de dentro, e a porta fica perto do cruzamento
    const ladoDe = (x, z, a, b) => { const beira = [z === 0, z + b === nz, x === 0, x + a === nx], abre = [1, 0, 3, 2]; let l = [0, 1, 2, 3].filter(q => beira[abre[q]] && !beira[q]); if (!l.length) l = [0, 1, 2, 3].filter(q => !beira[q]); const m = l.filter(q => a > 1 ? q < 2 : b > 1 ? q > 1 : true); l = m.length ? m : [0, 1, 2, 3].filter(q => !beira[q] && (a > 1 ? q < 2 : q > 1)); return l[int(0, l.length - 1)]; };
    const viraDe = (F, lado, x, z, a, b, sorte) => { const ini = lado < 2 ? x === 0 : z === 0, fim = lado < 2 ? x + a === nx : z + b === nz, porta = F[0].indexOf('M') + F[1].indexOf('M') < 0 ? F[0].indexOf('.') : F.find(l => l.includes('M')).indexOf('M'); return ini === fim ? sorte : porta < F[0].length / 2 === ini; };
    for (const [bx, bz, a, b] of lotes) {
      const X = X0(bx), Z = Z0(bz), w = IX + (a - 1) * BX, h = IZ + (b - 1) * BZ, f = a + b > 2 ? enormes() : portes.pop() ? pequenas() : grandes(), F = FORMATOS[f], lu = F[0].length, lv = F.length, lado = ladoDe(bx, bz, a, b), deitada = lado > 1, vira = viraDe(F, lado, bx, bz, a, b, rnd() < .5), sobra = (deitada ? h : w) - lu, u0 = int(1, Math.max(1, sobra - 1));   // de cada lado sobram pelo menos 2 quadros de mata
      // a boca da clareira: 0 cima, 1 baixo, 2 esquerda, 3 direita. u anda ao longo da rua, v para dentro
      const onde = (u, v) => { const q = u0 + (vira ? lu - 1 - u : u); return lado === 0 ? [X + q, Z + v] : lado === 1 ? [X + q, Z + h - 1 - v] : lado === 2 ? [X + v, Z + q] : [X + w - 1 - v, Z + q]; };
      const c = { id: clareiras.length, forma: f, porte: porteDe(f), lado, muro: null, vagas: [], area: 0 }, chaoC = [], muro = [], boca = []; for (let v = 0; v < lv; v++) for (let u = 0; u < lu; u++) { const k = F[v][u]; if (k === '#') continue; const [i, j] = onde(u, v); t[j * W + i] = CLAREIRA; chaoC.push([i, j]); if (k === 'M') muro.push([i, j]); if (!v) boca.push([i, j]); }
      for (const [i, j] of chaoC) guarda(i - 2, j - 2, 5, 5); c.muro = [Math.min(...muro.map(q => q[0])), Math.min(...muro.map(q => q[1]))]; const meio = l => [(l.reduce((s, q) => s + q[0], 0) / l.length + .5) * L, (l.reduce((s, q) => s + q[1], 0) / l.length + .5) * L], [px, pz] = meio(boca), [dx, dz] = [[0, -1], [0, 1], [-1, 0], [1, 0]][lado]; c.porta = [px + dx * 2 * L, pz + dz * 2 * L]; bocas.push([lado, boca]);
      // lá dentro: o chão que o Troll só alcança passando pela Muralha
      const eh = (i, j) => t[j * W + i] === CLAREIRA && !(i >= c.muro[0] && j >= c.muro[1] && i < c.muro[0] + 2 && j < c.muro[1] + 2), dois = (i, j) => eh(i, j) && eh(i - 1, j) && eh(i, j - 1) && eh(i - 1, j - 1), [mi, mj] = [c.muro[0] + 1 - dx * 2, c.muro[1] + 1 - dz * 2], fila = [[mi, mj]], visto = new Set([mj * W + mi]);
      while (fila.length) { const [i, j] = fila.pop(); for (const [q, r] of [[i, j], [i - 1, j], [i, j - 1], [i - 1, j - 1]]) de[r * W + q] = c.id + 1; for (const [q, r] of [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]) if (!visto.has(r * W + q) && dois(q, r)) { visto.add(r * W + q); fila.push([q, r]); } }
      const sala = chaoC.filter(([i, j]) => de[j * W + i]); c.area = sala.length; [c.x, c.z] = meio(sala); c.dentro = [mi * L, mj * L]; c.frente = [mi, mj]; c.boca = boca; const conta = () => { const q = [[mi, mj]], v = new Set([mj * W + mi]), chega = new Set(); while (q.length) { const [i, j] = q.pop(); for (const [a, b] of [[i, j], [i - 1, j], [i, j - 1], [i - 1, j - 1]]) chega.add(b * W + a); for (const [a, b] of [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]) if (!v.has(b * W + a) && dois(a, b)) { v.add(b * W + a); q.push([a, b]); } } return chega.size; };
      // base num andar mais alto: a Muralha fica na altura da rua e a rampa começa PLANO quadros atrás dela, para caber torre ali
      c.sobe = rnd2() < .6 ? rnd2() < .35 ? 4 : 3.3 : 0; vagas(c, sala); if (c.sobe && ([2, 3].some(n => !c.vagas.some(v => v[2] === n)) || c.vagas.length < 12)) { c.sobe = 0; c.vagas = []; vagas(c, sala); } plantar(c, sala, conta); clareiras.push(c);
    }
    // ruas sem saída e becos: some com trechos em que ninguém mora, sem ilhar nada e sem obrigar o Troll a uma volta de mais de um quarteirão
    // as pontas, que iriam até a beira do mapa, param na última porta; sem porta, somem
    for (let n = 1; n < Math.max(nx, nz); n++) for (const deitado of [true, false]) { if (n >= (deitado ? nz : nx)) continue; const z = O + n * (deitado ? BZ : BX), T = deitado ? W : H, um = O + (deitado ? BX : BZ), dois = O + (deitado ? (nx - 1) * BX : (nz - 1) * BZ) + RUA, portas = clareiras.filter(c => c.lado < 2 === deitado).map(c => [Math.floor(c.porta[deitado ? 1 : 0] / L), Math.floor(c.porta[deitado ? 0 : 1] / L)]).filter(([r]) => r >= z - 1 && r <= z + RUA).map(p => p[1]), de0 = Math.min(um, ...portas.map(p => p - 3)), ate = Math.max(dois, ...portas.map(p => p + 4)); 
      for (let q = 0; q < T; q++) if (q < de0 || q >= ate) for (let r = z; r < z + RUA; r++) { const k = deitado ? r * W + q : q * W + r; if (t[k] === ESTRADA) t[k] = MATA; } }
    { const trechos = []; for (let j = 1; j < nz; j++) for (let x = 1; x < nx - 1; x++) trechos.push([O + RUA + x * BX, O + j * BZ, IX, RUA, x, j, x + 1, j]); for (let i = 1; i < nx; i++) for (let z = 1; z < nz - 1; z++) trechos.push([O + i * BX, O + RUA + z * BZ, RUA, IZ, i, z, i, z + 1]); mistura(trechos); let tira = Math.round(trechos.length * .22); const TX = X0(mx), TZ = Z0(mz), cruz = []; for (let j = 1; j < nz; j++) for (let i = 1; i < nx; i++) cruz.push([O + i * BX + 1, O + j * BZ + 1]);
      const inteiro = () => { const q = [cruz[0]], v = new Set([cruz[0][1] * W + cruz[0][0]]); while (q.length) { const [i, j] = q.pop(); for (const [a, b] of [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]) if (t[b * W + a] === ESTRADA && !v.has(b * W + a)) { v.add(b * W + a); q.push([a, b]); } } return cruz.every(([i, j]) => v.has(j * W + i)); };
      // quantos quarteirões se anda, pelas ruas que restam, de uma ponta à outra de cada trecho fechado
      const aberto = ([x, z]) => t[(z + 1) * W + x + 1] === ESTRADA, voltas = () => { const ruas = trechos.filter(aberto); return trechos.map(q => { if (aberto(q)) return 1; const d = { [q[4] + ',' + q[5]]: 0 }, l = [[q[4], q[5]]], alvo = q[6] + ',' + q[7]; for (let k = 0; k < l.length && d[alvo] === undefined; k++) { const [a, b] = l[k]; for (const r of ruas) { const p = r[4] === a && r[5] === b ? [r[6], r[7]] : r[6] === a && r[7] === b ? [r[4], r[5]] : null; if (p && d[p + ''] === undefined) { d[p + ''] = d[a + ',' + b] + 1; l.push(p); } } } return d[alvo] === undefined ? 99 : d[alvo]; }); }, base = voltas();
      for (const [x, z, w, h] of trechos) { if (!tira) break; if (t[(z + 1) * W + x + 1] !== ESTRADA || x + w >= TX && x <= TX + IX && z + h >= TZ && z <= TZ + IZ) continue; if (clareiras.some(c => { const i = Math.floor(c.porta[0] / L), j = Math.floor(c.porta[1] / L); return i >= x - 1 && j >= z - 1 && i <= x + w && j <= z + h; })) continue; enche(x, z, w, h, MATA); if (inteiro() && voltas().every((v, i) => v <= Math.max(3, base[i]))) tira--; else enche(x, z, w, h, ESTRADA); } }
    // beira da mata irregular, sem encostar em clareira
    for (let v = 0; v < 3; v++) { const antes = t.slice(); for (let j = 2; j < H - 2; j++) for (let i = 2; i < W - 2; i++) { const q = j * W + i; if (antes[q] !== MATA || protege[q]) continue; if ((antes[q - 1] === ESTRADA || antes[q + 1] === ESTRADA || antes[q - W] === ESTRADA || antes[q + W] === ESTRADA) && rnd() < .32) t[q] = ESTRADA; } }
    // umas poucas ficam do lado de fora, na beira da rua e longe das cercas: ali o Troll chega no wisp sem abrir nada
    { const l = []; for (let j = 2; j < H - 2; j++) for (let i = 2; i < W - 2; i++) { const q = j * W + i; if (t[q] !== MATA || ![q - 1, q + 1, q - W, q + W].some(k => t[k] === ESTRADA)) continue; let bom = true; for (let b = -4; b <= 4 && bom; b++) for (let a = -4; a <= 4; a++) { const k = i + a >= 0 && j + b >= 0 && i + a < W && j + b < H ? t[(j + b) * W + i + a] : MATA; if (k === CLAREIRA || k === TOCA || k === ARVORE) { bom = false; break; } } if (bom) l.push([i, j]); }
      for (const c of clareiras) for (let n = 0; n < FORA; n++) { let m = null, md = 1e9; for (const [i, j] of l) { const d = ((i + .5) * L - c.x) * ((i + .5) * L - c.x) + ((j + .5) * L - c.z) * ((j + .5) * L - c.z); if (d < md && !arvores.some(a => a.base < 0 && Math.abs(a.i - i) + Math.abs(a.j - j) < 5)) { md = d; m = [i, j]; } } if (m && md < 30 * 30) { t[m[1] * W + m[0]] = ARVORE; arvores.push({ i: m[0], j: m[1], base: -1 }); } } }
    /* a fileira de mata que encosta em cada base também é de colher, árvore sim, árvore não; na base com poucas, a fileira inteira.
       Só onde ainda sobram dois quadros de mata atrás: árvore de colher não barra o golpe nem a vista, e a base continua fechada */
    for (const c of clareiras) { const meu = c.id + 1, borda = []; let n = arvores.filter(a => a.base === c.id).length;
      for (let j = 3; j < H - 3; j++) for (let i = 3; i < W - 3; i++) { const q = j * W + i; if (t[q] !== MATA || ![q - 1, q + 1, q - W, q + W].some(k => t[k] === CLAREIRA && de[k] === meu)) continue; let grossa = true; for (let b = -2; b <= 2 && grossa; b++) for (let a = -2; a <= 2; a++) { const k = q + b * W + a; if (t[k] !== MATA && de[k] !== meu) { grossa = false; break; } } if (grossa) borda.push([i, j]); }
      for (const cheia of [false, true]) for (const [i, j] of borda) { const q = j * W + i; if (cheia && n >= FILEIRA || t[q] !== MATA || !cheia && [q - 1, q + 1, q - W, q + W].some(k => t[k] === ARVORE)) continue; t[q] = ARVORE; de[q] = meu; arvores.push({ i, j, base: c.id }); n++; } }
    /* relevo: a altura de cada canto de quadro. Cada cruzamento tem um andar e as ruas ligam um ao outro em ladeira, longe das bocas; a mata cobre os barrancos */
    function subida(c, i, j) { const [a, b] = c.muro, fundo = [j - b - 2, b - j, i - a - 2, a - i][c.lado], lado = Math.abs(c.lado < 2 ? i - a - 1 : j - b - 1) - 4, p = Math.max(0, fundo - PLANO), q = Math.max(0, lado); return c.sobe * suave(Math.sqrt(p * p + q * q) / SOBE); }
    function torta(c, i, j) { const l = [subida(c, i, j), subida(c, i + 1, j), subida(c, i, j + 1), subida(c, i + 1, j + 1)]; return Math.max(...l) - Math.min(...l) > .05; }
    /* árvores de colher: encostadas na cerca, por dentro, sem tirar do Troll nenhum pedaço de chão nem fechar o caminho entre as vagas.
       Primeiro nos cantos que nenhuma construção usa, espalhadas; se faltar, uma ao lado da outra; por fim, no lugar de uma vaga de 2x2. conta: quanto chão o Troll alcança */
    function plantar(c, sala, conta) {
      let falta = COLHER[c.porte], chao = conta(); const minhas = [], l = sala.map(([i, j]) => [i, j, rnd3()]).sort((a, b) => a[2] - b[2]), vagaEm = (i, j) => c.vagas.find(([a, b, n]) => i >= a && j >= b && i < a + n && j < b + n);
      const ligado = () => { const [fi, fj] = c.frente, livre = (i, j) => (t[j * W + i] === CLAREIRA && de[j * W + i] === c.id + 1) && !vagaEm(i, j), q = [[fi, fj]], v = new Set([fj * W + fi]); while (q.length) { const [i, j] = q.pop(); for (const [a, b] of [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]) if (!v.has(b * W + a) && livre(a, b)) { v.add(b * W + a); q.push([a, b]); } } return sala.every(([i, j]) => !livre(i, j) || v.has(j * W + i)); };
      for (const passo of [0, 1, 2]) for (const [i, j] of l) { if (falta <= [0, .2, .35][passo] * COLHER[c.porte]) break; const q = j * W + i, v = vagaEm(i, j); if (t[q] !== CLAREIRA || (passo > 1 ? !v || v[2] !== 2 || c.vagas.filter(w => w[2] === 2).length < 5 : v) || Math.abs(i - c.muro[0] - .5) < 4 && Math.abs(j - c.muro[1] - .5) < 4 || ![q - 1, q + 1, q - W, q + W].some(k => t[k] === MATA) || minhas.some(([a, b]) => Math.abs(a - i) + Math.abs(b - j) < (passo ? 1 : 3))) continue;
        t[q] = ARVORE; if (v) c.vagas.splice(c.vagas.indexOf(v), 1); if (conta() !== chao - 1 || !ligado()) { t[q] = CLAREIRA; if (v) c.vagas.push(v); continue; } chao--; falta--; minhas.push([i, j]); arvores.push({ i, j, base: c.id }); }
      const longe = ([i, j, n]) => { const x = i + n / 2 - c.muro[0] - 1, z = j + n / 2 - c.muro[1] - 1; return x * x + z * z; }; c.vagas.sort((a, b) => longe(a) - longe(b) || a[0] - b[0] || a[1] - b[1]);
    }
    /* o plano que o computador segue: lugares de 3x3, 2x2 e 1x1 que nunca se fecham uns aos outros */
    function vagas(c, sala) {
      const livre = new Set(sala.map(([i, j]) => j * W + i)), [fi, fj] = c.frente, ini = fj * W + fi; for (let b = -1; b < 1; b++) for (let a = -1; a < 1; a++) livre.add((fj + b) * W + fi + a); const longe = (i, j, n) => { const x = i + n / 2 - c.muro[0] - 1, z = j + n / 2 - c.muro[1] - 1; return x * x + z * z; };
      const ligado = () => { const q = [ini], v = new Set(q); while (q.length) { const k = q.pop(); for (const m of [k + 1, k - 1, k + W, k - W]) if (livre.has(m) && !v.has(m)) { v.add(m); q.push(m); } } return v.size === livre.size; };
      const tenta = (n, quer, sinal) => { const l = sala.map(([i, j]) => [i, j, longe(i, j, n)]).sort((a, b) => (a[2] - b[2]) * sinal || a[0] - b[0] || a[1] - b[1]); for (const [i, j] of l) { if (!quer) return; const cel = []; for (let b = 0; b < n; b++) for (let a = 0; a < n; a++) cel.push((j + b) * W + i + a); if (cel.some(k => !livre.has(k) || torta(c, k % W, Math.floor(k / W))) || cel.some(k => { const a = k % W - fi, b = Math.floor(k / W) - fj; return a >= -1 && a < 1 && b >= -1 && b < 1; })) continue; for (const k of cel) livre.delete(k); if (ligado()) { c.vagas.push([i, j, n]); quer--; } else for (const k of cel) livre.add(k); } };
      tenta(2, 2, 1); tenta(3, 2, -1); tenta(2, 40, 1); tenta(1, 2, -1); c.vagas.sort((a, b) => longe(...a) - longe(...b) || a[0] - b[0] || a[1] - b[1]);
    }
    const X = X0(mx), Z = Z0(mz), V = W + 1, alto = new Float32Array(V * (H + 1)), preso = new Uint8Array(V * (H + 1));
    { const NX = nx + 1, no = (a, b) => b * NX + a, grupo = lista(NX * (nz + 1), i => i), raiz = q => { while (grupo[q] !== q) q = grupo[q]; return q; }, ladeira = {};
      // onde cabe a ladeira de cada trecho de rua; sem lugar para ela, os dois cruzamentos ficam no mesmo andar
      const trecho = (deitado, a, b) => { const x = O + a * BX + (deitado ? RUA : 0), z = O + b * BZ + (deitado ? 0 : RUA), n = deitado ? IX : IZ; if (deitado ? a === 0 || a === nx - 1 : b === 0 || b === nz - 1) { grupo[raiz(no(a, b))] = raiz(deitado ? no(a + 1, b) : no(a, b + 1)); return; }   // as pontas são planas
        if (t[(z + (deitado ? 1 : 5)) * W + x + (deitado ? 5 : 1)] !== ESTRADA) return; const ini = deitado ? x : z, junto = clareiras.filter(c => c.lado < 2 === deitado && c.boca.some(([i, j]) => deitado ? j >= z - 1 && j <= z + RUA : i >= x - 1 && i <= x + RUA)).map(c => c.boca.map(q => q[deitado ? 0 : 1] - ini)).map(l => [Math.min(...l), Math.max(...l) + 1]);
        const ok = []; for (let o = 3; o + RAMPA <= n - 3; o++) if (junto.every(([p, q]) => o + RAMPA <= p || o >= q)) ok.push(o); const A = no(a, b), B = deitado ? A + 1 : A + NX, daToca = deitado ? a === mx && (b === mz || b === mz + 1) : b === mz && (a === mx || a === mx + 1); if (!ok.length || daToca) grupo[raiz(A)] = raiz(B); else ladeira[(deitado ? 'h' : 'v') + A] = ini + ok[Math.floor(rnd2() * ok.length)]; };
      for (let b = 0; b <= nz; b++) for (let a = 0; a <= nx; a++) { if (a < nx) trecho(true, a, b); if (b < nz) trecho(false, a, b); }
      const andar = {}, casa0 = raiz(no(mx, mz)), nivelDe = (a, b) => { const g = raiz(no(a, b)); return andar[g] ??= g === casa0 ? 0 : [0, 1, 1, 2, 2][Math.floor(rnd2() * 5)] * ANDAR; }; for (let b = 0; b <= nz; b++) for (let a = 0; a <= nx; a++) nivelDe(a, b);
      const rua = (i, j) => { const a = Math.min(nx, Math.max(0, Math.floor((i - O + 3) / BX))), b = Math.min(nz, Math.max(0, Math.floor((j - O + 3) / BZ))), fora = (v, q) => Math.max(0, O + v - q, q - O - v - RUA), dx = Math.min(fora(a * BX, i), a < nx ? fora(a * BX + BX, i) : 99), dz = Math.min(fora(b * BZ, j), b < nz ? fora(b * BZ + BZ, j) : 99);
        if (dz <= dx) { const B = b < nz && fora(b * BZ + BZ, j) < fora(b * BZ, j) ? b + 1 : b, r = ladeira['h' + no(a, B)]; if (a >= nx || i <= O + a * BX + RUA) return nivelDe(a, B); return r === undefined ? nivelDe(i < O + a * BX + RUA + IX / 2 ? a : a + 1, B) : nivelDe(a, B) + (nivelDe(a + 1, B) - nivelDe(a, B)) * suave((i - r) / RAMPA); }
        const A = a < nx && fora(a * BX + BX, i) < fora(a * BX, i) ? a + 1 : a, r = ladeira['v' + no(A, b)]; if (b >= nz || j <= O + b * BZ + RUA) return nivelDe(A, b); return r === undefined ? nivelDe(A, j < O + b * BZ + RUA + IZ / 2 ? b : b + 1) : nivelDe(A, b) + (nivelDe(A, b + 1) - nivelDe(A, b)) * suave((j - r) / RAMPA); };
      const poe = (i, j, f) => { for (const [a, b] of [[i, j], [i + 1, j], [i, j + 1], [i + 1, j + 1]]) { const q = b * V + a; if (preso[q]) continue; alto[q] = f(a, b); preso[q] = 1; } };
      for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) if (t[j * W + i] === ESTRADA) poe(i, j, rua); for (let j = Z; j < Z + IZ; j++) for (let i = X; i < X + IX; i++) poe(i, j, () => 0);
      for (const c of clareiras) { const [i, j] = c.boca[0]; c.y = rua(i, j); } const deQuem = new Int16Array(W * H).fill(-1), fila = []; for (const c of clareiras) for (const [i, j] of [...c.boca, c.muro, c.frente]) { deQuem[j * W + i] = c.id; fila.push([i, j]); }
      while (fila.length) { const [i, j] = fila.pop(), c = deQuem[j * W + i]; for (const [a, b] of [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]) if ((t[b * W + a] === CLAREIRA || t[b * W + a] === ARVORE && de[b * W + a]) && deQuem[b * W + a] < 0) { deQuem[b * W + a] = c; fila.push([a, b]); } } for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) if (deQuem[j * W + i] >= 0) { const c = clareiras[deQuem[j * W + i]]; poe(i, j, (a, b) => c.y + subida(c, a, b)); }
      // a mata liga uma altura à outra e faz morrinhos onde ninguém passa
      for (let q = 0; q < alto.length; q++) if (!preso[q]) alto[q] = ANDAR * .7; for (let v = 0; v < 70; v++) for (let j = 0; j <= H; j++) for (let i = 0; i <= W; i++) { const q = j * V + i; if (preso[q]) continue; alto[q] = (alto[j * V + Math.max(0, i - 1)] + alto[j * V + Math.min(W, i + 1)] + alto[Math.max(0, j - 1) * V + i] + alto[Math.min(H, j + 1) * V + i]) / 4 + .045; } }
    const cota = new Float32Array(W * H), torto = new Uint8Array(W * H); for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const q = j * V + i, a = alto[q], b = alto[q + 1], c = alto[q + V], d = alto[q + V + 1]; cota[j * W + i] = (a + b + c + d) / 4; torto[j * W + i] = Math.max(a, b, c, d) - Math.min(a, b, c, d) > .05 ? 1 : 0; }
    // altura do chão em qualquer ponto
    const altura = (x, z) => { const u = Math.max(0, Math.min(W - .001, x / L)), v = Math.max(0, Math.min(H - .001, z / L)), i = Math.floor(u), j = Math.floor(v), a = u - i, b = v - j, q = j * V + i; return (alto[q] * (1 - a) + alto[q + 1] * a) * (1 - b) + (alto[q + V] * (1 - a) + alto[q + V + 1] * a) * b; };
    return prontos[nome] = { nome, D, W, H, t, de, alto, cota, torto, altura, clareiras, arvores, toca: { x: (X + IX / 2) * L, z: (Z + IZ / 2) * L, r: 12.5, X, Z, IX, IZ, casas }, LX: W * L, LZ: H * L };
  }

  /* jogadores: pessoas na sala, em ordem. lado: 'elfo', 'troll' ou nada (sorteia). elfos e trolls: quantos de cada na partida
     bots: o computador completa as vagas; sem isso elas ficam vazias, e só o lado sem ninguém ganha um computador */
  function novo({ mapa = 'clareira', elfos = 3, trolls = 1, dif = 1, semente = Math.floor(Date.now() % 1e9), jogadores = [], lado = 'elfo', humano = true, bots = true } = {}) {
    if (!Object.hasOwn(MAPAS, mapa)) mapa = 'clareira'; const M = montarMapa(mapa), { W, H, t: chao } = M; trolls = trolls === 2 ? 2 : 1; elfos = Math.max(1, Math.min(M.D.elfos, Math.floor(elfos) || 1)); let s = semente >>> 0 || 1;
    const rnd = () => { s = s + 0x6D2B79F5 | 0; let q = Math.imul(s ^ s >>> 15, 1 | s); q = q + Math.imul(q ^ q >>> 7, 61 | q) ^ q; return ((q ^ q >>> 14) >>> 0) / 4294967296; }, mistura = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    const J = { t: 0, passos: 0, mapa, M, dif, semente, js: [], obras: [], voo: [], ev: [], fim: null, manha: M.D.manha, preco: MADEIRA.base, versao: 1, rnd }; let ids = 1;
    const dono = new Array(W * H).fill(null), dentro = (i, j) => i >= 0 && j >= 0 && i < W && j < H, quadro = v => Math.floor(v / L);
    const solo = (i, j) => dentro(i, j) && chao[j * W + i] !== MATA && chao[j * W + i] !== ARVORE, livre1 = (i, j) => solo(i, j) && !dono[j * W + i], livre3 = (i, j) => solo(i, j) && (!dono[j * W + i] || dono[j * W + i].k === 'muro'), livre2 = (i, j) => livre1(i, j) && livre1(i - 1, j) && livre1(i, j - 1) && livre1(i - 1, j - 1);   // 2: centro no canto (i, j)
    const passa = { 1: livre1, 2: livre2, 3: livre3 };   // 1: um quadro livre. 2: Troll e Hiena, que não cabem em vão de 1 quadro. 3: Elfo, para quem a Muralha é um portão
    J.passa = (tam, i, j) => passa[tam](i, j);

    /* ---- quem joga de quê ---- */
    const quem = (jogadores.length ? jogadores : humano ? [{ nome: 'Você', lado }] : []).map(q => ({ ...q, humano: true })), T = [], E = [], resto = [];
    for (const q of quem) (q.lado === 'troll' && T.length < trolls ? T : q.lado === 'elfo' && E.length < elfos ? E : resto).push(q); for (const q of mistura(resto)) (T.length < trolls && (E.length >= elfos || rnd() < trolls / (trolls + elfos)) ? T : E.length < elfos ? E : T).push(q);
    const nomes = mistura(NOMES.slice()), nomesT = mistura(NOMES_T.slice()); while (T.length < (bots ? trolls : 1)) T.push({ nome: nomesT.pop() }); while (E.length < (bots ? elfos : 1)) E.push({ nome: nomes.pop() });
    // a ordem dos jogadores é a da sala: as pessoas primeiro
    const vaga = q => T.includes(q) ? T.indexOf(q) : E.indexOf(q);
    for (const q of [...quem.filter(q => T.includes(q) || E.includes(q)), ...T.filter(q => !q.humano), ...E.filter(q => !q.humano)]) {
      const troll = T.includes(q), v = vaga(q), p = { i: J.js.length, caiu: -99, nome: q.nome, lado: troll ? 'troll' : 'elfo', papel: troll ? 'troll' : 'elfo', cor: troll ? COR_TROLL[v] : CORES[v], humano: !!q.humano, bot: false, ouro: troll ? INICIO.troll : INICIO.ouro, madeira: 0, itens: { lamina: 0, luva: 0, amuleto: 0, colar: 0, escudo: 0, botas: 0 }, vidas: troll ? TROLL.vidas : 1, renda: 0, rendaM: 0, ganho: 0, abates: 0, obras: [], wisps: [], u: null, morreu: 0, escolher: 0, ia: { pensa: 1 + rnd(), base: null, alvo: null, visto: {}, medo: -99, ronda: [], sem: {}, brio: .1 + rnd() * .22, perda: 0, hp: 0, viu: 0, luta: -99, muro: null } };
      J.js.push(p);
    }
    const elfosDe = () => J.js.filter(p => p.lado === 'elfo'), trollsDe = () => J.js.filter(p => p.lado === 'troll'), nE = E.length, nT = T.length; J.forca = forcaDe(mapa, nE / nT) * (nT > 1 ? MAPAS[mapa].dupla || DUPLA : 1);
    J.meu = J.js.findIndex(p => p.humano); if (J.meu < 0) J.meu = 0;
    // a dificuldade mexe só com o computador do outro lado: o aliado joga sempre no normal. Sem ninguém jogando, ela vale para o Troll
    // o Elfo adversário pensa no ritmo de uma pessoa, que é contra quem a força do Troll foi acertada
    const contra = p => { const g = J.js.filter(q => q.humano), lado = q => q.eraElfo ? 'elfo' : q.lado; return !(p.humano && !p.bot) && (g.length ? !g.some(q => lado(q) === lado(p)) : p.lado === 'troll'); }, folga = p => contra(p) ? [.7, 1, 1.8, 2.75][dif] : 1;
    // o ouro do Troll por golpe cai com o tempo: sem isso, quem abre uma base cedo vira bola de neve
    // a vida do Troll quase não cresce com o mapa: cada base enfrenta ele sozinha. O que cresce é o ouro
    const vigor = J.forca > 1 ? 1 + (J.forca - 1) * .12 : J.forca;
    const rende = () => { const f = J.t < 300 ? 1 : J.t > 720 ? .2 : 1 - .8 * (J.t - 300) / 420; return J.forca > 1 ? 1 + (J.forca - 1) * f : J.forca; };
    // o Troll também ganha ouro sozinho: pouco no começo, e a cada 2 minutos soma mais um tanto igual
    J.ouroSozinho = p => p.papel === 'troll' && J.t >= TROLL.solta && vivo(p) ? TROLL.ouro * (1 + J.t / 120) * J.forca : 0;
    const eT = p => p.papel === 'troll';

    /* ---- corpo ---- */
    function corpo(p, x, z) { const u = { id: ids++, p, k: p.papel, x, z, px: x, pz: z, dx: 0, dz: 1, tam: p.lado === 'troll' ? 2 : p.papel === 'elfo' ? 3 : 1, voa: p.papel === 'fada', vida: 1, hp: 1, cd: 0, golpe: 0, preso: 0, lento: 0, lentoV: 0, mudo: 0, some: 0, veneno: 0, racha: 0, corre: 0, furia: 0, canal: 0, cds: {}, ordem: null, rota: null, versao: 0, nov: 0, alvo: null, anda: 0, ult: -99, morto: 0, conserta: null }; p.u = u; contas(p, true); return u; }
    function contas(p, cheio) {
      const u = p.u, I = p.itens, v = k => ITENS[k].v(I[k]);
      if (p.papel === 'troll') { p.st = { vida: TROLL.vida * vigor + v('amuleto'), dano: (TROLL.dano + v('lamina')) * TROLL.golpe, cad: 1 + v('luva'), regen: TROLL.regen + v('colar'), arm: v('escudo'), vel: TROLL.vel * (1 + v('botas')) }; }
      else if (p.papel === 'hiena') { const m = chefe(), q = m ? m.st : { vida: 500, dano: 5, cad: 1, regen: 1, arm: 0 }; p.st = { vida: q.vida * HIENA.vida + 50, dano: q.dano * HIENA.dano + 1.5, cad: q.cad, regen: q.regen * HIENA.regen + .7, arm: q.arm * HIENA.arm, vel: HIENA.vel }; }
      else p.st = { vida: ENT.vida, dano: 0, cad: 1, regen: ENT.regen, arm: 0, vel: p.papel === 'fada' ? FADA.vel : ENT.vel };
      if (u) { const f = cheio ? 1 : u.hp / u.vida, a = p.st.vida - u.vida; u.vida = p.st.vida; u.hp = cheio ? u.vida : Math.min(u.vida, a > 0 ? u.hp + a : u.vida * f); }
      p.renda = 0; p.rendaM = 0; if (p.papel === 'elfo') { for (const b of p.obras) if (!b.obra) p.renda += nivel(b).ganha || 0; for (const w of p.wisps) if (w.colhe) p.rendaM += WISPS[w.nv - 1].colhe; }
    }
    const chefe = () => trollsDe().find(p => p.papel === 'troll'), nivel = b => b.k !== 'wisp' && OBRAS[b.k].nv[b.nv - 1] || VAZIA, danoDe = b => { let f = 0; for (const q of b.p.obras) if (q.k === 'lab' && !q.obra) f = nivel(q).torres; return nivel(b).dano * TIPOS[b.tp].dano * (1 + f); }, vivo = p => p.u && !p.u.morto;
    const d2 = (a, b) => { const x = a.x - b.x, z = a.z - b.z; return x * x + z * z; }, perto = (a, b, r) => d2(a, b) < r * r;
    // da borda da construção, que ocupa n x n quadros
    const meio = (k, i, j) => { const n = OBRAS[k].tam; return { x: (i + n / 2) * L, z: (j + n / 2) * L, n }; }, beira = (u, b) => { const h = b.n * L / 2, x = Math.max(0, Math.abs(u.x - b.x) - h), z = Math.max(0, Math.abs(u.z - b.z) - h); return x * x + z * z; };
    { let i = 0; for (const p of J.js) { const troll = eT(p), v = troll ? T.findIndex(q => q.nome === p.nome) : i++, lado = v % 4, x = M.toca.x + (troll ? v * 4 - (nT - 1) * 2 : (lado === 0 ? 1 : lado === 1 ? -1 : 0) * (M.toca.IX / 2 + 2) * L + (lado > 1 ? (v % 3 - 1) * L : 0)), z = M.toca.z + (troll ? 0 : (lado === 2 ? 1 : lado === 3 ? -1 : 0) * (M.toca.IZ / 2 + 2) * L + (lado < 2 ? (v % 3 - 1) * L : 0)); corpo(p, x, z); if (troll) p.u.preso = TROLL.solta; } }

    /* ---- enxergar: raio, mata no meio e altura. De baixo não se vê o que está num andar de cima ---- */
    const cota = M.cota;
    function limpo(ax, az, bx, bz) { let i = quadro(ax), j = quadro(az); const m = quadro(bx), n = quadro(bz); if (!dentro(i, j) || !dentro(m, n)) return false; const fim = n * W + m, teto = cota[j * W + i] + DEGRAU; if (chao[fim] !== MATA && cota[fim] > teto) return false; const di = Math.abs(m - i), dj = Math.abs(n - j), si = i < m ? 1 : -1, sj = j < n ? 1 : -1; let e = di - dj; while (i !== m || j !== n) { const q = 2 * e; if (q > -dj) { e -= dj; i += si; } if (q < di) { e += di; j += sj; } if (i === m && j === n) return true; if (chao[j * W + i] === MATA || cota[j * W + i] > teto) return false; } return true; }
    const alcanceDe = u => u.k === 'troll' ? TROLL.ve : u.k === 'elfo' ? ENT.ve : u.k === 'hiena' ? HIENA.ve : FADA.ve, enxerga = (u, a) => { const r = alcanceDe(u); if (!perto(u, a, r)) return false; if (u.voa) return true;
      if (u.p.lado === 'troll' && !perto(u, a, VE_BASE)) { const q = quadro(a.z) * W + quadro(a.x); if ((chao[q] === CLAREIRA || M.de[q]) && !M.de[quadro(u.z) * W + quadro(u.x)]) return false; } return limpo(u.x, u.z, a.x, a.z); };   // o Troll só descobre uma base passando na frente dela
    J.limpo = limpo; J.alcanceDe = alcanceDe; J.enxerga = enxerga;
    const olhoDe = b => b.k === 'torre' && !b.obra ? alcDe(b.nv, b.tp) : VE_OBRA; J.olhoDe = olhoDe;   // a torre enxerga até onde atira
    // depois que o Troll é solto, o Elfo sem a Casa de pé fica à mostra, onde estiver. Quem perdeu uma pronta (p.caiu: quando) tem TROLL.casa segundos para pôr outra
    const semCasa = p => p.papel === 'elfo' && vivo(p) && !J.fim && !p.obras.some(b => b.k === 'casa' && !b.obra), mostraEm = p => Math.max(TROLL.solta, p.caiu + TROLL.casa);
    const exposto = J.exposto = p => semCasa(p) && J.t >= mostraEm(p);
    J.prazoCasa = p => semCasa(p) && p.caiu > 0 ? Math.max(0, mostraEm(p) - J.t) : 0;   // quanto falta para quem perdeu a Casa aparecer
    // o lado vê este corpo ou construção agora?
    J.ve = (lado, a) => {
      if (a.p.lado === lado) return true; if (a.k === 'fada' || lado === 'troll' && a.k === 'elfo' && exposto(a.p)) return true; const some = a.some > 0;
      for (const p of J.js) if (p.lado === lado && vivo(p) && !some && enxerga(p.u, a)) return true;
      if (lado === 'troll') return false;
      for (const b of J.obras) { const olho = b.k === 'visao' && !b.obra; if (olho && perto(b, a, (some ? OLHO : VE_OLHO) + nivel(b).olho)) return true; if (!some && perto(b, a, olhoDe(b)) && limpo(b.x, b.z, a.x, a.z)) return true; } return false;
    };

    /* ---- caminho: A* nos quadros, depois estica a linha ---- */
    const G = new Int32Array(W * H), DE = new Int32Array(W * H), VEZ = new Int32Array(W * H), FEITO = new Int32Array(W * H); let vez = 0;
    function reta(tam, ax, az, bx, bz) { const f = passa[tam], x = bx - ax, z = bz - az, d = Math.sqrt(x * x + z * z), n = Math.max(1, Math.ceil(d / .5)); for (let k = 0; k <= n; k++) { const px = ax + x * k / n, pz = az + z * k / n; if (tam !== 2) { const q = .34; if (!f(quadro(px - q), quadro(pz - q)) || !f(quadro(px + q), quadro(pz - q)) || !f(quadro(px - q), quadro(pz + q)) || !f(quadro(px + q), quadro(pz + q))) return false; } else { const q = 1.2, a = quadro(px - q), b = quadro(px + q), c = quadro(pz - q), e = quadro(pz + q); for (let j = c; j <= e; j++) for (let i = a; i <= b; i++) if (!livre1(i, j)) return false; } } return true; }
    const no = (tam, v) => tam !== 2 ? quadro(v) : Math.round(v / L), pos = (tam, i) => tam !== 2 ? (i + .5) * L : i * L;
    function achaLivre(tam, x, z, raio = 9) { const f = passa[tam], i = no(tam, x), j = no(tam, z); if (f(i, j)) return [i, j]; let m = null, md = 1e9; for (let b = j - raio; b <= j + raio; b++) for (let a = i - raio; a <= i + raio; a++) if (f(a, b)) { const d = (pos(tam, a) - x) * (pos(tam, a) - x) + (pos(tam, b) - z) * (pos(tam, b) - z); if (d < md) { md = d; m = [a, b]; } } return m; }
    // caminho do Troll como se as construções desse para atravessar (com custo): diz qual é a primeira no meio do caminho
    const semObra = (i, j) => { for (let b = -1; b < 1; b++) for (let a = -1; a < 1; a++) if (!solo(i + a, j + b)) return false; return true; }, obraEm = (i, j) => dono[j * W + i] || dono[j * W + i - 1] || dono[(j - 1) * W + i] || dono[(j - 1) * W + i - 1];
    // ilhas de chão ligado, refeitas quando algo é erguido ou cai: se o alvo está noutra ilha, o caminho vai direto ao ponto alcançável mais perto dele, sem varrer o mapa todo
    const ILHA = { 1: new Int32Array(W * H), 2: new Int32Array(W * H), 3: new Int32Array(W * H) }, ilhaV = { 1: 0, 2: 0, 3: 0 }, pilha = [];
    function ilhas(tam) { const I = ILHA[tam]; if (ilhaV[tam] === J.versao) return I; ilhaV[tam] = J.versao; I.fill(0); const f = passa[tam]; let n = 0; for (let q = 0; q < W * H; q++) { if (I[q] || !f(q % W, Math.floor(q / W))) continue; n++; I[q] = n; pilha.push(q); while (pilha.length) { const k = pilha.pop(), i = k % W, j = (k - i) / W; if (!I[k + 1] && f(i + 1, j)) { I[k + 1] = n; pilha.push(k + 1); } if (!I[k - 1] && f(i - 1, j)) { I[k - 1] = n; pilha.push(k - 1); } if (!I[k + W] && f(i, j + 1)) { I[k + W] = n; pilha.push(k + W); } if (!I[k - W] && f(i, j - 1)) { I[k - W] = n; pilha.push(k - W); } } } return I; }
    const barreira = (u, X, Z) => rota(2, u.x, u.z, X, Z, true);
    function rota(tam, x, z, X, Z, fura) {   // devolve a lista de pontos; sem caminho, vai até o mais perto que dá
      const f = fura ? semObra : passa[tam], de = achaLivre(tam, x, z, 3), at = fura ? [no(2, X), no(2, Z)] : achaLivre(tam, X, Z); if (!de || !at) return []; const A = de[1] * W + de[0], hq = [], hf = []; let [ti, tj] = at, fim = A, melhor = 1e9, mesma = true; vez++;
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
    function irPara(u, x, z) { u.meta = [x, z]; u.versao = J.versao; u.nov = 1.2; if (u.voa) { u.rota = [[Math.max(2, Math.min(M.LX - 2, x)), Math.max(2, Math.min(M.LZ - 2, z))]]; return; } u.rota = rota(u.tam, u.x, u.z, x, z); }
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
    function andar(u) {
      u.px = u.x; u.pz = u.z; u.anda = 0; if (!u.rota || u.preso > 0 && u.furia <= 0) return; if (u.versao !== J.versao && u.meta && !u.voa && ((u.nov -= DT) < .9 || u.rota.length && !reta(u.tam, u.x, u.z, u.rota[0][0], u.rota[0][1]))) irPara(u, u.meta[0], u.meta[1]);   // algo mudou no mapa: refaz o caminho logo, e já, se foi erguido bem na frente
      let falta = u.p.st.vel * (1 - (u.lento > 0 ? u.lentoV : 0)) * (u.some > 0 ? 1.4 : 1) * (u.corre > 0 ? 1.7 : 1) * DT;
      while (falta > 0 && u.rota && u.rota.length) { const [x, z] = u.rota[0], a = x - u.x, b = z - u.z, d = Math.sqrt(a * a + b * b); if (d <= falta) { u.x = x; u.z = z; falta -= d; u.rota.shift(); if (d > .001) { u.dx = a / d; u.dz = b / d; } u.anda = 1; continue; } u.dx = a / d; u.dz = b / d; u.x += u.dx * falta; u.z += u.dz * falta; u.anda = 1; break; }
      if (u.rota && !u.rota.length) parar(u);
    }

    /* ---- construções ---- */
    const quantas = (p, k) => { let q = 0; for (const b of p.obras) if (b.k === k) q++; return q; }, maior = (p, k) => { let q = 0; for (const b of p.obras) if (b.k === k && !b.obra) q = Math.max(q, b.nv); return q; };
    J.maior = maior; J.nivel = nivel; J.danoDe = danoDe;
    // o que falta para este nível: [construção, nível] ou nada
    J.pede = (p, k, nv) => { const q = OBRAS[k].nv[nv - 1]; if (!q) return null; for (const r in q.pede || {}) if (maior(p, r) < q.pede[r]) return [r, q.pede[r]]; return null; };
    const paga = (p, o, m) => { if (p.ouro < o || p.madeira < m) return false; p.ouro -= o; p.madeira -= m; return true; };
    // constrói-se em qualquer chão livre do mapa, menos na mata, na toca e em ladeira
    J.chaoDeObra = (x, z) => solo(x, z) && chao[z * W + x] !== TOCA && !M.torto[z * W + x]; J.livre = livre1; J.quadroLivre = (x, z) => J.chaoDeObra(x, z) && !dono[z * W + x];
    J.cabe = (k, i, j) => { if (!Object.hasOwn(OBRAS, k) || !Number.isInteger(i) || !Number.isInteger(j)) return false; const c = meio(k, i, j); for (let b = 0; b < c.n; b++) for (let a = 0; a < c.n; a++) if (!J.quadroLivre(i + a, j + b)) return false; for (const q of J.js) if (q.lado === 'troll' && vivo(q) && beira(q.u, c) < 1.2) return false; return true; };
    // o Troll ainda passa pela boca desta clareira? A tela usa para avisar muro fora do lugar
    J.aberta = c => (() => { const r = rota(2, c.porta[0], c.porta[1], c.dentro[0], c.dentro[1]), f = r[r.length - 1]; return !!f && (f[0] - c.dentro[0]) * (f[0] - c.dentro[0]) + (f[1] - c.dentro[1]) * (f[1] - c.dentro[1]) < 9; })();
    J.tipoLivre = (p, tp) => Number.isInteger(tp) && !!TIPOS[tp] && TIPOS[tp].de === undefined && maior(p, 'salao') >= (TIPOS[tp].salao || 0);
    // a torre que vai passar para o nível RAMO precisa dizer em qual dos dois tipos vira
    J.ramos = b => b.k === 'torre' && b.nv === RAMO - 1 ? ramosDe(b.tp) : [];
    const primeiro = k => Object.hasOwn(OBRAS, k) && OBRAS[k].direto ? 0 : 1; J.vazias = p => p.obras.filter(b => !b.nv).length;
    J.podeErguer = (p, k, nv = primeiro(k), tp = 0) => (k === 'torre' ? J.tipoLivre(p, tp) : tp === 0) && p.papel === 'elfo' && vivo(p) && Object.hasOwn(OBRAS, k) && nv === primeiro(k) && (nv || J.vazias(p) < VAZIAS) && quantas(p, k) < OBRAS[k].max && (!nv || !J.pede(p, k, 1));   // a mina sem nível não pede Salão: é ela que esconde o Elfo quando o Troll sai
    function erguer(p, k, i, j, nv = primeiro(k), tp = 0) {
      if (!J.podeErguer(p, k, nv, tp) || !J.cabe(k, i, j)) return false; const n = OBRAS[k].nv[nv - 1] || VAZIA, c = meio(k, i, j); if (!paga(p, n.ouro, n.madeira)) return false;
      const b = { id: ids++, p, k, tp, i, j, n: c.n, x: c.x, z: c.z, nv, vida: n.vida, hp: n.vida * .5, obra: !nv ? .6 : k === 'muro' ? .8 : 2, cd: 0, duro: 0, ult: -99, gasto: n.ouro, tem: n.tem || 0, foco: null, quente: 0, vista: false, faro: -99, morta: false };
      p.obras.push(b); J.obras.push(b); for (let q = 0; q < b.n; q++) for (let r = 0; r < b.n; r++) dono[(j + q) * W + i + r] = b; J.versao++;
      for (const q of J.js) if (vivo(q) && q.u.tam !== 2 && !q.u.voa && !passa[q.u.tam](quadro(q.u.x), quadro(q.u.z))) { const l = achaLivre(q.u.tam, q.u.x, q.u.z); if (l) { q.u.x = pos(1, l[0]); q.u.z = pos(1, l[1]); q.u.versao = 0; } }
      J.ev.push({ t: 'constroi', p, b }); return b;
    }
    function tirar(b, ev) { if (b.morta) return; b.morta = true; b.p.obras.splice(b.p.obras.indexOf(b), 1); J.obras.splice(J.obras.indexOf(b), 1); for (let q = 0; q < b.n; q++) for (let r = 0; r < b.n; r++) dono[(b.j + q) * W + b.i + r] = null; if (b.k === 'bosque') somem(b.p.wisps); if (b.k === 'casa' && !b.obra) b.p.caiu = J.t; J.versao++; contas(b.p); J.ev.push({ t: ev, b }); }
    /* wisps: cada um fica com uma árvore de colher só para ele, na base da Árvore da Vida ou não muito longe dela */
    const ARV = new Map(M.arvores.map(a => [a.j * W + a.i, a])), bosqueDe = p => p.obras.find(b => b.k === 'bosque');
    const arvoreDe = (p, i, j) => { const a = Number.isInteger(i) && Number.isInteger(j) && dentro(i, j) && ARV.get(j * W + i), b = bosqueDe(p); if (!a || !b) return false; const x = (i + .5) * L - b.x, z = (j + .5) * L - b.z; if (x * x + z * z > WISP.longe * WISP.longe && a.base + 1 !== (M.de[quadro(b.z) * W + quadro(b.x)] || -9)) return false; return !J.js.some(q => q.wisps.some(w => w.i === i && w.j === j)); };
    // a melhor árvore livre: a mais perto da Árvore da Vida, e as de fora da base só quando acabam as de dentro
    const arvoreLivre = p => { const b = bosqueDe(p); if (!b) return null; const base = M.de[quadro(b.z) * W + quadro(b.x)] - 1; let m = null, md = 1e18; for (const a of M.arvores) { const x = (a.i + .5) * L - b.x, z = (a.j + .5) * L - b.z, d = x * x + z * z + (a.base >= 0 && a.base === base ? 0 : 1e6); if (d < md && arvoreDe(p, a.i, a.j)) { md = d; m = [a.i, a.j]; } } return m; };
    J.arvoreDe = arvoreDe;
    const somem = l => { for (const w of l.slice()) { w.morta = true; const q = w.p.wisps; q.splice(q.indexOf(w), 1); } };
    function colher(w, x, z, i, j) { w.i = i; w.j = j; w.colhe = false; w.dx = x; w.dz = z; w.x = (i + .5) * L; w.z = (j + .5) * L; const a = w.x - x, b = w.z - z; w.sai = J.t; w.chega = J.t + Math.sqrt(a * a + b * b) / WISP.vel; }
    const lugares = p => { const n = maior(p, 'casa'); return n ? OBRAS.casa.nv[n - 1].wisps : 0; };   // sobe com a Casa; se ela cai, os que já voam continuam
    J.lugaresDeWisp = p => { const b = p.obras.find(b => b.k === 'bosque'); return b && !b.obra ? lugares(p) : 0; };
    // vender um wisp devolve metade do preço e solta a árvore dele. Na conta cheia, ou sem árvore livre, o wisp melhor entra no lugar do pior, que é vendido
    function vendeWisp(p, w) { const o = WISPS[w.nv - 1].ouro, b = bosqueDe(p); p.ouro += Math.floor(o * VENDA); if (b) b.gasto = Math.max(0, b.gasto - o); somem([w]); contas(p); J.ev.push({ t: 'vendido', p, w }); return true; }
    // o próximo a sair: o pior e, entre iguais, o mais antigo
    J.wispFraco = p => p.wisps.reduce((m, w) => J.t - w.ult < 5 || m && m.nv <= w.nv ? m : w, null);
    const lotado = p => p.wisps.length >= lugares(p) ? 'cheio' : arvoreLivre(p) ? '' : 'mata';
    J.semWisp = (p, nv) => { const b = p.obras.find(b => b.k === 'bosque'); return !b || b.obra || b.nv < WISPS[nv - 1].arvore ? 'arvore' : p.wisps.some(w => w.nv < nv) ? '' : lotado(p); };
    function compraWisp(p, nv) {
      if (p.papel !== 'elfo' || !Number.isInteger(nv) || !WISPS[nv - 1] || J.semWisp(p, nv)) return false; const b = p.obras.find(b => b.k === 'bosque'), pior = lotado(p) ? p.wisps.reduce((m, w) => w.nv < m.nv ? w : m) : null, m = pior ? [pior.i, pior.j] : arvoreLivre(p);
      if (!m || !paga(p, WISPS[nv - 1].ouro, 0)) return false;
      if (pior) vendeWisp(p, pior); const w = { id: ids++, k: 'wisp', p, nv, n: 1, vida: WISPS[nv - 1].vida, hp: WISPS[nv - 1].vida, ult: -99, morta: false }; colher(w, b.x, b.z, m[0], m[1]); p.wisps.push(w); b.gasto += WISPS[nv - 1].ouro; contas(p); J.ev.push({ t: 'wisp', p, w, b }); return true;
    }
    J.perigo = (u, x, z, folga = 0) => { const l = J.obras.filter(b => b.k === 'torre' && !b.obra && b.vista && (b.x - x) * (b.x - x) + (b.z - z) * (b.z - z) < (alcDe(b.nv, b.tp) + folga) * (alcDe(b.nv, b.tp) + folga)); return { torres: l, dps: l.reduce((s, b) => s + danoDe(b), 0) / (1 + .06 * (u.p.st.arm || 0)) - u.p.st.regen }; };
    J.custoNivel = b => !OBRAS[b.k].direto && OBRAS[b.k].nv[b.nv] || null;
    J.precoMadeira = q => Math.ceil(J.preco * (q > 0 ? q : -q * MADEIRA.taxa) / 10);

    /* ---- golpes ---- */
    function ferirObra(b, d, p) {   // devolve o dano que entrou; ele vira ouro para o Troll
      if (b.morta || b.duro > 0) return 0; const a = nivel(b).arm || 0, e = Math.min(b.hp, d / (1 + .03 * a)); b.hp -= e; b.ult = J.t; b.p.ia.medo = J.t; const dono = p.papel === 'hiena' ? chefe() || p : p, o = e * rende() * folga(p); dono.ouro += o; dono.ganho += o; if (p !== dono) p.ganho += o;
      if (b.hp <= .001) { const extra = b.gasto * .06 * rende(); dono.ouro += extra; dono.ganho += extra; tirar(b, 'queda'); } return e;
    }
    // o wisp não dá ouro por golpe, só um pouco quando cai
    function ferirWisp(w, d, p) { if (w.morta) return 0; w.hp -= d; w.ult = J.t; if (w.hp > .001) return 0; const m = p.papel === 'hiena' ? chefe() || p : p, o = WISPS[w.nv - 1].ouro * .06 * rende(); m.ouro += o; m.ganho += o; somem([w]); contas(w.p); J.ev.push({ t: 'apaga', w, p }); return 0; }
    function ferir(u, d, por, fura) {
      if (u.morto || u.voa || J.fim) return; if (u.racha > 0) d *= 1.2; u.hp -= fura ? d : d / (1 + .06 * u.p.st.arm); u.ult = J.t; if (u.hp > 0) return; u.hp = 0; u.morto = DT; parar(u); u.ordem = null; J.ev.push({ t: 'morte', u, por }); const p = u.p; p.morreu = J.t;
      if (p.papel === 'troll') { p.vidas--; const premio = p.ganho * .04 + 60; for (const q of elfosDe()) if (q.papel === 'elfo') q.ouro += premio / Math.max(1, nE) + q.renda * 6; p.ouro *= .75; if (por) por.abates++; p.volta = J.t + TROLL.volta; }
      else if (p.papel === 'hiena') { p.volta = J.t + HIENA.volta; if (por) por.abates++; }
      else if (p.papel === 'elfo') { p.vidas = 0; if (por) por.abates++; const m = chefe(); if (m) { const o = (80 + p.ganhoTotal * .02 || 80) * rende(); m.ouro += o; m.ganho += o; } for (const b of p.obras.slice()) tirar(b, 'murcha'); somem(p.wisps); p.escolher = J.t + 12; }
      acabou();
    }
    function acabou() { if (J.fim) return; const e = J.js.some(p => p.papel === 'elfo' && p.vidas > 0), t = J.js.some(p => p.papel === 'troll' && p.vidas > 0); if (!e) J.fim = { lado: 'troll', t: J.t, por: 'caca' }; else if (!t) J.fim = { lado: 'elfo', t: J.t, por: 'queda' }; else if (J.t >= J.manha) J.fim = { lado: 'elfo', t: J.t, por: 'manha' }; if (J.fim) J.ev.push({ t: 'fim' }); }
    // o Elfo que caiu volta de outro jeito: hiena ajuda o Troll, fada ajuda os Elfos
    function renascer(p, papel) { p.escolher = 0; p.papel = papel; p.eraElfo = true; p.lado = papel === 'hiena' ? 'troll' : 'elfo'; p.ouro = p.madeira = 0; p.cor = papel === 'hiena' ? COR_TROLL[0] : p.cor; const m = chefe(); corpo(p, papel === 'hiena' ? M.toca.x : p.u.x, papel === 'hiena' ? M.toca.z : p.u.z); if (papel === 'hiena' && !m) p.lado = 'troll'; J.ev.push({ t: 'renasce', p }); }

    /* ---- ordens: a única porta de entrada, conferida aqui dentro ---- */
    const num = v => typeof v === 'number' && Number.isFinite(v), noMapa = m => num(m.x) && num(m.z) && m.x >= 0 && m.z >= 0 && m.x <= M.LX && m.z <= M.LZ, obraDe = id => Number.isInteger(id) ? J.obras.find(b => b.id === id) : null;
    const naToca = p => vivo(p) && perto(p.u, M.toca, M.toca.r); J.naToca = naToca;
    const ordem = J.ordem = (i, m) => {
      const p = J.js[i]; if (!p || J.fim || !m) return false; const u = p.u;
      if (m.t === 'bot') { p.bot = !!m.v; return true; }
      if (m.t === 'papel') { if (!p.escolher || !['hiena', 'fada'].includes(m.v)) return false; renascer(p, m.v); return true; }
      if (m.t === 'item') { if (p.papel !== 'troll' || !Object.hasOwn(ITENS, m.k) || !naToca(p)) return false; const I = ITENS[m.k], n = p.itens[m.k]; if (n >= I.max || !paga(p, I.custo(n), 0)) return false; p.itens[m.k]++; for (const q of J.js) if (q.papel === 'troll' || q.papel === 'hiena') contas(q); J.ev.push({ t: 'item', p, k: m.k }); return true; }
      if (u.morto) return false;
      switch (m.t) {
        case 'ir': if (!noMapa(m) || u.canal) return false; u.ordem = { t: 'ir' }; u.alvo = null; u.golpe = 0; irPara(u, m.x, m.z); return true;
        case 'parar': u.ordem = null; u.alvo = null; u.golpe = 0; if (u.canal) { u.canal = 0; } parar(u); return true;
        // bater: numa construção ou num corpo (id), ou ir batendo até o ponto
        case 'bater': { if (p.lado !== 'troll' || u.canal) return false; if (m.id !== undefined) { const o = obraDe(m.id), luz = o ? null : J.js.flatMap(q => q.wisps).find(w => w.id === m.id), a = o && (o.vista || J.ve('troll', o)) ? o : luz ? vale(luz) && luz : J.js.map(q => q.u).find(q => q && q.id === m.id && q.p.lado === 'elfo' && !q.morto && !q.voa); if (!a) return false; if (a !== u.alvo) u.golpe = 0; u.ordem = { t: 'bater', a }; u.alvo = a; return true; } if (!noMapa(m)) return false; u.ordem = { t: 'cacar', x: m.x, z: m.z }; irPara(u, m.x, m.z); return true; }
        case 'constroi': { const nv = m.nv === undefined ? primeiro(m.k) : m.nv, tp = m.tp === undefined ? 0 : m.tp; if (!J.podeErguer(p, m.k, nv, tp) || !J.cabe(m.k, m.i, m.j)) return false; const n = OBRAS[m.k].nv[nv - 1] || VAZIA; if (p.ouro < n.ouro || p.madeira < n.madeira) return false; const c = meio(m.k, m.i, m.j); if (beira(u, c) < ENT.mao * ENT.mao) return !!erguer(p, m.k, m.i, m.j, nv, tp); u.ordem = { t: 'constroi', k: m.k, i: m.i, j: m.j, nv, tp, c }; irPara(u, c.x, c.z); return true; }
        case 'conserta': { const b = obraDe(m.id); if (!b || p.papel !== 'elfo') return false; u.ordem = { t: 'conserta', b }; if (beira(u, b) > ENT.mao * ENT.mao * .5) irPara(u, b.x, b.z); return true; }
        case 'evolui': { const b = obraDe(m.id), n = b && b.p === p && !b.obra && J.custoNivel(b); if (!n || J.pede(p, b.k, b.nv + 1)) return false; const r = J.ramos(b); if (r.length && !r.includes(m.tp) || !paga(p, n.ouro, n.madeira)) return false; if (r.length) { b.tp = m.tp; b.quente = 0; } b.nv++; b.gasto += n.ouro; b.hp += n.vida - b.vida; b.vida = n.vida; contas(p); J.ev.push({ t: 'evolui', p, b }); return true; }
        // a mina recebe o nível uma vez só, e aí começa a render
        case 'mina': { const b = obraDe(m.id), n = b && b.p === p && b.k === 'mina' && !b.nv && !b.obra && Number.isInteger(m.nv) && OBRAS.mina.nv[m.nv - 1]; if (!n || J.pede(p, 'mina', m.nv) || !paga(p, n.ouro, n.madeira)) return false; b.nv = m.nv; b.gasto += n.madeira * MADEIRA.base / 10; b.hp += n.vida - b.vida; b.vida = n.vida; b.tem = n.tem; contas(p); J.ev.push({ t: 'evolui', p, b }); return true; }
        case 'vende': { const b = obraDe(m.id), w = !b && p.wisps.find(w => w.id === m.id); if (w) return J.t - w.ult < 5 ? false : vendeWisp(p, w); if (!b || b.p !== p || J.t - b.ult < 5) return false; p.ouro += Math.floor(b.gasto * VENDA); tirar(b, 'vende'); return true; }
        case 'madeira': { if (p.papel !== 'elfo' || ![10, 50, -10, -50].includes(m.q) || !maior(p, 'salao')) return false; const o = J.precoMadeira(m.q); if (m.q > 0 ? !paga(p, o, 0) : !paga(p, 0, -m.q)) return false; if (m.q > 0) p.madeira += m.q; else p.ouro += o; for (let k = 0; k < Math.abs(m.q) / 10; k++) J.preco = m.q > 0 ? J.preco * MADEIRA.sobe : Math.max(4, J.preco / MADEIRA.sobe); J.ev.push({ t: 'madeira', p, q: m.q }); return true; }
        case 'wisp': return compraWisp(p, m.nv);
        case 'colher': { const w = Number.isInteger(m.id) && p.wisps.find(w => w.id === m.id); if (!w || !arvoreDe(p, m.i, m.j)) return false; const k = w.chega > J.t ? (J.t - w.sai) / (w.chega - w.sai) : 1; colher(w, w.dx + (w.x - w.dx) * k, w.dz + (w.z - w.dz) * k, m.i, m.j); contas(p); J.ev.push({ t: 'colher', p, w }); return true; }
        case 'magia': return magia(p, m);
      }
      return false;
    };
    function magia(p, m) {
      const u = p.u, D = Object.hasOwn(MAGIAS[p.papel], m.k) && MAGIAS[p.papel][m.k]; if (!D || (u.cds[m.k] || 0) > 0 || u.canal || p.lado === 'troll' && u.mudo > 0) return false; let x = m.x, z = m.z, b = null;
      if (D.alvo === 'obra') { b = obraDe(m.id); if (!b || !perto(u, b, D.alc)) return false; x = b.x; z = b.z; } else if (D.alvo === 'chao') { if (!noMapa(m)) return false; const a = x - u.x, c = z - u.z, d = Math.sqrt(a * a + c * c); if (d > D.alc) { x = u.x + a / d * D.alc; z = u.z + c / d * D.alc; } }
      const alvos = () => J.js.filter(q => q.lado === 'troll' && vivo(q) && (q.u.x - x) * (q.u.x - x) + (q.u.z - z) * (q.u.z - z) < D.raio * D.raio).map(q => q.u);
      if (m.k === 'raiz') { for (const a of alvos()) if (a.furia <= 0) { a.preso = Math.max(a.preso, D.dur); a.canal = 0; } } else if (m.k === 'casca') b.duro = D.dur;
      else if (m.k === 'salto') { const l = achaLivre(1, x, z, 4); if (!l) return false; J.ev.push({ t: 'some', x: u.x, z: u.z }); u.x = u.px = pos(1, l[0]); u.z = u.pz = pos(1, l[1]); parar(u); u.ordem = null; x = u.x; z = u.z; }
      else if (m.k === 'clarao') { for (const a of alvos()) { a.some = 0; a.mudo = D.dur; a.canal = 0; } } else if (m.k === 'brisa') { for (const a of alvos()) if (a.furia <= 0) { a.lento = D.dur; a.lentoV = .45; } } else if (m.k === 'reparo') b.hp = Math.min(b.vida, b.hp + b.vida * .18);
      else if (m.k === 'vento') u.some = D.dur; else if (m.k === 'bote') u.corre = D.dur; else if (m.k === 'furia') { u.furia = D.dur; u.preso = J.t < TROLL.solta ? u.preso : 0; u.lento = 0; } else if (m.k === 'volta') { if (naToca(p) || J.t < TROLL.solta) return false; u.canal = D.dur; parar(u); u.ordem = null; u.alvo = null; u.golpe = 0; }
      else if (m.k === 'faro') { const c = J.obras.filter(b => b.k === 'casa').sort((a, b) => d2(a, u) - d2(b, u) || a.id - b.id).slice(0, 1); for (const b of c) if (perto(b, u, D.alc)) { b.faro = J.t + D.dur; J.ev.push({ t: 'faro', p, b }); } }
      u.cds[m.k] = D.cd; J.ev.push({ t: 'magia', p, k: m.k, x, z, b }); return true;
    }

    /* ---- o passo de cada corpo ---- */
    const reduz = (u, k) => { if (u[k] > 0) u[k] = Math.max(0, u[k] - DT); };
    function viver(p) {
      const u = p.u; if (!u) return; if (u.morto) { u.morto += DT; u.px = u.x; u.pz = u.z; if (p.escolher && J.t >= p.escolher) renascer(p, p.humano && !p.bot ? 'fada' : rnd() < .5 ? 'hiena' : 'fada'); else if ((p.papel === 'troll' && p.vidas > 0 || p.papel === 'hiena') && J.t >= p.volta) { const cds = u.cds; corpo(p, M.toca.x, M.toca.z); p.u.cds = cds; J.ev.push({ t: 'renasce', p }); } return; }
      for (const k of ['preso', 'lento', 'mudo', 'some', 'veneno', 'racha', 'corre', 'furia']) reduz(u, k); let mais = 1; if (p.papel === 'elfo') { const b = p.obras.find(b => b.k === 'poco' && !b.obra), n = b && nivel(b); if (n && perto(b, u, n.raio)) { mais = n.volta; u.hp = Math.min(u.vida, u.hp + u.vida * n.cura * DT); } } for (const k in u.cds) if (u.cds[k] > 0) u.cds[k] = Math.max(0, u.cds[k] - DT * mais);
      u.hp = Math.min(u.vida, u.hp + (u.veneno > 0 ? 0 : p.st.regen * DT) + (p.lado === 'troll' && naToca(p) ? u.vida * .05 * DT : 0));
      if (u.canal) { u.canal -= DT; u.px = u.x; u.pz = u.z; u.anda = 0; if (u.canal <= 0) { u.canal = 0; J.ev.push({ t: 'some', x: u.x, z: u.z }); u.x = u.px = M.toca.x; u.z = u.pz = M.toca.z; parar(u); J.ev.push({ t: 'some', x: u.x, z: u.z }); } return; }
      if (p.lado === 'troll') lutar(p, u); else if (p.papel === 'elfo') cuidar(p, u); andar(u);
    }
    // alvo que sumiu, caiu ou não dá para ver deixa de valer
    const vale = a => a && !a.morta && !a.morto && (a.k === 'wisp' ? a.colhe && J.ve('troll', a) : a.i !== undefined || J.ve('troll', a));
    function procurar(u, r) { let m = null, md = r * r; for (const q of J.js) if (q.papel === 'elfo' && vivo(q)) { const d = d2(u, q.u) * .5; if (d < md && J.ve('troll', q.u) && reta(u.tam, u.x, u.z, q.u.x, q.u.z)) { md = d; m = q.u; } } if (m) return m; for (const b of J.obras) { const d = beira(u, b) * (b.k === 'muro' ? .8 : 1); if (d < md && J.ve('troll', b)) { md = d; m = b; } } for (const q of J.js) for (const w of q.wisps) if (w.colhe) { const d = beira(u, w); if (d < md && J.ve('troll', w)) { md = d; m = w; } } return m; }
    function lutar(p, u) {
      const S = p.st, ritmo = S.cad * (u.furia > 0 ? 1.6 : 1), O = u.ordem; u.cd -= DT * ritmo; if (J.t < TROLL.solta && p.papel === 'troll') return;
      if (u.alvo && !vale(u.alvo)) { u.alvo = null; u.golpe = 0; if (O && O.t === 'bater') { if (vale(O.a)) u.alvo = O.a; else u.ordem = { t: 'cacar' }; } }
      if (!u.alvo && (O ? O.t === 'cacar' : !(u.some > 0)) && J.passos % 3 === u.id % 3) { const a = procurar(u, O ? 7 : 3.5); if (a) u.alvo = a; }
      const a = u.alvo; if (!a) { if (O && O.t === 'cacar' && !u.rota) { if (O.x !== undefined && (u.x - O.x) * (u.x - O.x) + (u.z - O.z) * (u.z - O.z) > 9 && !O.fim) { O.fim = true; irPara(u, O.x, O.z); } else u.ordem = null; } return; }
      const obra = a.i !== undefined, d = obra ? beira(u, a) : d2(u, a), alc = (p.papel === 'troll' ? TROLL.alc : HIENA.alc) + (obra ? .5 : .9), livre = d <= alc * alc && acerta(u.x, u.z, a);
      if (obra && !livre) u.golpe = 0;   // o golpe é do alvo em que começou: trocar de alvo no meio não o leva para longe
      if (livre || u.golpe) {
        parar(u); const x = a.x - u.x, z = a.z - u.z, q = Math.sqrt(x * x + z * z) || 1; u.dx = x / q; u.dz = z / q; if (u.some > 0) u.some = 0;
        if (u.golpe) { if ((u.golpe -= DT * ritmo) <= 0) { u.golpe = 0; const dano = S.dano * (.95 + rnd() * .1); if (obra) { const e = a.k === 'wisp' ? ferirWisp(a, dano, p) : ferirObra(a, dano, p); J.ev.push({ t: 'golpe', u, a, d: e }); } else if (d <= alc * alc * 1.7 && acerta(u.x, u.z, a)) { ferir(a, dano, p); J.ev.push({ t: 'golpe', u, a, d: 0 }); } } } else if (u.cd <= 0) { u.cd = TROLL.cad; u.golpe = .4; }
        return;
      }
      if (!u.rota || (u.nov -= DT) <= 0) { const da = obra ? irBater(u, a, alc) : (irPara(u, a.x, a.z), true); u.nov = obra ? 1.5 : .5;
        // não chega nele: bate no que estiver no caminho
        const f = u.rota[u.rota.length - 1], X = f ? f[0] : u.x, Z = f ? f[1] : u.z, resto = obra ? beira({ x: X, z: Z }, a) : (X - a.x) * (X - a.x) + (Z - a.z) * (Z - a.z); if ((obra ? !da : resto > alc * alc * 1.3 || !acerta(X, Z, a)) && !u.voa) { const b = barreira(u, a.x, a.z); if (b && b !== a) { u.alvo = b; b.vista = true; irBater(u, b, alc); } else if (obra || !u.rota.length) { u.alvo = null; if (O && O.t === 'bater') u.ordem = null; } } }
    }
    function cuidar(p, u) {   // o Ent constrói o que foi pedido e conserta o que estiver ao alcance da mão
      const O = u.ordem; if (O && O.t === 'constroi' && beira(u, O.c) < ENT.mao * ENT.mao) { u.ordem = null; parar(u); if (!erguer(p, O.k, O.i, O.j, O.nv, O.tp)) J.ev.push({ t: 'nega', p }); }
      let b = O && O.t === 'conserta' && !O.b.morta ? O.b : null; if (b && b.hp >= b.vida) { b = null; u.ordem = null; } if (b && beira(u, b) > ENT.mao * ENT.mao * .5) { if (!u.rota && (u.nov -= DT) <= 0) irPara(u, b.x, b.z); u.conserta = null; return; } if (b) parar(u);
      if (!b && !u.anda) { let f = .999; for (const q of J.obras) if (!q.obra && q.hp / q.vida < f && beira(u, q) < ENT.mao * ENT.mao) { f = q.hp / q.vida; b = q; } } u.conserta = b && !b.obra ? b : null; if (u.conserta) { b.hp = Math.min(b.vida, b.hp + b.vida * ENT.conserta * DT); if (J.passos % 8 === 0) J.ev.push({ t: 'conserto', b }); }
    }
    function trabalhar(b) {
      if (b.duro > 0) b.duro = Math.max(0, b.duro - DT); if (b.obra > 0) { b.obra -= DT; b.hp = Math.min(b.vida, b.hp + b.vida * .5 * DT / (b.k === 'muro' ? .8 : 2)); if (b.obra <= 0) { b.obra = 0; contas(b.p); J.ev.push({ t: 'pronta', b }); } return; }
      if (b.k === 'torre' && (b.cd -= DT) <= 0) { const A = alcDe(b.nv, b.tp); let m = null, md = A * A; for (const p of J.js) if (p.lado === 'troll' && vivo(p) && (p.papel === 'hiena' ? 1 : J.t >= TROLL.solta)) { const d = d2(p.u, b); if (d < md && J.ve('elfo', p.u)) { md = d; m = p.u; } } if (!m) { b.cd = .2; b.quente = Math.max(0, b.quente - .05); if (!b.quente) b.foco = null; return; }
        if (!b.quente) { b.quente = .01; b.foco = m; b.cd = TORRE.mira; b.vista = true; J.ev.push({ t: 'mira', b, v: m }); return; } const q = b.tp, T = TIPOS[q]; b.foco = m; b.cd = T.cad;
        J.voo.push({ b, v: m, x: b.x, z: b.z, ax: m.x, az: m.z, k: 0, dur: T.tiro === 'raio' ? DT : Math.max(DT, Math.sqrt(md) / (T.tiro === 'flecha' || T.tiro === 'espinho' ? 32 : 20)), d: danoDe(b) * T.cad * (TORRE.frio + (1 - TORRE.frio) * b.quente) * (m.k === 'hiena' ? HIENA.torre : 1), nv: b.nv, q }); b.quente = Math.min(1, b.quente + TORRE.esquenta * T.cad); J.ev.push({ t: 'tiro', b, v: m, q, d: J.voo[J.voo.length - 1].d }); }
      if (b.k === 'oficina' && J.passos % 5 === b.id % 5) { const c = nivel(b).conserta; let m = null, f = .999; for (const q of b.p.obras) if (!q.obra && q.hp / q.vida < f && perto(q, b, 26)) { f = q.hp / q.vida; m = q; } b.serve = m; if (m) m.hp = Math.min(m.vida, m.hp + m.vida * c * DT * 5); }
    }

    /* ---- o computador: dá as mesmas ordens que uma pessoa daria ---- */
    const manda = (p, m) => ordem(p.i, m), casaDe = p => p.obras.find(b => b.k === 'casa'), pronto = (u, k) => !(u.cds[k] > 0), dist = (a, b) => Math.sqrt(d2(a, b));
    const noChao = (c, a) => { const i = quadro(a.x), j = quadro(a.z); return dentro(i, j) && (M.de[j * W + i] === c.id + 1 || i >= c.muro[0] && j >= c.muro[1] && i < c.muro[0] + 2 && j < c.muro[1] + 2); };
    function pensar(p) { if (!vivo(p)) return; if (p.papel === 'elfo') pensarElfo(p); else if (p.papel === 'troll') pensarTroll(p); else if (p.papel === 'hiena') { const m = chefe(); if (!m || !vivo(m)) return; if (pronto(p.u, 'bote') && p.u.alvo) manda(p, { t: 'magia', k: 'bote' }); if (m.u.alvo && !p.u.alvo) manda(p, { t: 'bater', id: m.u.alvo.id }); else if (!p.u.alvo && d2(p.u, m.u) > 30) manda(p, { t: 'bater', x: m.u.x, z: m.u.z }); }
      else { let b = null, f = .97; for (const q of J.obras) if (J.t - q.ult < 6 && q.hp / q.vida < f) { f = q.hp / q.vida; b = q; } if (!b) return; if (d2(p.u, b) > 60) manda(p, { t: 'ir', x: b.x, z: b.z }); if (pronto(p.u, 'reparo')) manda(p, { t: 'magia', k: 'reparo', id: b.id }); const a = trollsDe().find(q => vivo(q) && perto(q.u, p.u, 13) && J.ve('elfo', q.u)); if (a && pronto(p.u, 'brisa')) manda(p, { t: 'magia', k: 'brisa', x: a.u.x, z: a.u.z }); } }
    // Elfo: o próximo passo para ter k no nível que se quer, resolvendo antes o que ele pede
    function passoPara(p, k, novo, prof = 0) {
      if (prof > 6) return null; const b = novo ? null : p.obras.filter(b => b.k === k).sort((a, b) => a.nv - b.nv || a.id - b.id)[k === 'muro' ? p.obras.filter(b => b.k === 'muro').length - 1 : 0], nv = b ? b.nv + 1 : 1, n = OBRAS[k].nv[nv - 1]; if (!n || b && (b.obra || OBRAS[k].direto) || !b && quantas(p, k) >= OBRAS[k].max) return null;
      const f = J.pede(p, k, nv); if (f) return passoPara(p, f[0], false, prof + 1); return { k, b, ouro: n.ouro, madeira: n.madeira };
    }
    const PESO = { casa: 1.15, muro: .8, torre: .62, salao: 1.2, bosque: .7, oficina: .3, poco: .18, visao: .12, lab: .5, mina: 2.4, wisp: 1 };
    function pensarElfo(p) {
      const u = p.u, I = p.ia, trolls = trollsDe().filter(q => vivo(q) && J.t > TROLL.solta - 1 && J.ve('elfo', q.u)).map(q => q.u).sort((a, b) => d2(a, u) - d2(b, u) || a.id - b.id), mau = trolls[0], c = I.base === null ? null : M.clareiras[I.base], muros = p.obras.filter(b => b.k === 'muro'), muro = muros[0], aqui = c && noChao(c, u);
      // o Troll alcança mesmo o Ent? Pula por cima das árvores e procura outro canto
      if (mau && perto(mau, u, 9) && !u.canal) { const r = rota(mau.tam, mau.x, mau.z, u.x, u.z), f = r[r.length - 1] || [mau.x, mau.z]; if ((f[0] - u.x) * (f[0] - u.x) + (f[1] - u.z) * (f[1] - u.z) < 9) {
        if (pronto(u, 'raiz')) manda(p, { t: 'magia', k: 'raiz', x: mau.x, z: mau.z }); const a = u.x - mau.x, b = u.z - mau.z, d = Math.sqrt(a * a + b * b) || 1; if (pronto(u, 'salto') && d < 6) manda(p, { t: 'magia', k: 'salto', x: Math.max(4, Math.min(M.LX - 4, u.x + a / d * 13)), z: Math.max(4, Math.min(M.LZ - 4, u.z + b / d * 13)) });
        if (aqui && !muro || !aqui) { I.medo2 = J.t; escolherBase(p, mau); if (I.base !== null) { const n = M.clareiras[I.base]; manda(p, { t: 'ir', x: n.dentro[0], z: n.dentro[1] }); } return; } } }
      if (!c) { escolherBase(p, mau); return; }
      if (!aqui) { if (!u.rota && !(u.ordem && u.ordem.t === 'constroi')) manda(p, { t: 'ir', x: c.dentro[0], z: c.dentro[1] }); if (M.clareiras.length > nE && J.js.some(q => q !== p && q.lado === 'elfo' && q.obras.some(b => noChao(c, b)))) escolherBase(p, mau); return; }
      if (u.ordem && u.ordem.t === 'constroi') return;
      if (!muro) { if (J.cabe('muro', c.muro[0], c.muro[1])) { manda(p, { t: 'constroi', k: 'muro', i: c.muro[0], j: c.muro[1] }); return; } if (mau && perto(mau, u, 14)) return; }
      const vaga = k => { const l = c.vagas.filter(v => v[2] === OBRAS[k].tam && J.cabe(k, v[0], v[1])); return k === 'torre' ? l[0] : k === 'oficina' ? l[Math.floor(l.length / 2)] : l[l.length - 1]; };
      if (!casaDe(p)) { const v = vaga('casa'); if (v) manda(p, { t: 'constroi', k: 'casa', i: v[0], j: v[1] }); return; }
      if (!quantas(p, 'mina') && J.podeErguer(p, 'mina')) { const v = vaga('mina'); if (v) { manda(p, { t: 'constroi', k: 'mina', i: v[0], j: v[1] }); return; } }   // guarda cedo o lugar da primeira mina
      const batendo = muro && J.t - muro.ult < 4, f = muro ? muro.hp / muro.vida : 1, torres = p.obras.filter(b => b.k === 'torre' && !b.obra), dps = torres.reduce((s, b) => s + danoDe(b), 0);
      if (batendo) { const n = J.custoNivel(muro); if (n && f < .7 && !J.pede(p, 'muro', muro.nv + 1) && p.ouro >= n.ouro && p.madeira >= n.madeira) { manda(p, { t: 'evolui', id: muro.id }); return; }
        if (f < .4 && pronto(u, 'casca')) manda(p, { t: 'magia', k: 'casca', id: muro.id }); if (mau && perto(mau, u, 14) && pronto(u, 'raiz') && (mau.hp < dps * 6.5 / (1 + .06 * mau.p.st.arm) || f < .2)) manda(p, { t: 'magia', k: 'raiz', x: mau.x, z: mau.z }); }
      if (mau && mau.some > 0 && perto(mau, u, 15) && pronto(u, 'clarao')) manda(p, { t: 'magia', k: 'clarao', x: mau.x, z: mau.z });
      if (!u.rota && !(u.ordem && u.ordem.t === 'conserta')) { const [a, b] = c.dentro; if ((u.x - a) * (u.x - a) + (u.z - b) * (u.z - b) > 16) manda(p, { t: 'ir', x: a, z: b }); }
      // compras: o que sai mais barato pelo peso; quem apanha muito dá mais valor a muro e torre
      const socorro = muro && J.t - muro.ult < 25 && f < .85, vazia = p.obras.find(b => !b.nv), aperto = J.t - I.medo < 45 ? 1.5 : 1, opcoes = []; for (const k in OBRAS) { if (I.sem[k]) continue; const w = PESO[k] * (k === 'muro' || k === 'torre' ? aperto : 1); if (k === 'torre' && (quantas(p, 'mina') > 1 || c.vagas.filter(v => v[2] === 2 && J.cabe(k, v[0], v[1])).length > 3) && quantas(p, k) < Math.min(OBRAS.torre.max, 2 + maior(p, 'salao'))) { const q = passoPara(p, k, true); if (q) opcoes.push([q, w]); } if (k === 'mina') { let nv = OBRAS.mina.nv.length; while (nv && J.pede(p, k, nv)) nv--; while (nv > 1 && OBRAS.mina.nv[nv - 1].madeira > p.madeira + Math.max(p.rendaM * 30, p.ouro * 5 / J.preco)) nv--; if (nv && (vazia || quantas(p, k) < OBRAS.mina.max)) opcoes.push([{ k, nv, ouro: OBRAS.mina.nv[nv - 1].ouro, madeira: OBRAS.mina.nv[nv - 1].madeira }, quantas(p, 'torre') > 1 && muro && muro.nv > 4 ? w : w * .55]); if (nv) continue; } const q = passoPara(p, k, !quantas(p, k)); if (q && !(k === 'muro' && !muro)) opcoes.push([q, q.b && OBRAS[k].luxo ? w * .3 : w]); }
      for (let nv = WISPS.length; nv; nv--) if (!J.semWisp(p, nv)) { opcoes.push([{ k: 'wisp', nv, ouro: WISPS[nv - 1].ouro, madeira: 0 }, PESO.wisp]); break; }
      let m = null, md = 1e18; for (const [q, w] of opcoes) { if (!q.b && q.k !== 'wisp' && !(q.k === 'mina' && vazia) && !vaga(q.k)) continue; const preco = q.ouro + Math.max(0, q.madeira - p.madeira) * J.preco / 10 * (maior(p, 'salao') ? 1.15 : 50), v = preco / w; if (v < md) { md = v; m = q; m.preco = preco; } } if (!m) return;
      if (socorro && m.k !== 'muro') { const n = J.custoNivel(muro); if (n && !J.pede(p, 'muro', muro.nv + 1) && p.ouro < m.ouro + n.ouro) return; }   // com o Troll na porta, guarda o ouro da próxima muralha: é ela que conserta
      if (p.madeira < m.madeira) { const q = m.madeira - p.madeira > 40 ? 50 : 10; if (p.ouro > J.precoMadeira(q) + (m.madeira - p.madeira <= 50 ? m.ouro * .8 : 0)) manda(p, { t: 'madeira', q }); return; } if (p.ouro < m.ouro) { if (p.madeira > m.madeira * 3 + 200 && maior(p, 'salao')) manda(p, { t: 'madeira', q: -50 }); return; }
      if (m.k === 'wisp') manda(p, { t: 'wisp', nv: m.nv }); else if (m.b) manda(p, { t: 'evolui', id: m.b.id, ...(J.ramos(m.b).length && { tp: ramoPara(p, m.b) }) }); else if (m.k === 'mina' && vazia) manda(p, { t: 'mina', id: vazia.id, nv: m.nv }); else { const v = vaga(m.k); if (v) manda(p, { t: 'constroi', k: m.k, i: v[0], j: v[1], ...(m.k === 'torre' && { tp: tipoPara(p, v, c) }) }); }
    }
    // o computador mistura os tipos; no fundo da base só a Sentinela alcança a entrada
    const MISTURA = [0, 2, 0, 3, 1, 0, 2, 3, 0, 1], fundo = (i, j, c) => (i - c.muro[0]) * (i - c.muro[0]) + (j - c.muro[1]) * (j - c.muro[1]) > 36;
    const tipoPara = (p, v, c) => { const tp = fundo(v[0], v[1], c) ? 1 : MISTURA[quantas(p, 'torre') % MISTURA.length]; return J.tipoLivre(p, tp) ? tp : 0; };
    // no ramo, pega o que tem menos; do Espinheiro só se a torre estiver colada na entrada
    const ramoPara = (p, b) => { const [a, c] = J.ramos(b), n = t => p.obras.filter(o => o.k === 'torre' && o.tp === t).length; return b.tp === 0 && (p.ia.base === null || fundo(b.i, b.j, M.clareiras[p.ia.base])) || n(c) < n(a) ? c : a; };
    function escolherBase(p, mau) {
      let m = null, md = 1e9; for (const c of M.clareiras) { if (J.js.some(q => q !== p && q.lado === 'elfo' && vivo(q) && (q.obras.some(b => noChao(c, b)) || (!q.humano || q.bot) && q.ia.base === c.id)) || J.obras.some(b => b.p !== p && noChao(c, b))) continue; let v = dist(p.u, c) * .6 + rnd() * 40 - dist(M.toca, c) * .25; if (mau) v -= dist(mau, c) * 1.2; if (p.ia.base === c.id) v += 60; if (c.porte === 'pequena') v += 25; if (v < md) { md = v; m = c; } }
      if (m) { p.ia.base = m.id; manda(p, { t: 'ir', x: m.dentro[0], z: m.dentro[1] }); }
    }
    // Troll: caça quem está mais fraco, bate para ganhar ouro, foge quando está para cair ou perdendo vida depressa. Ter ouro não o tira da briga: só volta para comprar se está longe de uma ou se a muralha não cede
    const GOSTO = { lamina: 1, luva: .9, amuleto: .75, colar: .55, escudo: .6, botas: .7 };
    function desejo(p) { let m = null, md = 1e18; for (const k in ITENS) { const n = p.itens[k]; if (n >= ITENS[k].max || p.ia.sem[k]) continue; const v = ITENS[k].custo(n) / GOSTO[k]; if (v < md) { md = v; m = k; } } return m; }
    function pensarTroll(p) {
      const u = p.u, I = p.ia, S = p.st, casa = naToca(p); if (u.canal) return; if (casa) for (let i = 0; i < 6; i++) { const k = desejo(p); if (!k || p.ouro < ITENS[k].custo(p.itens[k])) break; manda(p, { t: 'item', k }); } if (J.t < TROLL.solta) return;
      const f = u.hp / u.vida, apanha = J.t - u.ult < 3, k = desejo(p), quer = k ? ITENS[k].custo(p.itens[k]) : 1e18, alvoObra = u.alvo && u.alvo.i !== undefined ? u.alvo : null, quase = alvoObra && alvoObra.k === 'muro' && alvoObra.hp / alvoObra.vida < .35;
      // elfo à vista e ao alcance dos pés: vale a corrida
      const pertoDe = J.js.filter(q => q.papel === 'elfo' && vivo(q) && perto(q.u, u, 13) && J.ve('troll', q.u)).map(q => q.u).sort((a, b) => d2(a, u) - d2(b, u) || a.id - b.id)[0]; let pega = null; if (pertoDe) { const r = rota(2, u.x, u.z, pertoDe.x, pertoDe.z), e = r[r.length - 1]; if (e && (e[0] - pertoDe.x) * (e[0] - pertoDe.x) + (e[1] - pertoDe.z) * (e[1] - pertoDe.z) < 5) pega = pertoDe; }
      // perda: quanto de vida some por segundo, na média dos últimos instantes; resta: em quantos segundos ele cai nesse ritmo
      const passou = Math.max(DT, J.t - I.viu); I.perda = (I.perda * 3 + Math.max(0, I.hp - u.hp)) / (3 + passou); I.hp = u.hp; I.viu = J.t; const resta = u.hp / Math.max(.01, I.perda);
      if (alvoObra && perto(alvoObra, u, 8) || pega || apanha) I.luta = J.t;
      if (!alvoObra) I.muro = null; else if (!I.muro || I.muro.id !== alvoObra.id || alvoObra.hp < I.muro.hp - alvoObra.vida * .04) I.muro = { id: alvoObra.id, hp: alvoObra.hp, t: J.t };
      const empacou = I.muro && J.t - I.muro.t > 20 && p.ouro >= quer, passeia = J.t - I.luta > 6 && p.ouro > quer * 2.2;
      if (I.foge) { if (casa ? f > .92 : !apanha && f > .85) I.foge = false; } else if (f < I.brio * (pega ? .5 : quase ? .7 : 1) && apanha || apanha && f < .75 && resta < (pega || quase ? 2.5 : 5)) I.foge = true;
      if (I.foge || !casa && !pega && !quase && (empacou || passeia) || casa && f < .8) { if (casa) { if (u.ordem) manda(p, { t: 'parar' }); return; } if (apanha && pronto(u, 'vento') && I.foge) manda(p, { t: 'magia', k: 'vento' }); if ((!apanha || J.t - u.ult > 1.2) && !J.obras.some(b => b.k === 'torre' && perto(b, u, alcDe(b.nv, b.tp))) && pronto(u, 'volta') && dist(u, M.toca) > 25) { manda(p, { t: 'magia', k: 'volta' }); return; } if (!u.ordem || u.ordem.t !== 'ir' || !u.rota) manda(p, { t: 'ir', x: M.toca.x, z: M.toca.z }); return; }
      if (pega) { if (!u.ordem || u.alvo !== pega) manda(p, { t: 'bater', id: pega.id }); return; }
      // bases conhecidas: quanto tempo aguento e quanto levo para abrir
      // com outro Troll em jogo, cada um cuida de um Elfo; só se juntam quando sobra um
      const outros = trollsDe().filter(q => q !== p && q.papel === 'troll' && vivo(q)), dele = q => q.u.alvo && q.u.alvo.i !== undefined ? q.u.alvo.p.i : q.humano && !q.bot ? null : q.ia.alvo, sobram = J.js.filter(q => q.papel === 'elfo' && vivo(q)).length, ocupado = q => sobram > 1 && outros.some(o => dele(o) === q.i);
      let m = null, md = -1; const meu = S.dano * S.cad; for (const q of J.js) { if (q.papel !== 'elfo' || !vivo(q) || ocupado(q)) continue; const l = q.obras.filter(b => b.vista); if (!l.length) continue; const muro = l.filter(b => b.k === 'muro').sort((a, b) => d2(a, u) - d2(b, u) || a.id - b.id)[0], luz = muro ? null : q.wisps.find(w => vale(w) && perto(w, u, 10)), alvo = muro || luz || l[0]; let dps = 1; for (const b of l) if (b.k === 'torre' && perto(b, alvo, alcDe(b.nv, b.tp))) dps += danoDe(b); dps = dps / (1 + .06 * S.arm); const aguenta = u.vida / Math.max(.4, dps - S.regen), abre = alvo.hp * (1 + .03 * (nivel(alvo).arm || 0)) / Math.max(.2, meu - alvo.vida * ENT.conserta), v = Math.min(4, aguenta / Math.max(2, abre)) + Math.min(1, aguenta / 60) - dist(u, alvo) / 160 + (I.alvo === q.i ? .25 : 0) - ((I.visto[q.i] || -99) > J.t - 25 ? .8 : 0); if (v > md || !m) { md = v; m = { q, alvo, aguenta, abre, luz }; } }
      if (pronto(u, 'faro') && (!m || md < .8) && !casa && manda(p, { t: 'magia', k: 'faro' })) { const l = J.obras.filter(b => b.faro > J.t && !b.vista).map(b => M.de[(b.j) * W + b.i] - 1).filter(c => c >= 0); if (l.length) { I.ronda = [...new Set(l)]; I.rumo = null; } }
      if (m) { if (I.alvo !== m.q.i) { I.alvo = m.q.i; I.desde = J.t; } if (m.luz && u.alvo === m.luz) return; if (alvoObra && alvoObra.p === m.q && !m.luz) { if (pronto(u, 'furia') && f > .5 && (m.abre < 25 || u.preso > 1)) manda(p, { t: 'magia', k: 'furia' }); return; } manda(p, { t: 'bater', id: m.alvo.id }); return; }
      I.alvo = null;
      // Elfo à mostra, por não ter a Casa: vai atrás dele
      const nu = J.js.filter(q => exposto(q) && !ocupado(q)).map(q => q.u).sort((a, b) => d2(a, u) - d2(b, u) || a.id - b.id)[0]; if (nu) { I.rumo = null; I.alvo = nu.p.i; if (!u.alvo) manda(p, { t: 'bater', id: nu.id }); return; }
      // ninguém conhecido: ronda as bocas das clareiras, da mais perto para a mais longe
      if (!I.ronda.length) I.ronda = M.clareiras.map(c => c.id); if (I.rumo !== undefined && I.rumo !== null) { const c = M.clareiras[I.rumo]; if ((u.x - c.porta[0]) * (u.x - c.porta[0]) + (u.z - c.porta[1]) * (u.z - c.porta[1]) > 40 && u.rota) return; I.ronda = I.ronda.filter(q => q !== I.rumo); I.rumo = null; if (!I.ronda.length) return; }
      let r = null, rd = 1e9; for (const q of I.ronda) { const c = M.clareiras[q], v = dist(u, c) + outros.reduce((a, o) => a + Math.max(0, 40 - dist(o.u, c)) + (o.ia.rumo !== null && o.ia.rumo !== undefined ? Math.max(0, 60 - dist(M.clareiras[o.ia.rumo], c)) : 0), 0) + rnd() * 12; if (v < rd) { rd = v; r = q; } } I.rumo = r; const c = M.clareiras[r]; manda(p, { t: 'bater', x: c.porta[0], z: c.porta[1] });
    }

    J.js.forEach(p => { p.ganhoTotal = 0; contas(p); });
    J.passo = () => {
      if (J.fim) { J.t += DT; J.passos++; for (const p of J.js) if (p.u) { p.u.px = p.u.x; p.u.pz = p.u.z; p.u.anda = 0; if (p.u.morto) p.u.morto += DT; } return; }
      J.passos++; J.t = J.passos * DT; J.preco += (MADEIRA.base * (1 + J.t / 240) - J.preco) * MADEIRA.volta * DT * 10;
      for (const b of J.obras.slice()) if (b.k === 'mina' && b.nv && !b.obra && (b.tem -= nivel(b).ganha * DT) <= 0) tirar(b, 'esgota');
      for (const p of J.js) if (p.papel === 'elfo' && p.vidas > 0) { let chegou = false; for (const w of p.wisps) if (!w.colhe && J.t >= w.chega) { w.colhe = true; chegou = true; } if (chegou) contas(p); const f = folga(p) * DT; p.ouro += p.renda * f; p.ganhoTotal += p.renda * f; p.madeira += p.rendaM * f; }
      for (const p of J.js) { const o = J.ouroSozinho(p) * folga(p) * DT; p.ouro += o; p.ganho += o; }
      const vz = J.passos % 2 ? J.js.slice().reverse() : J.js; for (const p of vz) viver(p); for (const b of J.obras.slice()) if (!b.morta) trabalhar(b);
      if (J.passos % 3 === 0) for (const b of J.obras) if (!b.vista && J.ve('troll', b)) { b.vista = true; J.ev.push({ t: 'achou', b }); }
      for (const f of J.voo) { f.k += DT / f.dur; f.ax = f.v.x; f.az = f.v.z; if (f.k >= 1) { const T = TIPOS[f.q], d = f.d * (.92 + rnd() * .16); l = T.area ? J.js.filter(p => p.lado === 'troll' && vivo(p) && p.u !== f.v && perto(p.u, f.v, T.area)).map(p => p.u) : []; l.unshift(f.v);
        for (const v of l) { ferir(v, d, f.b.p, !!T.veneno); if (T.veneno) v.veneno = T.veneno; if (T.racha) v.racha = 3; const n = T.cad + .3; if (T.lento && !(v.furia > 0) && !(v.lento > n && v.lentoV > T.lento)) { v.lentoV = Math.max(v.lento > 0 ? v.lentoV : 0, T.lento); v.lento = n; } } J.ev.push({ t: 'acerto', x: f.ax, z: f.az, nv: f.nv, q: f.q }); if (J.fim) break; } } J.voo = J.voo.filter(f => f.k < 1 && !f.v.morto);
      if (J.passos === Math.round(TROLL.solta / DT)) J.ev.push({ t: 'solta' }); if (J.passos === Math.round((J.manha - 60) / DT)) J.ev.push({ t: 'quase' }); if (J.t >= J.manha) acabou();
      for (const p of vz) if (!p.humano || p.bot) if ((p.ia.pensa -= DT) <= 0) { p.ia.pensa = (!contra(p) ? .7 : p.papel === 'elfo' ? [5, 2.8, .7, .3][dif] : [1.3, .7, .45, .2][dif]) * (.7 + rnd() * .6); pensar(p); }
    };
    // resumo da partida num número: duas telas certas dão sempre o mesmo
    J.marca = () => { let h = 7; const m = v => { h = Math.imul(h ^ Math.floor(v * 1000), 16777619) >>> 0; }; for (const p of J.js) { m(p.u.x); m(p.u.z); m(p.u.hp % 1e6); m(p.ouro % 1e6); m(p.madeira % 1e6); } for (const b of J.obras) { m(b.hp % 1e6); m(b.nv + b.tp / 100); } for (const p of J.js) for (const w of p.wisps) { m(w.i * 1000 + w.j + w.nv / 10); m(w.hp); } m(J.preco); return h; };
    return J;
  }
  const Elfos = { novo, MAX_JOGADORES: 12, MAPAS, OBRAS, ELENCO, FORMATOS, WISPS, WISP, ITENS, MAGIAS, TROLL, ENT, HIENA, FADA, TORRE, TIPOS, RAMO, ramosDe, faixaDe, alcDe, PORTE, MADEIRA, VENDA, CORES, DT, L, MATA, ESTRADA, CLAREIRA, TOCA, ARVORE, VE_OBRA, VE_OLHO, VE_BASE, DEGRAU, COR_TROLL, montarMapa };
  if (typeof module !== 'undefined' && module.exports) module.exports = Elfos; else g.Elfos = Elfos;
})(typeof globalThis !== 'undefined' ? globalThis : this);
