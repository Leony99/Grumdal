// Regras do Castle Wars, sem tela. Roda igual no navegador, no servidor e nos testes.
// Todos na sala calculam a mesma partida: aqui só entram + - * / e raiz quadrada, que dão o mesmo resultado em qualquer navegador.
// Nada de Math.random, seno, potência ou hypot neste arquivo.
(g => {
  const DT = .1, CELULA = 3.2, CASTELO_X = 96, VISAO = 9, FRENTE = 14;   // FRENTE: até onde a tropa enxerga tropa e construção, para a frente e para trás; para os lados, enxerga a lane inteira. VISAO: até onde a máquina de cerco prefere construção
  // a base é uma grade em volta do castelo, que ocupa os 3x3 quadros do meio. É do time inteiro: quem constrói primeiro fica com o quadro
  const GRADE = [[3, 3], [17, 13], [17, 24], [17, 32]];   // quadros de comprimento e de largura, por jogadores de cada lado
  const FAIXA = [0, 8, 10, 13];   // metade da largura da lane, também por jogadores: cada tropa segue a sua linha, senão todas se espremem no meio
  // As duas torres iniciais e as seis de cartas são do time todo.
  const visualDefesa = n => n >= 10 ? 5 : n >= 7 ? 4 : n >= 5 ? 3 : n >= 3 ? 2 : 1;
  const MAX_TORRES = 8;
  const GUARDA = { nome: 'Torre da entrada', casa: 1, torre: 1, dano: 46, cad: .8, alc: 18.4, sobe: .4, passo: 5.1, texto: 'Do time, e não pode ser atacada. Fica mais forte a cada nível de Torres.' };
  const INICIO = { ouro: 260, madeira: 60, wisps: 1 };
  // o diferencial de cada raça: o do castelo vale para a tropa do time todo; o das torres, só para as torres da entrada
  const VOTO = 30, BONUS = {
    humano: { castelo: { nome: 'Muralha Real', curto: '+7% de vida', texto: 'A tropa do time nasce com 7% mais vida.', b: { vida: .07 } }, torres: { nome: 'Torres de Vigia', curto: '+3 de alcance', texto: 'As torres atiram mais longe.', d: { alc: 21.4 } } },
    orc: { castelo: { nome: 'Fortaleza da Horda', curto: '+7% de dano', texto: 'A tropa do time nasce com 7% mais dano.', b: { dano: .07 } }, torres: { nome: 'Torres de Machados', curto: 'atiram 28% mais rápido', texto: 'As torres não param de jogar machado.', d: { cad: .625 } } },
    morto: { castelo: { nome: 'Necrópole', curto: '8% levantam', texto: '8% da tropa do time levanta uma vez, com metade da vida.', b: { volta: .08 } }, torres: { nome: 'Obeliscos Gelados', curto: 'inimigo 30% mais lento', texto: 'O tiro das torres deixa o inimigo mais lento por 2 s.', d: { atq: 'magia', lento: .3 } } },
    elfo: { castelo: { nome: 'Árvore-Mãe', curto: '+1 de madeira/s', texto: 'Cada jogador do time ganha 1 de madeira por segundo.', b: { madeira: 1 } }, torres: { nome: 'Torres dos Arqueiros', curto: 'dois alvos por vez', texto: 'Cada tiro acerta mais um inimigo, com 60% do dano.', d: { duplo: .6 } } },
    anao: { castelo: { nome: 'Salão do Tesouro', curto: '+0,8 de ouro/s', texto: 'Cada jogador do time ganha 0,8 de ouro por segundo.', b: { ouro: .8 } }, torres: { nome: 'Torres de Canhão', curto: '+70% de dano, mais lentas', texto: 'Tiro bem mais forte, um pouco mais devagar.', d: { atq: 'cerco', dano: 78, cad: 1.08 } } },
    demonio: { castelo: { nome: 'Cidadela do Purgatório', curto: 'reforços 12% mais rápidos, um pouco mais fracos', texto: 'A tropa do time nasce 12% mais rápido, com 5% menos vida e 3% menos dano.', b: { nasce: .12, vida: -.05, dano: -.03 } }, torres: { nome: 'Torres de Fogo', curto: 'muitos tiros fracos, em área', texto: 'As torres atiram 60% mais rápido, com 35% menos dano. Cada tiro explode e pega em quem está em volta.', d: { atq: 'magia', area: 2, dano: 30, cad: .5 } } },
    goblin: { castelo: { nome: 'Banco dos Goblins', curto: '+15% de ouro por abate', texto: 'Cada abate do time paga 15% mais ouro.', b: { premio: .15 } }, torres: { nome: 'Torres Gananciosas', curto: '+50% de ouro nos abates', texto: 'O que as torres derrubam paga 50% mais ouro.', d: { ganho: .5 } } },
    troll: { castelo: { nome: 'Toca do Rei Troll', curto: 'recupera 0,9% de vida/s', texto: 'A tropa do time recupera 0,9% da vida por segundo.', b: { regen: .009 } }, torres: { nome: 'Totens da Serpente', curto: 'envenenam', texto: 'O tiro das torres envenena: 8 de dano por segundo, por 4 s.', d: { veneno: 8 } } },
    mino: { castelo: { nome: 'Labirinto Ancestral', curto: '+6% de golpe dobrado', texto: 'A tropa do time tem mais 6% de chance de bater dobrado.', b: { critico: .06 } }, torres: { nome: 'Torres de Pedra', curto: '1 em 4 atordoa', texto: 'Um em cada 4 tiros das torres atordoa por 0,8 s.', d: { atordoa: .25 } } },
    anjo: { castelo: { nome: 'Cidadela do Sol', curto: '+12% de vida e +9% de dano, reforços 7% mais lentos', texto: 'A tropa do time nasce com 12% mais vida e 9% mais dano, mas 7% mais devagar.', b: { vida: .12, dano: .09, nasce: -.07 } }, torres: { nome: 'Luz da Aurora', curto: 'poucos tiros, com o dobro da força', texto: 'As torres atiram mais devagar, mas cada raio causa mais que o dobro do dano e vai 2 passos mais longe.', d: { atq: 'magia', alc: 20.4, dano: 100, cad: 1.55 } } }
  };
  const RENDA = { base: 3.4, mercado: 2, wisp: .8 };   // por segundo
  const PREMIO = .05;   // parte do preço da construção que cada tropa morta paga a quem a derrubou
  const WISP = { nome: 'Trabalhador', texto: 'Colhe madeira sozinho nas árvores em volta da base, até o fim da partida.', max: 24, custo: n => [70 + (n - 1) * 25, 0] };
  // níveis das construções. vida e dano: quanto a tropa ganha ao passar de um para o outro; torre: vezes o dano; efeito: vezes o que as outras fazem
  const NIVEL = { max: 5, vida: [1.4, 1.4, 1.25, 1.25], dano: [1.3, 1.3, 1.2, 1.2], torre: [1, 1.6, 2.4, 3.1, 3.9], efeito: [1, 1.25, 1.5, 1.75, 2], ouro: .55, madeira: .8 }, VENDA = .5;
  const passoNv = (l, nv) => l[Math.min(l.length, nv) - 1], vezes = (l, nv) => { let v = 1; for (let i = 1; i < nv; i++) v *= passoNv(l, i); return v; }, efeito = b => NIVEL.efeito[b.nv - 1];
  const FURIA = 780, FIM = 1200;   // segundos: quando os castelos ficam frágeis e quando começam a ruir

  /* ---- quem bate bem em quem ---- */
  const ATAQUES = { corte: 'Corte', furo: 'Flecha', magia: 'Magia', cerco: 'Cerco' }, ARMADURAS = { leve: 'Leve', media: 'Média', pesada: 'Pesada', predio: 'Construção' };
  const MULT = {
    corte: { leve: 1, media: 1.5, pesada: .75, predio: .6 }, furo: { leve: 1.6, media: .75, pesada: .65, predio: .35 },
    magia: { leve: .9, media: .8, pesada: 1.6, predio: .35 }, cerco: { leve: .7, media: .6, pesada: .8, predio: 2.2 }
  };

  /* ---- tropas: custo da construção, t = segundos entre uma leva e outra, q = quantos por leva ---- */
  const T = (nome, custo, t, vida, dano, cad, alc, vel, atq, arm, texto, o = {}) => ({ nome, custo, t, vida, dano, cad, alc, vel, atq, arm, texto, q: 1, r: .55, ...o });
  const RACAS = {
    humano: { nome: 'Humanos', um: 'Humano', frase: 'Equilibrados, com cura e cavalaria.', cor: '#5b8fd6', tropas: {
      recruta: T('Recruta', 100, 15, 207, 13.4, 1.1, 1, 3.8, 'corte', 'media', 'O escudo segura metade do dano de flecha.', { escudo: .5 }),
      arqueiro: T('Arqueiro', 120, 16, 96, 16.6, 1.3, 8.5, 3.8, 'furo', 'leve', 'Atira de longe e acerta quem voa.'),
      clerigo: T('Clérigo', 160, 22, 126, 10, 1.4, 7, 3.7, 'magia', 'leve', 'Cura o aliado mais ferido por perto.', { cura: 24 }),
      cavaleiro: T('Cavaleiro', 220, 22, 360, 25, 1.2, 1.3, 5.6, 'corte', 'pesada', 'A primeira pancada bate dobrado.', { carga: 2.2, r: .8 }),
      trabuco: T('Trabuco', 240, 30, 170, 50, 3, 13, 2.8, 'cerco', 'pesada', 'Derruba construção de longe e acerta em área.', { area: 2.2, r: .95 }),
      grifo: T('Grifo', 270, 26, 285, 29, 1.3, 3.5, 5, 'magia', 'leve', 'Voa: só tropa de longe, torre e voador acertam.', { voa: 1, r: .8 }),
      titan: T('Titã de Aço', 600, 40, 1850, 58, 1.5, 1.6, 3.2, 'corte', 'pesada', 'Armadura viva. O escudo segura metade do dano de flecha, e cada golpe acerta em volta.', { escudo: .5, area: 1.8, r: 1.25, grande: 1 })
    } },
    orc: { nome: 'Orcs', um: 'Orc', frase: 'Força bruta. Quanto mais feridos, mais rápido batem.', cor: '#6f9a35', tropas: {
      bruto: T('Bruto', 110, 15, 209, 13.2, 1.1, 1, 3.9, 'corte', 'media', 'Bate mais rápido quando está ferido.', { furia: .7 }),
      cacador: T('Caçador', 120, 16, 109, 14, 1.2, 7.5, 3.9, 'furo', 'leve', 'Atira de longe e também se enfurece.', { furia: .5 }),
      lobo: T('Lobo de Guerra', 130, 14, 160, 13.7, .8, 1.1, 6.4, 'corte', 'leve', 'Corre e chega primeiro na briga.', { r: .65 }),
      xama: T('Xamã', 180, 22, 138, 21, 1.6, 7, 3.7, 'magia', 'leve', 'O raio pula para mais dois inimigos.', { corrente: 2 }),
      ogro: T('Ogro', 260, 26, 485, 33, 1.6, 1.4, 3.5, 'corte', 'pesada', 'Cada golpe acerta todo mundo em volta.', { area: 1.9, r: .9 }),
      catapulta: T('Catapulta', 240, 30, 180, 50, 3, 13, 2.8, 'cerco', 'pesada', 'Derruba construção de longe e acerta em área.', { area: 2.2, r: .95 }),
      mamute: T('Mamute de Guerra', 600, 40, 1850, 66, 1.9, 1.6, 4.2, 'corte', 'pesada', 'A primeira investida bate 2,5 vezes mais forte, e as presas varrem quem está em volta.', { carga: 2.5, area: 2, r: 1.3, grande: 1 })
    } },
    morto: { nome: 'Mortos-vivos', um: 'Morto-vivo', frase: 'Muitos, baratos e teimosos: caem e levantam.', cor: '#e2dcc0', tropas: {
      esqueleto: T('Esqueletos', 95, 15, 84, 8.6, 1, 1, 4, 'corte', 'leve', 'Vêm em dupla. Metade levanta uma vez.', { q: 2, revive: .5, r: .48 }),
      carnical: T('Carniçal', 125, 15, 162, 13.6, .95, 1, 5, 'corte', 'media', 'Recupera vida com metade do dano que causa.', { roubo: .5 }),
      necromante: T('Necromante', 190, 24, 115, 15.5, 1.6, 7.5, 3.6, 'magia', 'leve', 'Chama um esqueleto de tempos em tempos.', { invoca: 'esqueleto', invocaT: 10 }),
      morcego: T('Morcegos', 170, 19, 88, 10, .9, 1.4, 5.8, 'corte', 'leve', 'Dupla voadora que suga vida.', { q: 2, voa: 1, roubo: .4, r: .5 }),
      aberracao: T('Aberração', 260, 27, 500, 23, 1.4, 1.3, 3.3, 'corte', 'pesada', 'O corte envenena por 4 s.', { veneno: 9, r: .95 }),
      lancaossos: T('Lança-Ossos', 235, 30, 165, 42, 3, 13, 2.8, 'cerco', 'pesada', 'Derruba construção de longe e acerta em área.', { area: 2.2, r: .95 }),
      dracolich: T('Dragão de Ossos', 620, 40, 950, 39, 1.6, 5.5, 4.2, 'magia', 'media', 'Voa e sopra gelo em área, que deixa o inimigo mais lento.', { voa: 1, area: 2, lento: .35, r: 1.2, grande: 1 })
    } },
    elfo: { nome: 'Elfos', um: 'Elfo', frase: 'Rápidos e de longo alcance, mas frágeis.', cor: '#eebb45', tropas: {
      lamina: T('Lâmina Lunar', 115, 15, 171, 14.9, .9, 1, 4.6, 'corte', 'media', 'Escapa de 1 em cada 4 golpes.', { esquiva: .25 }),
      arqueira: T('Arqueira', 135, 16, 95, 17.1, 1.25, 10, 4.1, 'furo', 'leve', 'O maior alcance entre os arqueiros.'),
      druida: T('Druida', 170, 22, 125, 11, 1.4, 7, 3.9, 'magia', 'leve', 'Cura e prende: o alvo anda mais devagar.', { cura: 19, lento: .3 }),
      pantera: T('Pantera', 145, 15, 194, 16, .85, 1.1, 6.8, 'corte', 'leve', 'Um em cada 4 golpes bate dobrado.', { critico: .25, r: .65 }),
      ent: T('Ent', 270, 28, 560, 34, 1.8, 1.6, 3, 'cerco', 'pesada', 'Árvore que anda. Esmaga construções.', { area: 1.6, r: 1.05 }),
      fada: T('Dragão-Fada', 220, 23, 202, 23.5, 1.3, 5.5, 5, 'magia', 'leve', 'Voa e cospe magia de longe.', { voa: 1, r: .65 }),
      cervo: T('Cervo Ancestral', 600, 40, 1450, 49, 1.1, 1.5, 5.2, 'corte', 'media', 'Quem anda perto dele recupera 1,5% da vida por segundo, e a galhada acerta em volta.', { aura: 'vida', auraV: .015, area: 1.5, r: 1.15, grande: 1 })
    } },
    anao: { nome: 'Anões', um: 'Anão', frase: 'Armadura pesada, pólvora e máquinas.', cor: '#d9681d', tropas: {
      guardiao: T('Guardião', 120, 16, 254, 13.5, 1.2, 1, 3.4, 'corte', 'pesada', 'Lento e duro de derrubar.'),
      fuzileiro: T('Fuzileiro', 140, 17, 127, 28.5, 2, 9.5, 3.5, 'furo', 'media', 'Um tiro forte de cada vez.'),
      dinamiteiro: T('Dinamiteiro', 130, 17, 175, 150, .5, 1, 4.9, 'cerco', 'leve', 'Corre e explode no inimigo ou na construção.', { explode: 1, area: 2.6 }),
      runista: T('Runista', 175, 22, 168, 21, 1.6, 7, 3.5, 'magia', 'media', 'Um em cada 4 raios atordoa.', { atordoa: .25 }),
      canhao: T('Canhão', 250, 30, 195, 50, 3, 13, 2.7, 'cerco', 'pesada', 'Derruba construção de longe e acerta em área.', { area: 2.2, r: .95 }),
      giro: T('Girocóptero', 240, 24, 236, 16, .8, 6, 5, 'furo', 'media', 'Voa e metralha.', { voa: 1, r: .75 }),
      tanque: T('Tanque a Vapor', 620, 40, 1700, 115, 2.4, 8, 2.8, 'cerco', 'pesada', 'O canhão acerta em área de longe, e o casco aguenta quase tudo.', { area: 2.2, r: 1.25, grande: 1 })
    } },
    demonio: { nome: 'Demônios', um: 'Demônio', frase: 'Uma horda em brasa. Fracos sozinhos, sem fim juntos.', cor: '#c4352c', tropas: {
      diabrete: T('Diabretes', 110, 16, 56, 6.6, 1.2, 5.5, 4.2, 'magia', 'leve', 'Quatro por vez. Jogam fogo de perto.', { q: 4, r: .42 }),
      cao: T('Cão Infernal', 135, 15, 112, 7.6, .85, 1.1, 6.2, 'corte', 'leve', 'Caça em dupla, e a mordida queima por 4 s.', { q: 2, veneno: 4, r: .6 }),
      guarda: T('Guarda do Purgatório', 165, 18, 178, 12.2, 1.2, 1.1, 3.8, 'corte', 'pesada', 'Dupla que segura a linha de frente.', { q: 2, r: .58 }),
      bruxa: T('Bruxa do Fogo', 190, 23, 74, 12.8, 1.7, 7.5, 3.7, 'magia', 'leve', 'Dupla que joga bolas de fogo em área.', { q: 2, area: 2 }),
      gargula: T('Gárgula', 200, 21, 152, 12.2, 1.1, 1.4, 5.3, 'corte', 'media', 'Voa em dupla e ataca de perto.', { q: 2, voa: 1, r: .65 }),
      infernal: T('Infernal', 280, 29, 485, 33.5, 1.8, 1.5, 3.2, 'cerco', 'pesada', 'Rocha em chamas. Esmaga construções em área.', { area: 1.9, r: 1 }),
      cerbero: T('Cérbero', 600, 40, 1450, 47, 1, 1.5, 5, 'corte', 'media', 'As três cabeças mordem todos em volta, e a mordida queima por 4 s.', { area: 1.8, veneno: 18, r: 1.25, grande: 1 })
    } },
    goblin: { nome: 'Goblins', um: 'Goblin', frase: 'Baratos, ladrões e barulhentos. O que não roubam, explodem.', cor: '#b9c43c', tropas: {
      trombadinha: T('Trombadinhas', 105, 15, 107, 9.4, .9, 1, 4.8, 'corte', 'leve', 'Vêm em dupla. O abate deles paga 50% mais ouro.', { q: 2, ladrao: .5, r: .45 }),
      estilingue: T('Estilingueiro', 115, 15, 104, 14.8, 1, 7.5, 4.2, 'furo', 'leve', 'Atira rápido e corre bem.'),
      jogabomba: T('Joga-Bomba', 150, 18, 139, 39, 2, 5, 4, 'cerco', 'leve', 'A bomba acerta em área e castiga construção.', { area: 1.7, estouro: 1 }),
      alquimista: T('Alquimista', 180, 22, 133, 16.4, 1.6, 6.5, 3.9, 'magia', 'leve', 'O frasco envenena todo mundo em volta do alvo.', { area: 1.7, veneno: 7 }),
      javali: T('Javali Montado', 190, 20, 322, 22.5, 1.1, 1.2, 5.8, 'corte', 'media', 'A primeira chifrada bate dobrado.', { carga: 2, r: .75 }),
      balao: T('Balão-Bomba', 260, 27, 268, 45.5, 2.2, 2.5, 4, 'cerco', 'leve', 'Voa devagar e solta bomba em cima da base.', { voa: 1, area: 2, estouro: 1, r: .85 }),
      broca: T('Broca Gigante', 580, 40, 1650, 87, 1.3, 1.5, 3.4, 'cerco', 'pesada', 'Fura muralha, tropa e o que mais houver. Quando quebra, explode.', { area: 1.6, estoura: .12, r: 1.25, grande: 1 })
    } },
    troll: { nome: 'Trolls', um: 'Troll', frase: 'Pacientes: a ferida fecha sozinha enquanto a briga demora.', cor: '#3f86ad', tropas: {
      brigao: T('Brigão', 115, 15, 210, 14.6, 1.1, 1, 4, 'corte', 'media', 'Recupera 2% da vida por segundo.', { regen: .02 }),
      lanceiro: T('Lanceiro', 125, 16, 108, 19.5, 1.45, 8, 4, 'furo', 'leve', 'Joga lança de longe e recupera 2% da vida por segundo.', { regen: .02 }),
      vodu: T('Curandeiro Vodu', 175, 22, 134, 13.5, 1.4, 7, 3.8, 'magia', 'leve', 'Cura o aliado mais ferido, e a maldição corrói o inimigo.', { cura: 18, veneno: 4 }),
      hiena: T('Hiena', 135, 15, 178, 15.3, .85, 1.1, 6.4, 'corte', 'leve', 'Quanto mais ferida, mais rápido morde.', { furia: .5, r: .65 }),
      totem: T('Totem Andante', 265, 28, 530, 32, 1.8, 1.6, 3, 'cerco', 'pesada', 'Esmaga construções e se conserta sozinho.', { area: 1.6, regen: .01, r: 1 }),
      serpente: T('Serpente Alada', 225, 23, 218, 20, 1.25, 5, 5, 'magia', 'leve', 'Voa e cospe veneno.', { voa: 1, veneno: 6, r: .65 }),
      tricorne: T('Três-Chifres', 600, 40, 1600, 48, 1.6, 1.6, 3.8, 'corte', 'pesada', 'A primeira chifrada bate dobrado, e a ferida fecha sozinha: 1,2% da vida por segundo.', { carga: 2, regen: .012, area: 1.6, r: 1.3, grande: 1 })
    } },
    mino: { nome: 'Minotauros', um: 'Minotauro', frase: 'Poucos, enormes e caros. Um golpe acerta vários.', cor: '#8a5533', tropas: {
      machadeiro: T('Machadeiro', 165, 19, 310, 21, 1.3, 1.2, 3.8, 'corte', 'media', 'Cada golpe acerta em volta.', { area: 1.5, r: .75 }),
      arremessador: T('Arremessador', 155, 18, 158, 25.5, 1.7, 7, 3.6, 'furo', 'media', 'Joga machado de longe e aguenta pancada.', { r: .65 }),
      anciao: T('Ancião', 185, 23, 170, 15, 1.6, 7, 3.5, 'magia', 'leve', 'Cura, e 1 em cada 5 raios atordoa.', { cura: 20, atordoa: .2, r: .65 }),
      touro: T('Touro Bravo', 170, 18, 240, 16.5, 1, 1.2, 6.4, 'corte', 'media', 'Dispara, e a primeira chifrada bate 2,5 vezes mais forte.', { carga: 2.5, r: .8 }),
      couracado: T('Couraçado', 210, 22, 415, 19.5, 1.3, 1.1, 3.3, 'corte', 'pesada', 'O escudo segura metade do dano de flecha.', { escudo: .5, r: .8 }),
      ariete: T('Aríete', 240, 29, 420, 58, 2.4, 1.4, 3, 'cerco', 'pesada', 'Encosta na construção e derruba.', { r: 1 }),
      talos: T('Colosso do Labirinto', 650, 42, 2150, 82, 2.2, 1.8, 2.7, 'corte', 'pesada', 'Estátua viva. Cada golpe acerta em volta, e 1 em cada 3 atordoa.', { area: 2.2, atordoa: .33, r: 1.3, grande: 1 })
    } },
    anjo: { nome: 'Anjos', um: 'Anjo', frase: 'Poucos combatentes de elite. Cada reforço demora mais a chegar.', cor: '#efc16f', tropas: {
      vigia: T('Vigia', 120, 19, 286, 18, 1.2, 1.1, 3.8, 'corte', 'media', 'O escudo reduz o dano de flechas em 25%.', { escudo: .25 }),
      arqceleste: T('Arqueiro Celeste', 155, 22, 134, 20, 1.4, 8, 4, 'furo', 'leve', 'Voa e atinge inimigos em terra e no ar.', { voa: 1 }),
      guardadivino: T('Guarda Divino', 195, 24, 416, 22, 1.35, 1.2, 3.35, 'corte', 'pesada', 'Seu escudo reduz o dano de flechas pela metade.', { escudo: .5, r: .7 }),
      salmista: T('Salmista', 180, 26, 158, 12, 1.5, 7, 3.7, 'magia', 'leve', 'A harpa recupera 30 de vida do aliado mais ferido por perto a cada 1,6 s.', { cura: 30 }),
      balista: T('Balista', 250, 32, 196, 60, 3, 13, 2.9, 'cerco', 'pesada', 'Dispara de longe e atinge os inimigos próximos ao impacto.', { area: 1.8, r: .95 }),
      pegaso: T('Cavaleiro de Pégaso', 285, 30, 373, 32, 1.45, 1.5, 5.4, 'corte', 'media', 'Voa e causa 80% mais dano na primeira investida.', { voa: 1, carga: 1.8, r: .85 }),
      serafim: T('Serafim', 650, 46, 2130, 85, 1.85, 1.8, 3.25, 'corte', 'pesada', 'Colosso terrestre. Sua espada de duas mãos atinge todos em volta.', { area: 2.3, grande: 1, r: 1.3 })
    } }
  };
  /* ---- heróis: três por raça. Cada um sai do seu altar, é um só em campo e volta algum tempo depois de cair ----
     magia: solta sozinho a cada cd segundos. area: d de dano em volta do alvo (de longe) ou dele mesmo (de perto); cura: parte da vida dos aliados; grito: aliados batem mais forte e mais rápido por dur segundos; invoca: chama q tropas k */
  const FORCA = { vida: 6, dano: 3.5, magia: 4 };   // quanto o herói, que custa 2.500, vale em vezes os números da lista abaixo
  const H = (nome, vida, dano, cad, alc, vel, atq, arm, texto, magia, o = {}) => ({ ...T(nome, 2500, 40, vida * FORCA.vida, dano * FORCA.dano, cad, alc, vel, atq, arm, texto, o), heroi: 1, r: .85, ...o, ...(o.veneno && { veneno: o.veneno * FORCA.dano }), magia: { ...magia, ...(magia.tipo === 'area' && { d: magia.d * FORCA.magia }), ...(magia.veneno && { veneno: magia.veneno * FORCA.dano }) } });
  const HEROIS = {
    humano: { marechal: H('Marechal', 1250, 42, 1.2, 1.4, 4, 'corte', 'pesada', 'Vai na frente com o estandarte, e a espada corta quem está em volta.', { nome: 'Ordem de Carga', tipo: 'grito', cd: 14, raio: 8, v: .25, dur: 5, texto: 'os aliados em volta batem 25% mais forte e mais rápido por 5 s' }, { area: 1.5 }), arquimaga: H('Arquimaga', 1000, 58, 1.5, 7.5, 3.8, 'magia', 'leve', 'Congela o campo de longe.', { nome: 'Nevasca', tipo: 'area', cd: 11, raio: 3.4, d: 85, lento: .5, texto: 'gelo em área que deixa lento' }), paladino: H('Paladino Dourado', 1350, 42, 1.2, 1.5, 3.8, 'corte', 'pesada', 'Quem luta perto dele bate 10% mais forte.', { nome: 'Luz Sagrada', tipo: 'cura', cd: 12, raio: 7, d: .18, texto: 'cura 18% da vida dos aliados em volta' }, { aura: 'dano', auraV: .1, r: 1 }) },
    orc: { duelista: H('Duelista', 1150, 44, .85, 1.3, 4.8, 'corte', 'media', 'Um em cada 4 golpes bate dobrado.', { nome: 'Redemoinho', tipo: 'area', cd: 10, raio: 3, d: 100, texto: 'gira a espada e corta todos em volta' }, { critico: .25 }), vidente: H('Vidente da Tempestade', 980, 51, 1.6, 7, 3.8, 'magia', 'leve', 'O raio pula para mais dois inimigos.', { nome: 'Trovoada', tipo: 'area', cd: 13, raio: 3, d: 70, atordoa: 1, texto: 'raios em área que atordoam' }, { corrente: 2 }), senhor: H('Senhor da Guerra', 1400, 46, 1.2, 1.5, 4, 'corte', 'pesada', 'Quem luta perto dele ataca 10% mais rápido, e o machado corta em volta.', { nome: 'Brado de Guerra', tipo: 'grito', cd: 14, raio: 8, v: .22, dur: 5, texto: 'os aliados em volta batem 22% mais forte e mais rápido por 5 s' }, { aura: 'cad', auraV: .1, area: 1.5, r: 1 }) },
    morto: { semcabeca: H('Cavaleiro sem Cabeça', 1050, 41, 1.1, 1.4, 5.2, 'corte', 'pesada', 'Recupera vida com 20% do dano que causa.', { nome: 'Ceifada', tipo: 'area', cd: 11, raio: 2.8, d: 85, suga: .25, texto: 'corta em volta e recupera um quarto do dano' }, { roubo: .2 }), dama: H('Dama das Almas', 1200, 58, 1.5, 7.5, 3.7, 'magia', 'leve', 'Nunca anda sozinha.', { nome: 'Chamado', tipo: 'invoca', cd: 14, k: 'aberracao', q: 3, texto: 'levanta três aberrações' }), lich: H('Rei Lich', 1200, 56, 1.5, 8, 3.6, 'magia', 'media', 'O golpe de gelo deixa lento.', { nome: 'Morte Gelada', tipo: 'area', cd: 12, raio: 3.2, d: 65, lento: .4, texto: 'gelo em área que deixa lento' }, { lento: .25, r: .95 }) },
    elfo: { guardabosque: H('Guarda do Bosque', 1350, 44, 1.3, 1.5, 4.2, 'corte', 'media', 'Metade cervo, metade floresta.', { nome: 'Raízes', tipo: 'area', cd: 12, raio: 3.6, d: 50, atordoa: 1.6, texto: 'raízes prendem todos em volta' }), cacadora: H('Caçadora da Lua', 1000, 53, 1.1, 9.5, 5, 'furo', 'leve', 'Atira do lombo de uma pantera.', { nome: 'Chuva de Estrelas', tipo: 'area', cd: 11, raio: 3.4, d: 95, texto: 'estrelas caem em área' }), dragao: H('Dragão Esmeralda', 850, 32, 1.5, 5, 4.6, 'magia', 'media', 'Voa: só tropa de longe, torre e voador acertam.', { nome: 'Sopro Ácido', tipo: 'area', cd: 12, raio: 3.2, d: 60, veneno: 12, texto: 'ácido em área que continua corroendo' }, { voa: 1, r: 1.1 }) },
    anao: { martelo: H('Senhor do Martelo', 1400, 43, 1.4, 1.3, 3.5, 'corte', 'pesada', 'Ninguém passa por ele.', { nome: 'Martelada', tipo: 'area', cd: 12, raio: 3.2, d: 55, atordoa: 1, texto: 'racha o chão e atordoa' }), polvora: H('Mestra da Pólvora', 920, 63, 1.9, 9, 3.6, 'furo', 'media', 'Um tiro forte de cada vez.', { nome: 'Barragem', tipo: 'area', cd: 12, raio: 3.4, d: 110, texto: 'foguetes em área' }), golem: H('Golem de Runas', 1650, 48, 1.7, 1.7, 3, 'cerco', 'pesada', 'Lento, enorme e ótimo para derrubar construção.', { nome: 'Terremoto', tipo: 'area', cd: 13, raio: 3.6, d: 60, atordoa: 1, texto: 'o chão treme e atordoa' }, { r: 1.1 }) },
    demonio: { ceifador: H('Ceifador de Almas', 1150, 44, .9, 1.3, 5, 'corte', 'media', 'Recupera vida com 25% do dano que causa.', { nome: 'Dança das Lâminas', tipo: 'area', cd: 10, raio: 2.8, d: 95, texto: 'corta todos em volta' }, { roubo: .25 }), brasas: H('Rainha das Brasas', 920, 47, 1.5, 7.5, 3.8, 'magia', 'leve', 'O fogo dela queima por 4 s.', { nome: 'Chuva de Fogo', tipo: 'area', cd: 12, raio: 3.6, d: 70, veneno: 14, texto: 'fogo em área que continua queimando' }, { veneno: 8 }), lorde: H('Lorde das Chamas', 1050, 36, 1.4, 1.6, 3.7, 'magia', 'pesada', 'Cada golpe queima quem está em volta.', { nome: 'Mar de Chamas', tipo: 'area', cd: 13, raio: 3.2, d: 50, veneno: 9, texto: 'fogo em área que continua queimando' }, { area: 1.6, veneno: 6, r: 1 }) },
    goblin: { barao: H('Barão da Sucata', 1400, 52, 1.1, 1.4, 4.2, 'corte', 'media', 'O abate dele paga o dobro, e a bengala acerta quem está em volta.', { nome: 'Hora Extra', tipo: 'grito', cd: 14, raio: 8, v: .2, dur: 5, texto: 'os aliados em volta batem 20% mais forte e mais rápido por 5 s' }, { ladrao: 1, area: 1.5 }), mecha: H('Piloto de Mecha', 1100, 38, 1.2, 6, 3.6, 'furo', 'pesada', 'Luta de dentro de uma armadura de sucata.', { nome: 'Foguetório', tipo: 'area', cd: 12, raio: 3.2, d: 95, texto: 'foguetes em área' }), trambolho: H('Trambolho', 1400, 44, 1.3, 1.6, 3.6, 'cerco', 'pesada', 'Robô de sucata que explode quando cai.', { nome: 'Curto-circuito', tipo: 'area', cd: 12, raio: 3.2, d: 75, atordoa: .7, texto: 'choque em área que atordoa' }, { estoura: .1, r: 1.05 }) },
    troll: { rubro: H('Troll Rubro', 1120, 39, 1, 1.3, 4.6, 'corte', 'media', 'Quanto mais ferido, mais rápido bate, e os machados cortam em volta.', { nome: 'Sangue Quente', tipo: 'grito', cd: 13, raio: 7, v: .22, dur: 5, texto: 'os aliados em volta batem 22% mais forte e mais rápido por 5 s' }, { furia: .5, regen: .008, area: 1.5 }), mascarado: H('Mascarado', 1050, 48, 1.5, 7.5, 3.9, 'magia', 'leve', 'A maldição corrói o alvo e quem está em volta dele.', { nome: 'Dança da Cura', tipo: 'cura', cd: 11, raio: 7, d: .2, texto: 'cura 20% da vida dos aliados em volta' }, { veneno: 6, area: 1.8 }), reitroll: H('Rei Troll', 1350, 46, 1.2, 1.5, 4, 'corte', 'pesada', 'Quem luta perto dele recupera 1% da vida por segundo.', { nome: 'Ira do Rei', tipo: 'area', cd: 11, raio: 3, d: 90, texto: 'esmaga todos em volta' }, { aura: 'vida', auraV: .01, r: 1 }) },
    mino: { chifre: H('Chefe do Planalto', 1250, 40, 1.5, 1.5, 3.8, 'corte', 'pesada', 'Cada golpe acerta em volta.', { nome: 'Pisão', tipo: 'area', cd: 12, raio: 3.6, d: 65, atordoa: 1.2, texto: 'o chão treme e atordoa' }, { area: 1.6 }), oraculo: H('Oráculo das Estrelas', 1250, 52, 1.6, 7, 3.6, 'magia', 'leve', 'Lê o céu e cuida da manada. A estrela dele acerta em área.', { nome: 'Bênção', tipo: 'cura', cd: 11, raio: 7, d: .18, texto: 'cura 18% da vida dos aliados em volta' }, { atordoa: .15, area: 1.8 }), reimino: H('Rei do Labirinto', 1400, 45, 1.6, 1.6, 3.6, 'corte', 'pesada', 'Ninguém sai do caminho dele a tempo.', { nome: 'Machadada Real', tipo: 'area', cd: 11, raio: 3.4, d: 95, texto: 'varre a linha inteira' }, { r: 1.05 }) },
    anjo: {
      miguel: H('Arcanjo da Justiça', 1340, 43, 1.3, 1.5, 3.9, 'corte', 'pesada', 'Abre caminho com espada e escudo.', { nome: 'Juízo Solar', tipo: 'area', cd: 13, raio: 3.5, d: 76, atordoa: 1.4, texto: 'atinge os inimigos em volta e atordoa por 1,4 s' }, { escudo: .4 }),
      gabriel: H('Arcanjo Mensageiro', 1120, 49, 1.45, 7, 4, 'magia', 'leve', 'Ergue o estandarte para fortalecer a tropa.', { nome: 'Clarim da Aurora', tipo: 'grito', cd: 15, raio: 8, v: .22, dur: 6, texto: 'aliados próximos atacam 22% mais forte e mais rápido por 6 s' }),
      rafael: H('Arcanjo da Cura', 1050, 40, 1.5, 7, 3.8, 'magia', 'leve', 'Recupera a vida de um aliado ferido por perto.', { nome: 'Sopro de Vida', tipo: 'cura', cd: 14, raio: 7, d: .17, texto: 'cura 17% da vida dos aliados em volta' }, { cura: 30 })
    }
  };
  /* ---- construções próprias de cada raça: uma torre e duas que mudam o jeito de jogar ----
     bonus: soma nas contas do jogador. sobe: quanto a próxima fica mais cara. Os outros campos são lidos em casa(), atirador() e cair() */
  const B = (nome, custo, madeira, texto, o) => ({ nome, custo, madeira, texto, casa: 1, vida: 520, max: 2, sobe: [90, 70], ...o }), TO = (nome, texto, dano, cad, alc, atq, o = {}) => ({ nome, custo: 140, madeira: 110, texto, casa: 1, torre: 1, vida: 750, dano, cad, alc, atq, ...o });
  const CASAS = {
    humano: { torre: TO('Torre de Vigia', 'Enxerga e atira mais longe que as outras.', 24, 1, 20.1, 'furo'), capela: B('Capela', 170, 110, 'Cura a tropa e conserta as construções em volta dela.', { cura: .025, raio: 15 }), forja: B('Forja Real', 190, 150, 'Sua tropa nasce com 4% mais dano e 4% mais vida.', { bonus: { dano: .04, vida: .04 } }) },
    orc: { torre: TO('Torre de Machados', 'Joga machado sem parar.', 18, .68, 16.7, 'furo'), tambor: B('Tambor Tribal', 180, 140, 'Sua tropa ataca 14% mais rápido.', { bonus: { cad: .14 } }), saque: B('Acampamento de Saque', 170, 90, 'Cada abate paga 28% mais ouro.', { bonus: { premio: .28 } }) },
    morto: { torre: TO('Obelisco Gelado', 'O raio deixa o inimigo mais lento.', 21, 1, 17.3, 'magia', { lento: .35 }), cripta: B('Cripta', 190, 150, '10% da sua tropa levanta uma vez, com metade da vida.', { bonus: { volta: .1 } }), cemiterio: B('Cemitério', 170, 120, 'A cada 7 tropas suas que caem, um esqueleto sai da terra.', { cova: 7 }) },
    elfo: { torre: TO('Árvore Guardiã', 'Joga pedra e acerta em área.', 40, 1.7, 16.1, 'cerco', { area: 2.2 }), poco: B('Poço da Lua', 180, 120, 'Cura a tropa e conserta as construções em volta dele.', { cura: .025, raio: 15 }), bosque: B('Árvore da Vida', 150, 0, 'Dá 1,4 de madeira por segundo, sem precisar de trabalhador.', { bonus: { madeira: 1.4 }, sobe: [70, 0] }) },
    anao: { torre: TO('Torre de Canhão', 'Tiro pesado, devagar e em área.', 60, 2.5, 17.3, 'cerco', { area: 2.2 }), runas: B('Forja de Runas', 190, 150, 'Sua tropa nasce com 8% mais vida.', { bonus: { vida: .08 } }), fundicao: B('Fundição', 250, 90, 'Derrete o ouro que os outros jogam fora: 2,3 por segundo.', { bonus: { ouro: 2.3 }, sobe: [110, 50] }) },
    demonio: { torre: TO('Torre de Fogo', 'O fogo continua queimando por 4 s.', 20, 1, 16.7, 'magia', { veneno: 7 }), altar: B('Altar de Sangue', 190, 150, 'Os golpes da sua tropa queimam: 5 de dano por segundo, por 4 s.', { bonus: { veneno: 5 } }), portal: B('Portal Infernal', 200, 140, 'Suas tropas nascem 12% mais rápido.', { bonus: { nasce: .12 } }) },
    goblin: { torre: TO('Torre de Foguetes', 'O foguete explode em área.', 32, 1.35, 17.3, 'cerco', { area: 2.4 }), sucata: B('Ferro-Velho', 170, 100, 'Cada tropa sua que cai devolve 1,6% do preço da construção.', { sucata: .016 }), minado: B('Campo Minado', 130, 90, 'Explode quando o inimigo chega perto e se arma de novo em 16 s.', { minado: 330, raio: 4.2, recarga: 16, max: 4, sobe: [40, 30], vida: 700 }) },
    troll: { torre: TO('Totem da Serpente', 'O veneno corrói por 4 s.', 19, .95, 17.3, 'furo', { veneno: 8 }), cabana: B('Cabana Vodu', 190, 150, 'Toda a sua tropa recupera 1,3% da vida por segundo.', { bonus: { regen: .013 } }), fogueira: B('Fogueira Ancestral', 180, 130, 'Sua tropa ataca 12% mais rápido e anda 8% mais rápido.', { bonus: { cad: .12, vel: .08 } }) },
    mino: { torre: TO('Torre de Pedra', 'Um em cada 3 pedregulhos atordoa.', 40, 1.6, 16.7, 'furo', { atordoa: .33 }), labirinto: B('Labirinto', 160, 130, 'Inimigo em volta dele anda 40% mais devagar.', { lerdo: .4, raio: 13, vida: 900 }), arena: B('Arena', 190, 150, 'Mais 8% de chance de a sua tropa bater dobrado.', { bonus: { critico: .08 } }) },
    anjo: { torre: TO('Torre Celeste', 'O cristal dispara luz mágica.', 29, 1.1, 18, 'magia'), portalluz: B('Portal Celeste', 190, 150, 'Sua tropa nasce com 5% mais vida e 4% mais dano.', { bonus: { vida: .05, dano: .04 } }), farol: B('Farol da Aurora', 180, 120, 'Por segundo, cura 2% da vida das tropas e repara 0,8% da vida das construções próximas.', { cura: .02, raio: 15 }) }
  };
  // o nome próprio de cada herói; o que está em HEROIS (Marechal, Lich...) vira o título dele
  const PROPRIO = {
    miguel: 'Miguel', gabriel: 'Gabriel', rafael: 'Rafael', marechal: 'Aldric Valforte', arquimaga: 'Ysolda Verin', paladino: 'Dom Teobaldo', duelista: 'Karzug', vidente: 'Morgrana', senhor: 'Urgosh Punho-Negro', semcabeca: 'Sir Mordrake', dama: 'Velisandra', lich: 'Ozimur',
    guardabosque: 'Cernunel', cacadora: 'Sylwen', dragao: 'Aurithil', martelo: 'Durgan Quebra-Rocha', polvora: 'Helga Pavio-Curto', golem: 'Grumdur', ceifador: 'Xarvok', brasas: 'Ignessa', lorde: 'Malgorath',
    barao: 'Nikko Tostão', mecha: 'Zizi Parafuso', trambolho: 'Cataplof', rubro: "Zul'karu", mascarado: "Jin'mbala", reitroll: "Rakh'tonga", chifre: 'Korram Pisa-Fundo', oraculo: 'Ashani Céu-Claro', reimino: 'Asterok'
  };
  const CURTO = { arqceleste: 'Arqueiro', guardadivino: 'Guarda', pegaso: 'Pégaso', portalluz: 'Portal', cemiterio: 'Cemitério', poco: 'Poço', minado: 'Minas', vidente: 'Vidente', semcabeca: 'Cavaleiro', arquimaga: 'Maga', paladino: 'Paladino', lobo: 'Lobo', senhor: 'Senhor', esqueleto: 'Ossos', necromante: 'Necro', lancaossos: 'Lançador', lamina: 'Lâmina', fada: 'Fada', dragao: 'Dragão', dinamiteiro: 'Dinamite', giro: 'Giro', golem: 'Golem', cao: 'Cão', guarda: 'Guarda', bruxa: 'Bruxa', lorde: 'Lorde', trombadinha: 'Ladrões', estilingue: 'Estilingue', jogabomba: 'Bombas', javali: 'Javali', alquimista: 'Poções', balao: 'Balão', vodu: 'Vodu', totem: 'Totem', serpente: 'Serpente', machadeiro: 'Machado', arremessador: 'Lança', touro: 'Touro', reimino: 'Rei', reitroll: 'Rei', lich: 'Lich', dama: 'Dama', guardabosque: 'Guarda', cacadora: 'Caçadora', martelo: 'Martelo', polvora: 'Pólvora', ceifador: 'Ceifador', brasas: 'Rainha', barao: 'Barão', mecha: 'Mecha', rubro: 'Rubro', chifre: 'Chefe', oraculo: 'Oráculo', titan: 'Titã', mamute: 'Mamute', dracolich: 'Dragão', cervo: 'Cervo', tanque: 'Tanque', cerbero: 'Cérbero', broca: 'Broca', tricorne: 'Chifres', talos: 'Colosso' };   // nome que cabe no botão
  const LISTA = Object.keys(RACAS);
  for (const r in RACAS) { const R = RACAS[r]; R.casas = CASAS[r]; for (const k in R.casas) { const D = R.casas[k]; D.k = k; D.raca = r; D.curto = CURTO[k] || k[0].toUpperCase() + k.slice(1); } R.herois = HEROIS[r]; R.todas = { ...R.tropas, ...R.herois }; for (const k in R.todas) { R.todas[k].k = k; R.todas[k].raca = r; if (CURTO[k]) R.todas[k].curto = CURTO[k]; if (R.todas[k].heroi) { const D = R.todas[k]; D.titulo = D.nome; D.nome = PROPRIO[k]; D.curto = D.nome.split(' ')[0]; } } }
  const COMUNS = {
    mercado: { nome: 'Mercado', casa: 1, custo: 160, madeira: 60, texto: 'Dá ouro o tempo todo. Cada um custa mais que o anterior.', vida: 500, max: 8, sobe: [60, 30] }
  };
  const tObra = D => D.heroi || D.grande ? 6 : 4; const MADEIRA_HEROI = 400, VIDA_PREDIO = 520, CASTELO = { vida: 6500, dano: 34, cad: .9, alc: 12, r: 3.4 };
  /* ---- skill: uma por raça, que vale no campo inteiro e recarrega. nossa: age na tropa do time; as outras, no inimigo.
     O dano é parte da vida de quem apanha, para valer igual no começo e no fim; herói e tropa grande sentem menos (PESO) */
  const SKILL = { cd: 90, primeira: 60 }, PESO = { heroi: .4, grande: .7 };
  const SKILLS = {
    humano: { nome: 'Luz Divina', curto: 'Luz', nossa: 1, cura: .6, dur: 5, texto: 'Cura 60% da vida de toda a tropa do time, que por 5 s não sofre dano nenhum.' },
    orc: { nome: 'Fúria Sangrenta', curto: 'Fúria', nossa: 1, v: .6, dur: 10, texto: 'Por 10 s, toda a tropa do time bate 60% mais forte e 60% mais rápido.' },
    morto: { nome: 'Erguer os Mortos', curto: 'Erguer', nossa: 1, max: 17, vida: 1, v: .3, dur: 20, texto: 'As últimas 17 tropas suas que caíram revivem juntas no seu castelo, com a vida cheia, e partem em grupo. Por 20 s, batem 30% mais forte e mais rápido.' },
    elfo: { nome: 'Ira da Floresta', curto: 'Raízes', golpe: .2, dur: 5, texto: 'Raízes prendem todos os inimigos do campo por 5 s e tiram 20% da vida deles. Herói fica preso metade do tempo.' },
    anao: { nome: 'Barragem', curto: 'Barragem', golpe: .32, tiros: 16, cada: .27, raio: 4.5, cai: .6, texto: '16 obuses caem em cima dos inimigos mais avançados. Cada um tira 32% da vida de quem estiver embaixo.' },
    demonio: { nome: 'Queda dos Infernais', curto: 'Infernais', golpe: .27, q: 3, raio: 3.8, cai: .9, atordoa: 1.5, texto: 'Três Infernais caem do céu em cima dos inimigos: tiram 27% da vida, atordoam por 1,5 s e ficam para lutar.' },
    goblin: { nome: 'Bomba no Bolso', curto: 'Bombas', golpe: .48, perto: .07, max: 18, raio: 3, cai: 2, texto: 'Põe uma bomba em até 18 inimigos. Em 2 s ela tira 48% da vida de quem a carrega e 7% de quem estiver perto. Juntos, explodem juntos.' },
    troll: { nome: 'Sangue Ancestral', curto: 'Sangue', nossa: 1, cura: .1, v: .3, dur: 9, texto: 'Por 9 s, toda a tropa do time recupera 10% da vida por segundo e bate 30% mais forte e mais rápido.' },
    mino: { nome: 'Estouro da Manada', curto: 'Manada', golpe: .38, empurra: 6, atordoa: 2.3, vel: 34, texto: 'Uma manada atravessa o campo: tira 38% da vida de todo inimigo no caminho, joga para trás e atordoa por 2,3 s.' },
    anjo: { nome: 'Ascensão', curto: 'Ascensão', nossa: 1, cura: .35, v: .28, dur: 8, texto: 'Cura 35% da vida das tropas do time. Por 8 s elas atacam 28% mais forte e mais rápido.' }
  };
  const PESQUISAS = {
    armas: { nome: 'Ataque', texto: 'Toda a tropa do time causa 8% mais dano. O nível e o preço são do time.', custo: n => [70 + n * 45, 60 + n * 50] },
    couraca: { nome: 'Defesa', texto: 'Toda a tropa do time tem 8% mais vida. O nível e o preço são do time.', custo: n => [70 + n * 45, 60 + n * 50] },
    muralha: { nome: 'Torres', texto: 'Todas as torres da muralha ganham 40% de dano por nível. O castelo ganha 600 de vida e 10% de dano. As cartas dão até ' + (MAX_TORRES - 2) + ' torres extras.', custo: n => [60 + n * 60, 100 + n * 70] }
  };
  /* ---- cartinhas: uma escolha entre três de tempos em tempos. r = raridade, max = quantas vezes a mesma vale ----
     A primeira vem com 1:15 e cada espera cresce 15 s: 3 numa partida de 5 min, 4 numa de 8, 6 numa de 13. */
  const RARIDADES = [['Comum', 52], ['Rara', 29], ['Épica', 13], ['Lendária', 6]], CARTA_1 = 75, CARTA_MAIS = 15;
  const K = (r, nome, texto, max = 9) => ({ r, nome, texto, max });
  const CARTAS = {
    ...Object.fromEntries(RARIDADES.map((_, r) => {
      const n = r + 1, nome = n === 1 ? '1 torre' : n + ' torres';
      return ['sentinela' + n, { ...K(r, '+' + nome, 'Adiciona ' + nome + ' à muralha do time, com todos os upgrades de Torres.', Math.floor((MAX_TORRES - 2) / n)), torres: n }];
    })),
    lamina: K(0, 'Lâmina afiada', 'Sua tropa causa 10% mais dano.'), pele: K(0, 'Pele grossa', 'Sua tropa tem 10% mais vida.'), botas: K(0, 'Botas leves', 'Sua tropa anda 15% mais rápido e tem 5% mais vida.', 4), tambor: K(0, 'Tambor de guerra', 'Sua tropa ataca 12% mais rápido.'),
    bolsa: K(0, 'Bolsa de ouro', 'Ganhe 300 de ouro agora.'), lenha: K(0, 'Pilha de lenha', 'Ganhe 300 de madeira e 120 de ouro agora.'), mineiro: K(0, 'Mineiro', 'Mais 1,5 de ouro por segundo.'), pedreiro: K(0, 'Pedreiro', 'Suas construções têm 40% mais vida, e sua tropa, 8%.', 4),
    sede: K(1, 'Sede de sangue', 'Sua tropa recupera 20% do dano que causa.', 4), premio: K(1, 'Caça-recompensas', 'Cada abate paga 60% mais ouro.', 4), quartel: K(1, 'Quartel apressado', 'Suas tropas nascem 15% mais rápido.', 4), wisp: K(1, 'Ajudantes', 'Ganhe 3 trabalhadores e 100 de ouro.', 4),
    aguia: K(1, 'Olho de águia', 'Quem luta de longe causa 25% mais dano e alcança 1 passo a mais.', 4), escudeiro: K(1, 'Escudeiros', 'Quem luta de perto tem 25% mais vida.', 4), sorte: K(1, 'Golpe de sorte', 'Mais 17% de chance de bater dobrado.', 4), marreta: K(1, 'Marreta', 'Sua tropa causa 80% mais dano em construções e no castelo, e 6% mais no resto.', 4),
    treino: K(2, 'Treino pesado', 'Sua tropa ganha 17% de vida e 17% de dano.'), raiva: K(2, 'Raiva cega', 'Com menos da metade da vida, sua tropa ataca 60% mais rápido.', 3), gelo: K(2, 'Toque gelado', 'Os golpes deixam o inimigo 40% mais lento, e sua tropa causa 15% mais dano.', 2), veneno: K(2, 'Lâmina envenenada', 'Os golpes envenenam: 9 de dano por segundo, por 4 s.', 3),
    leva: K(2, 'Leva dobrada', 'Cada tropa tem 24% de chance de nascer em dobro.', 3), volta: K(2, 'Segunda chance', '50% da sua tropa levanta uma vez, com metade da vida.', 2), obra: K(2, 'Mestre de obras', 'Níveis e pesquisas custam metade.', 1),
    ferro: K(3, 'Exército de ferro', 'Sua tropa ganha 32% de vida e 32% de dano.'), final: K(3, 'Explosão final', 'Sua tropa explode ao morrer e causa 32% da própria vida em volta.', 2), midas: K(3, 'Toque de Midas', 'Ganhe 300 de ouro agora, e todo o seu ouro rende 65% mais.', 2), elite: K(3, 'Tropa de elite', 'Suas tropas nascem um nível acima.', 1), reserva: K(3, 'Fôlego ancestral', 'A skill da sua raça recarrega duas vezes mais rápido, e sua tropa fica com 30% mais vida.', 2)
  };
  const CORES = ['#2f6fe0', '#22a6c9', '#7b5be0', '#d8342c', '#e8822a', '#d13f8c'];
  const NOMES = ['Tonhão', 'Zé Marreta', 'Dona Brasa', 'Tião Barulho', 'Cida Trovão', 'Chico Pancadaria', 'Rita Machado', 'Beto Picareta', 'Nega do Forte', 'Seu Osso', 'Juca Tijolo', 'Vovó Pólvora'];

  // o território do time: quadradinhos de 1,6 com a borda irregular, igual dos dois lados. Toda construção ocupa 2x2; "q" são os cantos onde uma cabe (i para a frente, j para o lado)
  const QUADRO = CELULA / 2, acaso = (a, b) => { let h = Math.imul(a + 71, 374761393) + Math.imul(b + 37, 668265263) | 0; h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; };
  const onda = (x, z) => { const a = Math.floor(x), b = Math.floor(z), u = x - a, v = z - b, p = u * u * (3 - 2 * u), q = v * v * (3 - 2 * v); return (acaso(a, b) * (1 - p) + acaso(a + 1, b) * p) * (1 - q) + (acaso(a, b + 1) * (1 - p) + acaso(a + 1, b + 1) * p) * q; };
  const TERRENO = GRADE.map(([L, A]) => {
    const W = L * 2, H = A * 2, dentro = (i, j) => i >= 0 && j >= 0 && i < W && j < H, castelo = (i, j) => Math.abs(i + .5 - L) < 3 && Math.abs(j + .5 - A) < 3, bruto = new Uint8Array(W * H), cel = new Uint8Array(W * H), ind = new Int32Array(W * H).fill(-1), q = [];
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const u = (i + .5 - L) / L, v = (j + .5 - A) / A, r = u * u * u * u + v * v * v * v; bruto[j * W + i] = r < 1.2 - onda(i / 4.6, j / 4.6) * .8 - onda(i / 2 + 40, j / 2) * .3 || Math.abs(i + .5 - L) < 5 && Math.abs(j + .5 - A) < 5 ? 1 : 0; }
    const fica = new Uint8Array(W * H), pilha = [[L, A]]; fica[A * W + L] = 1; while (pilha.length) { const [i, j] = pilha.pop(); for (const [a, b] of [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]) if (dentro(a, b) && bruto[b * W + a] && !fica[b * W + a]) { fica[b * W + a] = 1; pilha.push([a, b]); } }
    const fora = new Uint8Array(W * H), beira = []; for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) if (!fica[j * W + i] && (!i || !j || i === W - 1 || j === H - 1)) { fora[j * W + i] = 1; beira.push([i, j]); }   // buraco no meio do território vira chão
    while (beira.length) { const [i, j] = beira.pop(); for (const [a, b] of [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]) if (dentro(a, b) && !fica[b * W + a] && !fora[b * W + a]) { fora[b * W + a] = 1; beira.push([a, b]); } } for (let k = 0; k < fica.length; k++) if (!fora[k]) fica[k] = 1;
    for (let j = 0; j < H - 1; j++) for (let i = 0; i < W - 1; i++) { const l = [[i, j], [i + 1, j], [i, j + 1], [i + 1, j + 1]]; if (l.some(([a, b]) => !fica[b * W + a] || castelo(a, b))) continue; ind[j * W + i] = q.length; q.push([i, j]); for (const [a, b] of l) cel[b * W + a] = 1; }
    // em que ordem encher: tropa perto do castelo, torre um pouco à frente (dali ela ainda cobre o castelo), mercado no fundo. Primeiro os lugares que se encaixam sem desperdiçar chão; "solta" traz todos
    const meio = c => [(q[c][0] - L + 1) / 2, (q[c][1] - A + 1) / 2], todos = q.map((_, c) => c), certos = todos.filter(c => q[c][0] % 2 === 0 && q[c][1] % 2 === 0), fila = (l, f) => l.slice().sort((a, b) => f(meio(a)) - f(meio(b)) || a - b), perto = ([i, j]) => i * i + j * j - i * .5;
    return { L, A, W, H, cel, ind, q, tropa: fila(certos, perto), torre: fila(certos, ([i, j]) => Math.abs(i - 5) * 6 + Math.abs(j)), fundo: fila(certos, ([i, j]) => i * 6 + Math.abs(j)), solta: fila(todos, perto) };
  });
  // o que se pode erguer: tropa, construção da raça ou a comum a todas
  const acha = (o, k) => Object.hasOwn(o, k) ? o[k] : null, defDe = (raca, k) => acha(COMUNS, k) || acha(RACAS[raca].todas, k) || acha(RACAS[raca].casas, k);
  // as três tropas mais fortes de cada raça, que são as últimas da lista, também pedem madeira
  const FORTES = 3, lenhaDe = D => { if (D.heroi) return MADEIRA_HEROI; const l = Object.keys(RACAS[D.raca].tropas); return l.indexOf(D.k) < l.length - FORTES ? 0 : Math.round(D.custo * .05) * 5; };
  const custoDe = (raca, k, tem = 0) => { const D = defDe(raca, k); return D.casa ? [D.custo + (D.sobe ? D.sobe[0] * tem : 0), D.madeira + (D.sobe ? D.sobe[1] * tem : 0)] : [D.custo, lenhaDe(D)]; };
  const custoNivel = b => { const [o] = custoDe(b.p.raca, b.k), f = b.p.m.obra; return [Math.round(o * NIVEL.ouro * b.nv * f), Math.round(o * (b.D.heroi ? .2 : b.D.grande ? .5 : NIVEL.madeira) * b.nv * f)]; };   // o preço do herói e da tropa grande já é alto: a lenha pesa menos
  const ondeVai = (raca, k) => { const D = defDe(raca, k); return D.torre || D.minado || D.lerdo ? 'torre' : D.casa ? 'fundo' : 'tropa'; };   // o lugar que combina com ela
  const custoPesq = (p, k) => PESQUISAS[k].custo(p.pesq[k]).map(v => Math.round(v * p.m.obra));

  // jogadores: pessoas na sala, em ordem. lado 0 = esquerda, 1 = direita
  // bots: o computador completa as vagas; sem isso elas ficam vazias, e só um lado sem ninguém ganha um computador
  function novo({ raca = 'humano', n = 1, dif = 1, semente = Math.floor(Date.now() % 1e9), jogadores = [], humano = true, bots = true } = {}) {
    n = Math.max(1, Math.min(3, n)); let s = semente >>> 0 || 1; const HX = GRADE[n][0] * CELULA / 2, HZ = GRADE[n][1] * CELULA / 2, LX = CASTELO_X + HX + 1.6, LZ = HZ + 1.6;
    const rnd = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
    const mistura = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    const J = { t: 0, n, dif, semente, LX, LZ, HX, HZ, bum: [], un: [], predios: [], voo: [], ev: [], fim: null, js: [], castelos: [], guardas: [], magias: [], blocos: [], passos: 0, rnd }; let ids = 1;
    const terra = TERRENO[n], bases = [1, -1].map(dir => ({ casas: Array(terra.q.length).fill(null), tomado: new Uint8Array(terra.W * terra.H), cheia: false, lugares: terra.q.map(([a, b]) => [dir * ((a - terra.L + 1) * QUADRO - CASTELO_X), (b - terra.A + 1) * QUADRO]) }));
    // um lugar serve quando os quatro quadradinhos dele estão livres
    const quatro = c => { const [i, j] = terra.q[c], a = j * terra.W + i; return [a, a + 1, a + terra.W, a + terra.W + 1]; }, livreEm = J.livreEm = (lado, c) => c >= 0 && c < terra.q.length && quatro(c).every(k => !bases[lado].tomado[k]);
    const ocupar = (lado, c, v) => { const B = bases[lado]; for (const k of quatro(c)) B.tomado[k] = v; B.cheia = !terra.solta.some(q => livreEm(lado, q)); }; J.terra = terra; J.cheia = lado => bases[lado].cheia; J.tomado = lado => bases[lado].tomado;
    J.lugarPara = (p, k) => { const l = terra[ondeVai(p.raca, k)].filter(q => livreEm(p.lado, q)); return l.length ? l : terra.solta.filter(q => livreEm(p.lado, q)); };
    const quem = jogadores.length ? jogadores : humano ? [{ nome: 'Você', raca, lado: 0 }] : [];
    // cada um no lado que escolheu, enquanto houver vaga; os outros completam
    const vaga = [0, 0], lugares = Array(n * 2).fill(null); const senta = (q, l) => { if (vaga[l] >= n) l = 1 - l; if (vaga[l] >= n) return; lugares[l * n + vaga[l]++] = q; };
    quem.forEach(q => senta({ ...q, humano: true }, q.lado === 1 ? 1 : 0)); const cabem = vaga.map(q => bots ? n : Math.max(1, q)), nomes = mistura(NOMES.filter(x => !quem.some(q => q.nome === x)));
    for (let i = 0; i < n * 2; i++) {
      if (i % n >= cabem[i < n ? 0 : 1]) continue; const q = lugares[i] || { nome: nomes.pop(), raca: LISTA[Math.floor(rnd() * LISTA.length)] }, lado = i < n ? 0 : 1, dir = lado ? -1 : 1, v = i % n;
      const p = { i: J.js.length, nome: q.nome, raca: RACAS[q.raca] ? q.raca : 'humano', lado, dir, vaga: v, cor: CORES[lado * 3 + v], humano: !!q.humano, bot: false, ouro: INICIO.ouro, madeira: INICIO.madeira, pesq: bases[lado].pesq || (bases[lado].pesq = { armas: 0, couraca: 0, muralha: 0 }), skill: SKILL.primeira, caidos: [], wisps: INICIO.wisps, renda: 0, rendaM: 0, gasto: 0, saque: 0, abates: 0, perdas: 0, fDano: 1, fVida: 1, m: null, cartas: {}, pegou: [], ofertas: [], pegas: 0, revisao: 0, casas: bases[lado].casas, ia: { pensa: 1 + rnd() * 2, plano: null, eco: .55 + rnd() * .6 }, lugares: bases[lado].lugares, ordem: terra };
      J.js.push(p);
    }
    for (const lado of [0, 1]) { const c = { castelo: true, lado, dir: lado ? -1 : 1, x: lado ? CASTELO_X : -CASTELO_X, z: 0, r: CASTELO.r, vida: CASTELO.vida, hp: CASTELO.vida, dano: CASTELO.dano, cad: CASTELO.cad, alc: CASTELO.alc, cd: 0, arm: 'predio', atq: 'furo', ult: -99, muralha: 0 }; J.castelos.push(c);
      const p = { ...J.js.find(p => p.lado === lado), i: -1, nome: 'castelo', cor: CORES[lado * 3], casas: [] };   // dono de mentira, só com a raça e a cor
      c.dono = p; c.porta = c.x + c.dir * (HX + 1.8); c.vao = FAIXA[n] + 2.5; c.torres = 0; c.guarda = GUARDA; c.bonus = {}; c.racas = [...new Set(J.js.filter(p => p.lado === lado).map(p => p.raca))]; c.raca = { castelo: null, torres: null }; c.voto = { castelo: {}, torres: {} }; c.falta = c.racas.length > 1 ? VOTO : 0; murar(c); vigiar(c, 2); if (!c.falta) for (const q of ['castelo', 'torres']) escolher(c, q, c.racas[0]); }
    // o castelo e as torres do time: com uma raça só, já vêm escolhidos; com mais, o time vota
    function escolher(c, q, raca) { c.raca[q] = raca; if (q === 'castelo') c.bonus = BONUS[raca].castelo.b; else { c.guarda = { ...GUARDA, nome: BONUS[raca].torres.nome, texto: BONUS[raca].torres.texto, ...BONUS[raca].torres.d }; for (const g of J.guardas) if (g.lado === c.lado) { g.D = c.guarda; g.dano = c.guarda.dano * (1 + GUARDA.sobe * c.muralha); } } }
    function apurar(c) {   // o mais votado ganha; empate, ou ninguém votar, vai para o sorteio
      for (const q of ['castelo', 'torres']) { const n = c.racas.map(r => Object.values(c.voto[q]).filter(v => v === r).length), m = Math.max(...n), l = c.racas.filter((r, i) => n[i] === m), raca = l[l.length > 1 ? Math.floor(rnd() * l.length) : 0]; escolher(c, q, raca); J.ev.push({ t: 'votou', lado: c.lado, q, raca, sorteio: l.length > 1 }); }
      for (const p of J.js) if (p.lado === c.lado) contas(p);
    }
    J.votando = () => J.castelos.some(c => c.falta > 0);
    function votar(c) {
      const time = J.js.filter(p => p.lado === c.lado); for (const p of time) if ((!p.humano || p.bot) && c.falta < VOTO - 2) for (const q of ['castelo', 'torres']) if (!c.voto[q][p.i] && (rnd() < .03 || c.falta <= VOTO - 4)) c.voto[q][p.i] = c.racas[Math.floor(rnd() * c.racas.length)];
      if (c.falta > 1.5 && time.every(p => c.voto.castelo[p.i] && c.voto.torres[p.i])) c.falta = 1.5; c.falta -= DT; if (c.falta <= 0) { c.falta = 0; apurar(c); }
    }
    // Tangentes às células da base. Cada ala contorna a última fileira
    // de terrenos sem ocupar locais de construção nem fechar a estrada.
    function murar(c) {
      c.muros = []; c.postos = []; c.alas = [];
      for (const s of [-1, 1]) {
        const limites = [0, .35, .75, 1.3, 2.5, 5].map(a => {
          let d = 0;
          for (const [i, j] of terra.q) {
            // O maior contorno dos dois flancos alinha as torres do portão.
            const x = i + 2 - terra.L, z = Math.max(j + 2 - terra.A, terra.A - j);
            d = Math.max(d, (x + a * z) * QUADRO);
          }
          return [a, d + 1.8 * Math.hypot(1, a)];
        });
        const borda = z => Math.min(...limites.map(([a, d]) => d - z * a));
        const fim = Math.min(...limites.slice(1).map(([a, d]) => (d - 3) / a), LZ - .2);
        const pontos = [];
        let dist = 0;
        for (let i = 0; i <= 80; i++) {
          const z = c.vao + (fim - c.vao) * i / 80, x = c.x + c.dir * borda(z);
          if (i) dist += Math.hypot(x - pontos[i-1].x, s*z - pontos[i-1].z);
          pontos.push({ x, z: s*z, dist });
        }
        function em(d) {
          d = Math.max(0, Math.min(dist, d));
          const i = Math.max(1, pontos.findIndex(q => q.dist >= d));
          const a = pontos[i-1], b = pontos[i], t = (d - a.dist) / (b.dist - a.dist);
          return { x: a.x + t*(b.x - a.x), z: a.z + t*(b.z - a.z) };
        }
        c.alas.push({ em, dist, s });
        const n = Math.ceil(dist / 3);
        for (let i = 0; i < n; i++) {
          const a = em(dist * i / n), b = em(dist * (i+1) / n);
          const dx = b.x - a.x, dz = b.z - a.z;
          c.muros.push({ a, dx, dz, x: (a.x+b.x)/2, z: (a.z+b.z)/2 });
        }
        for (let i = 0; i < MAX_TORRES / 2; i++) {
          const d = i * GUARDA.passo, a = em(d - 1.5), b = em(d + 1.5);
          const rot = Math.atan2(c.dir*s*(b.z-a.z), -c.dir*s*(b.x-a.x));
          c.postos[2*i + (s > 0 ? 1 : 0)] = { ...em(d), rot };
        }
        const { x, z } = pontos[0];
        J.blocos.push({ c, s, x0: x - 1.3, x1: x + 1.3, z0: z - 1.3, z1: z + 1.3 });
      }
    }
    function vigiar(c, n) {
      for (let i = 0; i < n && c.torres < MAX_TORRES; i++) {
        const { x, z, rot } = c.postos[c.torres++];
        J.guardas.push({ p: c.dono, k: 'torre', guarda: true, D: c.guarda, x, z, rot,
          dano: c.guarda.dano * (1 + GUARDA.sobe * c.muralha), nv: visualDefesa(c.muralha),
          cd: 0, gasto: 0, lado: c.lado });
      }
    }
    J.meu = J.js.findIndex(p => p.humano); if (J.meu < 0) J.meu = 0;
    const tempo = p => J.castelos[p.lado];

    // o que o jogador tem de bônus: pesquisas e cartinhas somadas
    function contas(p) {
      const c = k => p.cartas[k] || 0; let q = 0, qe = 0; const B = { dano: 0, vida: 0, cad: 0, vel: 0, premio: 0, nasce: 0, volta: 0, critico: 0, veneno: 0, regen: 0, ouro: 0, madeira: 0 }; for (const b of p.casas) if (b && b.p === p) { if (b.k === 'mercado') { q++; qe += efeito(b); } if (b.D.bonus) for (const k in b.D.bonus) B[k] += b.D.bonus[k] * efeito(b); } p.mercados = q; for (const k in J.castelos[p.lado].bonus) B[k] += J.castelos[p.lado].bonus[k];
      const ouro = 1 + .65 * c('midas'); p.m = { vel: 1 + .15 * c('botas') + B.vel, cad: .12 * c('tambor') + B.cad, regen: B.regen, roubo: .2 * c('sede'), premio: ouro * (1 + .6 * c('premio') + B.premio), nasce: 1 + .15 * c('quartel') + B.nasce, longe: 1 + .25 * c('aguia'), alc: c('aguia'), perto: 1 + .25 * c('escudeiro'), critico: .17 * c('sorte') + B.critico, predio: 1 + .8 * c('marreta'), raiva: .6 * c('raiva'), lento: .4 * c('gelo'), veneno: 9 * c('veneno') + B.veneno, leva: .24 * c('leva'), volta: .5 * c('volta') + B.volta, obra: 1 - .5 * c('obra'), final: .32 * c('final'), casa: 1 + .4 * c('pedreiro'), nv: c('elite') };
      p.renda = (RENDA.base + RENDA.mercado * qe + .8 * c('mineiro') + B.ouro) * ouro; p.rendaM = RENDA.wisp * p.wisps + B.madeira;
      p.fDano = (1 + .08 * p.pesq.armas) * (1 + B.dano) * (1 + .1 * c('lamina') + .15 * c('gelo') + .06 * c('marreta') + .17 * c('treino') + .32 * c('ferro')); p.fVida = (1 + .08 * p.pesq.couraca) * (1 + B.vida) * (1 + .1 * c('pele') + .05 * c('botas') + .08 * c('pedreiro') + .17 * c('treino') + .32 * c('ferro') + .3 * c('reserva'));
    }
    const dificuldade = p => dif === 3 && J.js.some(q => q.humano && q.lado === p.lado) ? 1 : dif;
    const folga = p => p.humano && !p.bot || !J.js.some(q => q.humano) ? 1 : [.72, 1, 1.18, 1.75][dificuldade(p)];   // quanto o computador ganha, pela dificuldade
    // quem derruba uma tropa recebe por ela; em time, metade é de quem matou e metade é dividida. Castelo e explosão dividem tudo
    let achado = 0, ladrao = 0;   // quanto a mais o golpe de agora rende, se derrubar alguém
    function premiar(v, p) {
      const time = J.js.filter(q => q.lado !== v.lado), t = v.D.custo * PREMIO / v.D.q * (1 + (v.nv - 1) * .4) * (v.filho ? .3 : 1);
      for (const q of time) { const g = t * ((p ? .5 : 1) / time.length + (q === p ? .5 : 0) + (q === p ? ladrao : 0)) * q.m.premio * (1 + achado) * folga(q); q.ouro += g; q.saque += g; if (g >= .5) J.ev.push({ t: 'premio', p: q, x: v.x, z: v.z, g }); }
    }
    // três cartinhas diferentes: primeiro a sorte diz a raridade, depois qual delas
    const cabe = (p, k) => (CARTAS[k].torres || 0) + tempo(p).torres <= MAX_TORRES;
    function reforcar(p, n) {
      vigiar(tempo(p), n);
      // Outro jogador pode ter uma oferta aberta. Troca só a opção que
      // deixou de caber e invalida cliques enviados antes da mudança.
      for (const q of J.js) if (q.lado === p.lado) for (const o of q.ofertas) {
        for (let i = 0; i < o.length; i++) if (!cabe(q, o[i])) {
          const r = CARTAS[o[i]].r;
          const opcoes = Object.keys(CARTAS).filter(k => !CARTAS[k].torres && !o.includes(k) && (q.cartas[k] || 0) < CARTAS[k].max);
          o[i] = opcoes.find(k => CARTAS[k].r === r) || opcoes[0];
          if (o === q.ofertas[0]) q.revisao++;
        }
      }
    }
    function oferecer(p) {
      const tres = []; while (tres.length < 3) {
        let s = rnd() * 100, r = 0; while (r < 3 && s >= RARIDADES[r][1]) s -= RARIDADES[r++][1];
        const l = Object.keys(CARTAS).filter(k => CARTAS[k].r === r && cabe(p, k) && !tres.includes(k) && (p.cartas[k] || 0) < CARTAS[k].max); if (l.length) tres.push(l[Math.floor(rnd() * l.length)]);
      } p.ofertas.push(tres); J.ev.push({ t: 'oferta', p });
    }
    const quantas = (p, k) => { let q = 0; for (const b of p.casas) if (b && b.p === p && b.k === k) q++; return q; };
    J.js.forEach(contas);
    J.custo = (p, k) => k === 'wisp' ? WISP.custo(p.compras || 1) : Object.hasOwn(PESQUISAS, k) ? custoPesq(p, k) : custoDe(p.raca, k, quantas(p, k)); J.custoNivel = custoNivel; const paga = (p, [o, m]) => { if (p.ouro < o || p.madeira < m) return false; p.ouro -= o; p.madeira -= m; p.gasto += o + m; return true; };
    J.pode = (p, k) => { const c = defDe(p.raca, k); if (!c || J.cheia(p.lado)) return false; if (c.heroi && p.casas.some(b => b && b.p === p && b.k === k)) return false; if (c.heroi && J.un.some(u => u.D === c && u.p === p && !u.morto)) return false; if (c.max && quantas(p, k) >= c.max) return false; return true; };

    /* ---- ordens: a única porta de entrada, conferida aqui dentro. Quem trapaceia no navegador só estraga a própria tela ---- */
    const ordem = J.ordem = (i, m) => {
      const p = J.js[i]; if (!p || J.fim || !m) return false;
      if (J.votando() && m.t !== 'voto' && m.t !== 'bot') return false;
      switch (m.t) {
        case 'constroi': {
          if (typeof m.k !== 'string' || !Number.isInteger(m.c) || m.c < 0 || m.c >= p.casas.length || !livreEm(p.lado, m.c) || !defDe(p.raca, m.k) || !J.pode(p, m.k)) return false;
          const custo = J.custo(p, m.k); if (!paga(p, custo)) return false; const D = defDe(p.raca, m.k), [x, z] = p.lugares[m.c], vida = (D.casa ? D.vida : VIDA_PREDIO + (D.heroi ? 300 : 0)) * p.m.casa;
          const b = { id: ids++, p, k: m.k, c: m.c, D, x, z, r: 1.35, vida, hp: vida, nv: 1, obra: tObra(D), cd: 0, arm: 'predio', gasto: custo[0], lado: p.lado, ult: -99, vivo: true }; p.casas[m.c] = b; ocupar(p.lado, m.c, 1); J.predios.push(b);
          contas(p); J.ev.push({ t: 'constroi', p, b }); return true; }
        case 'evolui': { const b = Number.isInteger(m.c) && p.casas[m.c]; if (!b || b.p !== p || b.nv >= NIVEL.max || !custoNivel(b)) return false; const c = custoNivel(b); if (!paga(p, c)) return false; b.gasto += c[0]; b.nv++; b.vida *= 1.3; b.hp = Math.min(b.vida, b.hp + b.vida * .3); const h = b.heroi; if (h && !h.morto) { const v = passoNv(NIVEL.vida, h.nv), d = passoNv(NIVEL.dano, h.nv); h.nv++; h.vida *= v; h.hp *= v; h.dano *= d; h.fNv *= d; } contas(p); J.ev.push({ t: 'evolui', p, b }); return true; }
        case 'vende': { const b = Number.isInteger(m.c) && p.casas[m.c]; if (!b || b.p !== p) return false; p.ouro += Math.floor(b.gasto * VENDA); tirar(b); J.ev.push({ t: 'vende', p, b }); return true; }
        case 'pesquisa': { if (typeof m.k !== 'string' || !Object.hasOwn(PESQUISAS, m.k)) return false; if (!paga(p, custoPesq(p, m.k))) return false; p.pesq[m.k]++; if (m.k === 'muralha') { const c = tempo(p); c.vida += 600; c.hp += 600; c.dano += CASTELO.dano * .1; c.muralha++; for (const g of J.guardas) if (g.lado === p.lado) { g.dano = g.D.dano * (1 + GUARDA.sobe * c.muralha); g.nv = visualDefesa(c.muralha); } } for (const q of J.js) if (q.lado === p.lado) contas(q); J.ev.push({ t: 'pesquisa', p, k: m.k }); return true; }
        case 'wisp': { if ((p.compras || 1) >= WISP.max || !paga(p, J.custo(p, 'wisp'))) return false; p.compras = (p.compras || 1) + 1; p.wisps++; contas(p); J.ev.push({ t: 'wisp', p }); return true; }
        // q = quantas a pessoa já pegou: dois toques seguidos não gastam a oferta seguinte
        case 'carta': {
          if (!p.ofertas.length || m.q !== p.pegas + p.revisao || ![0, 1, 2].includes(m.i)) return false; const k = p.ofertas.shift()[m.i], antes = p.m.casa; p.pegas++; p.pegou.push(k); p.cartas[k] = (p.cartas[k] || 0) + 1;
          if (CARTAS[k].torres) reforcar(p, CARTAS[k].torres);
          if (k === 'bolsa' || k === 'midas') p.ouro += 300; if (k === 'lenha') { p.madeira += 300; p.ouro += 120; } if (k === 'wisp') { p.wisps += 3; p.ouro += 100; }
          contas(p); if (p.m.casa !== antes) for (const b of p.casas) if (b && b.p === p) { b.vida *= p.m.casa / antes; b.hp *= p.m.casa / antes; } J.ev.push({ t: 'carta', p, k }); return true; }
        case 'skill': { if (J.semSkill(p)) return false; soltar(p); p.skill = SKILL.cd; return true; }
        case 'voto': { const c = tempo(p); if (!(c.falta > 0) || (m.q !== 'castelo' && m.q !== 'torres') || !c.racas.includes(m.raca)) return false; c.voto[m.q][p.i] = m.raca; return true; }
        case 'bot': p.bot = !!m.v; return true;
      }
      return false;
    };
    function tirar(b) { b.vivo = false; J.predios.splice(J.predios.indexOf(b), 1); b.p.casas[b.c] = null; ocupar(b.p.lado, b.c, 0); contas(b.p); }

    /* ---- tropa ---- */
    const dist2 = (a, b) => { const x = a.x - b.x, z = a.z - b.z; return x * x + z * z; };
    function nascer(p, D, x, z, nv, filho) {
      const fv = p.fVida * vezes(NIVEL.vida, nv), fd = p.fDano * vezes(NIVEL.dano, nv), longe = D.alc > 2, vida = D.vida * fv * (longe ? 1 : p.m.perto);
      const u = { id: ids++, p, D, lado: p.lado, x, z, px: x, pz: z, dx: p.dir, dz: 0, nv, vida, hp: vida, dano: D.dano * fd * (longe ? p.m.longe : 1), alc: longe ? D.alc + p.m.alc : D.alc, fNv: fd, r: D.r, arm: D.arm, cd: rnd() * .4, golpe: 0, alvo: null, busca: rnd() * .4, morto: 0, lento: 0, lentoV: 0, veneno: 0, venenoD: 0, venenoP: null, atord: 0, salvo: 0, cresce: 0, usou: false, carga: true, inv: 4, bDano: 0, bCad: 0, bVida: 0, grito: 0, gritoV: 0, cMag: D.magia ? 4 : 0, anda: 0, filho: !!filho, nasc: .4, ult: -99, desvio: rnd() < .5 ? 1 : -1, faixa: filho ? Math.max(-FAIXA[n], Math.min(FAIXA[n], z)) : (z < 0 ? -1 : 1) * Math.sqrt(Math.min(1, Math.abs(z) / HZ)) * FAIXA[n] };
      J.un.push(u); return u;
    }
    J.nascer = nascer;
    function ferir(v, d, p, por, puro) {
      if (v.morto || v.vivo === false || v.salvo > 0 || J.fim) return 0;
      if (por && !puro) { const D = v.D; if (v.lado !== undefined && D && !v.gasto) { if (D.esquiva && rnd() < D.esquiva) { J.ev.push({ t: 'esquiva', x: v.x, z: v.z }); return 0; } if (D.escudo && por.atq === 'furo') d *= 1 - D.escudo; } d *= MULT[por.atq][v.arm]; if (v.arm === 'predio' && p) d *= p.m.predio; if (v.arm === 'predio' && J.t > FURIA) d *= 1 + (J.t - FURIA) / 120; }
      v.hp -= d; v.ult = J.t; if (v.hp > 0) return d;
      if (v.castelo) { v.hp = 0; J.fim = { lado: 1 - v.lado, t: J.t }; J.ev.push({ t: 'castelo', c: v }, { t: 'fim' }); return d; }
      if (v.gasto !== undefined) { v.hp = 0; J.ev.push({ t: 'queda', b: v }); tirar(v); return d; }
      const volta = 1 - (1 - (v.D.revive || 0)) * (1 - v.p.m.volta); if (volta > 0 && !v.usou && rnd() < volta) { v.usou = true; v.hp = v.vida * .5; v.atord = 1; v.veneno = 0; J.ev.push({ t: 'levanta', x: v.x, z: v.z }); return d; }
      v.hp = 0; cair(v, p); return d;
    }

    // o que as construções próprias fazem quando uma tropa do dono cai
    function luto(v) {
      if (v.filho) return; for (const b of v.p.casas) { if (!b || b.p !== v.p || b.obra > 0) continue;
        if (b.D.sucata) v.p.ouro += v.D.custo / v.D.q * b.D.sucata * efeito(b) * folga(v.p);
        if (b.D.cova && (b.covas = (b.covas || 0) + 1) >= b.D.cova + 1 - b.nv) { b.covas = 0; nascer(v.p, RACAS.morto.todas.esqueleto, b.x + v.p.dir * 1.9, b.z, 1, true); J.ev.push({ t: 'invoca', x: b.x + v.p.dir * 1.9, z: b.z }); } }
    }
    function cair(v, p) { v.morto = DT; v.alvo = null; v.p.perdas++; if (v.p.raca === 'morto' && !v.filho && !v.D.heroi) { v.p.caidos.push({ D: v.D, nv: v.nv, x: v.x, z: v.z }); if (v.p.caidos.length > SKILLS.morto.max) v.p.caidos.shift(); } luto(v); if (p) p.abates++; premiar(v, p); if (v.p.m.final) J.bum.push({ p: v.p, x: v.x, z: v.z, d: v.vida * v.p.m.final }); if (v.D.estoura) J.bum.push({ p: v.p, x: v.x, z: v.z, d: v.vida * v.D.estoura }); J.ev.push({ t: 'morte', u: v }); }

    /* grade para achar vizinhos sem comparar todos com todos */
    const LADO = 4, GX = Math.ceil(LX * 2 / LADO) + 2, GZ = Math.ceil(LZ * 2 / LADO) + 2, grade = Array.from({ length: GX * GZ }, () => []);
    const cx = x => Math.max(0, Math.min(GX - 1, Math.floor((x + LX) / LADO) + 1)), cz = z => Math.max(0, Math.min(GZ - 1, Math.floor((z + LZ) / LADO) + 1));
    const perto = (x, z, r, f, rx = r) => { const a = cx(x - rx), b = cx(x + rx), c = cz(z - r), d = cz(z + r); for (let j = c; j <= d; j++) for (let i = a; i <= b; i++) for (const u of grade[j * GX + i]) f(u); };
    const alcanca = (D, v) => !(v.D && v.D.voa && v.gasto === undefined) || D.voa || D.alc > 2 || D.castelo;
    const LADOS = FAIXA[n] * 2 + 3;
    function procurar(u) {
      const D = u.D, V = Math.max(VISAO, u.alc + 1), X = Math.max(FRENTE, u.alc + 1); let m = null, md = 1e9;
      perto(u.x, u.z, LADOS, v => { if (v.lado === u.lado || v.morto || Math.abs(v.x - u.x) > X || !alcanca(D, v)) return; const d = dist2(u, v); if (d < md) { md = d; m = v; } }, X);
      // vai no que estiver mais perto, tropa ou construção (o castelo conta da parede)
      if (!(D.atq === 'cerco' && D.alc > 5)) {
        for (const q of J.predios) if (q.lado !== u.lado && Math.abs(q.x - u.x) <= X && Math.abs(q.z - u.z) <= LADOS) { const d = dist2(u, q); if (d < md) { md = d; m = q; } }
        const c = J.castelos[1 - u.lado]; if (Math.abs(c.x - u.x) <= X + c.r) { const d = Math.max(0, Math.sqrt(dist2(u, c)) - c.r); if (d * d < md) m = c; } return m;
      }
      // máquina de cerco prefere construção ao alcance
      let b = null, bd = 1e9; const V2 = V + 2; for (const q of J.predios) if (q.lado !== u.lado) { const d = dist2(u, q); if (d < V2 * V2 && d < bd) { bd = d; b = q; } }
      const c = J.castelos[1 - u.lado], dc = dist2(u, c), rc = V2 + c.r; if (dc < rc * rc && (dc < bd * 2 || !b)) b = c;
      return b || m;
    }
    function acertar(u, v, x, z) {
      const D = u.D, atk = { atq: D.atq }, p = u.p, M = p.m; let d = u.dano * (1 + u.bDano) * (u.grito > 0 ? 1 + u.gritoV : 1) * (.9 + rnd() * .2);
      if (D.carga && u.carga) { d *= D.carga; u.carga = false; } const sorte = (D.critico || 0) + M.critico; if (sorte && rnd() < sorte) { d *= 2; J.ev.push({ t: 'critico', x, z }); }
      const efeito = (o, f) => { ladrao = D.ladrao || 0; const dado = ferir(o, d * f, p, atk); ladrao = 0; if (!dado || o.gasto !== undefined || o.castelo || o.morto) return dado; const frio = Math.max(D.lento || 0, M.lento), mal = ((D.veneno || 0) + M.veneno) * u.fNv; if (frio) { o.lentoV = Math.max(frio, o.lento > 0 ? o.lentoV : 0); o.lento = 2; } if (mal && (mal >= o.venenoD || o.veneno <= 0)) { o.veneno = 4; o.venenoD = mal; o.venenoP = p; } if (D.atordoa && rnd() < D.atordoa) o.atord = Math.max(o.atord, .9); return dado; };
      let dado = v && !v.morto && v.vivo !== false ? efeito(v, 1) : 0;
      if (D.area) { perto(x, z, D.area + 1, o => { if (o !== v && o.lado !== u.lado && !o.morto && alcanca(D, o)) { const e = D.area + o.r; if ((o.x - x) * (o.x - x) + (o.z - z) * (o.z - z) < e * e) efeito(o, .5); } }); if (D.alc > 5 || D.explode || D.estouro) J.ev.push({ t: 'area', x, z, r: D.area, u }); }
      if (D.corrente && v) { let de = v, ja = [v]; for (let k = 0; k < D.corrente; k++) { let m = null, md = 25; perto(de.x, de.z, 5, o => { if (o.lado === u.lado || o.morto || ja.includes(o)) return; const q = dist2(o, de); if (q < md) { md = q; m = o; } }); if (!m) break; efeito(m, .6); J.ev.push({ t: 'raio', a: [de.x, de.z], b: [m.x, m.z] }); ja.push(m); de = m; } }
      if (dado && (D.roubo || M.roubo)) u.hp = Math.min(u.vida, u.hp + dado * ((D.roubo || 0) + M.roubo));
    }
    // a magia do herói: só gasta quando vale a pena
    function encantar(u) {
      const m = u.D.magia, longe = u.D.alc > 2, v = u.alvo; if (!v || v.morto || v.vivo === false) return false; const R = m.raio * m.raio, c = m.tipo === 'area' && longe ? v : u, l = [];
      if (m.tipo === 'area') {
        if (v.D === undefined || v.gasto !== undefined || dist2(u, v) > (longe ? (u.alc + 1.5) * (u.alc + 1.5) : R)) return false; perto(c.x, c.z, m.raio, o => { if (o.lado !== u.lado && !o.morto && dist2(o, c) < R) l.push(o); }); if (!l.length || (l.length < 2 && v.hp < m.d * u.fNv)) return false; const x = c.x, z = c.z;
        for (const o of l) { const dado = ferir(o, m.d * u.fNv, u.p, { atq: 'magia' }, false); if (m.suga && dado) u.hp = Math.min(u.vida, u.hp + dado * m.suga); if (o.morto) continue; if (m.lento) gelar(o, m.lento, 3); if (m.atordoa) o.atord = Math.max(o.atord, o.D.heroi ? m.atordoa / 2 : m.atordoa); if (m.veneno && (m.veneno * u.fNv >= o.venenoD || o.veneno <= 0)) { o.veneno = 4; o.venenoD = m.veneno * u.fNv; o.venenoP = u.p; } }
        J.ev.push({ t: 'feitico', u, x, z, r: m.raio }); return true;
      }
      if (m.tipo === 'invoca') { const E = RACAS[u.D.raca].todas[m.k]; for (let i = 0; i < m.q; i++) nascer(u.p, E, u.x + u.p.dir * 1.2, Math.max(-LZ, Math.min(LZ, u.z + (i - (m.q - 1) / 2) * 1.1)), u.nv, true); J.ev.push({ t: 'feitico', u, x: u.x, z: u.z, r: 2.2 }); return true; }
      perto(u.x, u.z, m.raio, o => { if (o.lado === u.lado && !o.morto && dist2(o, u) < R) l.push(o); });
      if (m.tipo === 'cura') { if (!l.some(o => o.hp < o.vida * .7)) return false; for (const o of l) o.hp = Math.min(o.vida, o.hp + o.vida * m.d); } else { if (l.length < 3) return false; for (const o of l) gritar(o, m.v, m.dur); }
      J.ev.push({ t: 'feitico', u, x: u.x, z: u.z, r: m.raio }); return true;
    }
    // o segmento passa por dentro do bloco de torres, com a folga f em volta?
    function corta(ax, az, bx, bz, b, f) {
      let a = 0, e = 1; for (const [p, d, lo, hi] of [[ax, bx - ax, b.x0 - f, b.x1 + f], [az, bz - az, b.z0 - f, b.z1 + f]]) { if (Math.abs(d) < 1e-9) { if (p <= lo || p >= hi) return false; continue; } const q = (lo - p) / d, r = (hi - p) / d; a = Math.max(a, Math.min(q, r)); e = Math.min(e, Math.max(q, r)); }
      return e - a > 1e-6;
    }
    const folgaDe = u => Math.min(.8, u.r * .8);
    function andar(u, x, z, vel) {
      // As unidades terrestres saem pelo vão entre as torres.
      if (!u.D.voa) {
        const c = J.castelos[u.lado];
        if ((u.x - c.x) * c.dir > 0 && (u.x - c.porta) * c.dir < 0 &&
            Math.abs(u.z) > c.vao - 2.5 && (x - u.x) * c.dir > 0) {
          x = c.x + c.dir * (HX - 5); z = Math.sign(u.z) * (c.vao - 3);
        }
      }
      // torres da entrada no caminho: mira a quina que dá a volta mais curta
      if (!u.D.voa) for (const b of J.blocos) {
        const f = folgaDe(u); if (Math.max(u.x, x) < b.x0 - f || Math.min(u.x, x) > b.x1 + f || !corta(u.x, u.z, x, z, b, f)) continue; let m = null, md = 1e9; const g = f + .25;
        if (x > b.x0 - g && x < b.x1 + g && z > b.z0 - g && z < b.z1 + g) x = x > u.x ? b.x1 + g : b.x0 - g;   // o destino caiu dentro delas: vale o outro lado
        const Q = [[b.x0 - g, b.z0 - g], [b.x0 - g, b.z1 + g], [b.x1 + g, b.z0 - g], [b.x1 + g, b.z1 + g]], ate = (p, q) => corta(p[0], p[1], q[0], q[1], b, f) ? 1e9 : Math.sqrt((q[0] - p[0]) * (q[0] - p[0]) + (q[1] - p[1]) * (q[1] - p[1])), eu = [u.x, u.z], fim = [x, z];
        for (const q of Q) { const e = ate(eu, q); if (e < .1) continue; let r = ate(q, fim); for (const w of Q) if (w !== q) r = Math.min(r, ate(q, w) + ate(w, fim)); if (e + r < md) { md = e + r; m = q; } }
        if (m) { [x, z] = m; break; }
      }
      let dx = x - u.x, dz = z - u.z; const d = Math.sqrt(dx * dx + dz * dz); if (d < .05) return; dx /= d; dz /= d;
      if (!u.D.voa) { for (const c of J.castelos) { const ax = c.x - u.x, az = c.z - u.z, frente = ax * dx + az * dz; if (u.alvo === c || frente < 0 || frente > 8) continue; const lat = ax * dz - az * dx, larg = c.r + u.r + .3; if (Math.abs(lat) < larg) { const s = Math.abs(lat) < .3 ? u.desvio : lat > 0 ? 1 : -1, k = s * (1 - frente / 9) * 1.4; const nx = dx - dz * k, nz = dz + dx * k, m = Math.sqrt(nx * nx + nz * nz); dx = nx / m; dz = nz / m; } } }
      const p = Math.min(d, vel * DT); u.x += dx * p; u.z += dz * p; u.dx = dx; u.dz = dz; u.anda = 1;
    }
    function tropa(u) {
      u.px = u.x; u.pz = u.z; u.anda = 0; if (u.morto) { u.morto += DT; return; }
      const D = u.D; u.nasc = Math.max(0, u.nasc - DT); u.grito = Math.max(0, u.grito - DT); u.lento = Math.max(0, u.lento - DT); if (!u.lento) u.lentoV = 0;
      u.salvo = Math.max(0, u.salvo - DT); if (u.cresce > 0) { u.cresce -= DT; u.hp = Math.min(u.vida, u.hp + u.vida * SKILLS.troll.cura * DT); }
      if (u.veneno > 0 && !u.salvo) { u.veneno -= DT; u.hp -= u.venenoD * DT; if (u.hp <= 0) { u.hp = .01; ferir(u, 1, u.venenoP, null, true); if (u.morto) return; } }
      if ((D.regen || u.bVida || u.p.m.regen) && u.hp < u.vida) u.hp = Math.min(u.vida, u.hp + u.vida * ((D.regen || 0) + u.bVida + u.p.m.regen) * DT);
      if (u.atord > 0) { u.atord -= DT; u.golpe = 0; return; }
      const ritmo = (1 + u.bCad + (u.grito > 0 ? u.gritoV : 0) + u.p.m.cad + (u.hp < u.vida * .5 ? u.p.m.raiva : 0)) * (D.furia ? 1 + D.furia * (1 - u.hp / u.vida) : 1); u.cd -= DT * ritmo;
      if (D.cura && (u.cCura = (u.cCura || 0) - DT) <= 0) { let m = null, pior = .95; perto(u.x, u.z, 7.5, o => { if (o.lado === u.lado && !o.morto && o !== u) { const f = o.hp / o.vida; if (f < pior && dist2(o, u) < 56) { pior = f; m = o; } } }); if (m) { m.hp = Math.min(m.vida, m.hp + D.cura * u.fNv); u.cCura = 1.6; J.ev.push({ t: 'cura', x: m.x, z: m.z, u }); } else u.cCura = .4; }
      if (D.invoca && (u.inv -= DT) <= 0) { u.inv = D.invocaT; const E = RACAS[D.raca].todas[D.invoca], z = u.z + u.desvio; nascer(u.p, E, u.x + u.p.dir * 1.2, Math.max(-LZ, Math.min(LZ, z)), u.nv, true); J.ev.push({ t: 'invoca', x: u.x + u.p.dir * 1.2, z }); }
      const vale = v => v && !v.morto && v.vivo !== false; if (!vale(u.alvo)) { u.alvo = null; u.golpe = 0; if (u.busca > .1) u.busca = .1; }
      if (u.firme !== u.alvo) u.firme = null;   // quem começou a bater numa construção fica nela até cair
      if ((u.busca -= DT) <= 0 && !u.golpe && !u.firme) { u.busca = .4 + (u.id % 3) * .1; u.alvo = procurar(u); }
      if (D.magia && (u.cMag -= DT) <= 0) u.cMag = encantar(u) ? D.magia.cd : .5;
      const v = u.alvo, vel = D.vel * u.p.m.vel * (1 - u.lentoV);
      if (v) {
        const d = Math.sqrt(dist2(u, v)), al = u.r + v.r + (D.alc > 2 ? u.alc : D.alc * .55);
        if (d <= al || u.golpe) {
          if (v.arm === 'predio' && v.gasto !== undefined || v.castelo) u.firme = v;
          const q = d || 1; u.dx = (v.x - u.x) / q; u.dz = (v.z - u.z) / q;
          if (u.golpe) { if ((u.golpe -= DT * ritmo) <= 0) { u.golpe = 0;
            if (D.explode) { u.hp = 0; acertar(u, v, u.x + u.dx * .6, u.z + u.dz * .6); cair(u, null); }
            else if (D.alc > 2) { const dur = Math.max(DT, d / (D.atq === 'cerco' ? 15 : 24)); J.voo.push({ u, v, x: u.x + u.dx * .5, z: u.z + u.dz * .5, ax: v.x, az: v.z, k: 0, dur, atq: D.atq, voa: !!D.voa, alvoVoa: !!(v.D && v.D.voa && v.gasto === undefined) }); J.ev.push({ t: 'tiro', u }); }
            else if (d < al + 1.2) { J.ev.push({ t: 'golpe', u, x: v.x, z: v.z, pr: v.arm === 'predio' }); acertar(u, v, v.x, v.z); } } }
          else if (u.cd <= 0) { u.cd = D.cad; u.golpe = Math.max(DT, D.cad * .4); }
          return;
        }
        andar(u, v.x, v.z, vel); return;
      }
      u.golpe = 0; const c = J.castelos[1 - u.lado]; andar(u, Math.abs(c.x - u.x) < 14 ? c.x : u.x + u.p.dir * 12, Math.abs(c.x - u.x) < 14 ? 0 : u.z + (u.faixa - u.z) * .28, vel);
    }
    // Desliza ao longo do trecho mais próximo, mantendo a unidade no
    // lado em que estava antes de andar ou de ser empurrada pela tropa.
    function barreira(u) {
      const c = J.castelos[u.x < 0 ? 0 : 1], frente = (u.x - c.x) * c.dir;
      if (frente < 1 || frente > HX + 4 || Math.abs(u.z) < c.vao - 1.5) return;
      let d = .55 + folgaDe(u), melhor = d*d, X, Z, nx, nz;
      for (const m of c.muros) {
        if (Math.abs(u.x - m.x) > 3 || Math.abs(u.z - m.z) > 3) continue;
        const { a, dx, dz } = m, l = dx*dx + dz*dz;
        const t = Math.max(0, Math.min(1, ((u.x-a.x)*dx + (u.z-a.z)*dz) / l));
        const x = a.x+t*dx, z = a.z+t*dz, r = (u.x-x)**2 + (u.z-z)**2;
        if (r >= melhor) continue;
        const lado = (u.px-x)*dz - (u.pz-z)*dx < 0 ? -1 : 1;
        melhor = r; X = x; Z = z; nx = lado*dz/Math.sqrt(l); nz = -lado*dx/Math.sqrt(l);
      }
      if (X !== undefined) { u.x = X + nx*d; u.z = Z + nz*d; }
    }
    function afastar() {
      for (const u of J.un) { if (u.morto) continue; const D = u.D; perto(u.x, u.z, 2.6, o => { if (o.id <= u.id || o.morto || !!o.D.voa !== !!D.voa) return; const m = u.r + o.r; let x = o.x - u.x, z = o.z - u.z; const d2 = x * x + z * z; if (d2 >= m * m) return; let d = Math.sqrt(d2); if (d < .01) { x = .01 * u.desvio; z = .01; d = .0142; } const e = (m - d) * .5, pu = o.r * o.r / (u.r * u.r + o.r * o.r) * e, po = e - pu; x /= d; z /= d; u.x -= x * pu; u.z -= z * pu; o.x += x * po; o.z += z * po; });
        if (!D.voa) for (const c of J.castelos) { const x = u.x - c.x, z = u.z - c.z, m = c.r + u.r * .8, d2 = x * x + z * z; if (d2 < m * m && d2 > .0001) { const d = Math.sqrt(d2); u.x = c.x + x / d * m; u.z = c.z + z / d * m; } }
        u.x = Math.max(-LX + 1, Math.min(LX - 1, u.x)); u.z = Math.max(-LZ + .5, Math.min(LZ - .5, u.z));
        if (!D.voa) barreira(u);
        if (!D.voa) for (const b of J.blocos) { const f = folgaDe(u), l = u.x - b.x0 + f, r = b.x1 + f - u.x, a = u.z - b.z0 + f, e = b.z1 + f - u.z; if (l <= 0 || r <= 0 || a <= 0 || e <= 0) continue; const m = Math.min(l, r, a, e); if (m === a) u.z -= a; else if (m === e) u.z += e; else if (m === l) u.x -= l; else u.x += r; } }
    }
    function gritar(o, v, t) { if (o.grito > 0 && o.gritoV > v) return; o.grito = t; o.gritoV = v; }
    function gelar(o, v, t) { o.lentoV = Math.max(v, o.lento > 0 ? o.lentoV : 0); o.lento = Math.max(o.lento, t); }
    // capela, poço, campo minado e labirinto agem uma vez por segundo
    function casa(b) {
      const D = b.D; if (!(D.cura || D.minado || D.lerdo) || (b.cd -= DT) > 0) return; b.cd = 1; const R = D.raio * D.raio, e = efeito(b);
      if (D.cura) { let q = 0; for (const u of J.un) if (u.lado === b.lado && !u.morto && u.hp < u.vida && dist2(u, b) < R) { u.hp = Math.min(u.vida, u.hp + u.vida * D.cura * e); q++; } for (const c of J.predios) if (c.lado === b.lado && c.obra <= 0 && c.hp < c.vida && dist2(c, b) < R) { c.hp = Math.min(c.vida, c.hp + c.vida * .008 * e); q++; } if (q) J.ev.push({ t: 'bencao', x: b.x, z: b.z }); }
      if (D.lerdo) for (const u of J.un) if (u.lado !== b.lado && !u.morto && dist2(u, b) < R) gelar(u, D.lerdo + .05 * (b.nv - 1), 1.3);
      if (D.minado) { let q = 0; for (const u of J.un) if (u.lado !== b.lado && !u.morto && !u.D.voa && dist2(u, b) < 10) q++; if (!q) { b.cd = .3; return; } for (const u of J.un.slice()) if (u.lado !== b.lado && !u.morto && !u.D.voa && dist2(u, b) < R) ferir(u, D.minado * e, b.p, null, true); b.cd = D.recarga; J.ev.push({ t: 'bum', x: b.x, z: b.z, r: D.raio }); }
    }
    // o tiro da torre leva o efeito da raça
    function acertarTorre(f) {
      const D = f.torre.D || {}, um = (v, k) => { achado = D.ganho || 0; ferir(v, f.dano * k * (.9 + rnd() * .2), f.dono, { atq: f.atq }); achado = 0; if (v.morto) return; if (D.lento) gelar(v, D.lento, 2); if (D.veneno && (D.veneno >= v.venenoD || v.veneno <= 0)) { v.veneno = 4; v.venenoD = D.veneno; v.venenoP = f.dono; } if (D.atordoa && rnd() < D.atordoa) v.atord = Math.max(v.atord, .8); };
      if (!f.v.morto) um(f.v, 1); if (D.area) { perto(f.ax, f.az, D.area + 1, o => { if (o !== f.v && o.lado !== f.torre.lado && !o.morto) { const e = D.area + o.r; if ((o.x - f.ax) * (o.x - f.ax) + (o.z - f.az) * (o.z - f.az) < e * e) um(o, .5); } }); J.ev.push({ t: 'area', x: f.ax, z: f.az, r: D.area, torre: 1 }); }
    }
    const maisPerto = (a, alc, menos) => { let m = null, md = alc * alc; const ve = v => { if (v.lado === a.lado || v.morto || v === menos) return; const d = dist2(a, v); if (d < md) { md = d; m = v; } }; perto(a.x, a.z, alc, ve); return [m, md]; };
    function atirador(a, alc, dano, atq, dono) {   // torres e castelos
      if ((a.cd -= DT) > 0) return; const [m, md] = maisPerto(a, alc, null); if (!m) { a.cd = .2; return; }
      a.cd = a.castelo ? a.cad : a.D.cad; const tiro = (m, md, dano) => J.voo.push({ torre: a, v: m, x: a.x, z: a.z, ax: m.x, az: m.z, k: 0, dur: Math.max(DT, Math.sqrt(md) / 26), atq, dano, dono, alvoVoa: !!m.D.voa }); tiro(m, md, dano);
      if (!a.castelo && a.D.duplo) { const [o, od] = maisPerto(a, alc, m); if (o) tiro(o, od, dano * a.D.duplo); } J.ev.push({ t: 'tiroTorre', x: a.x, z: a.z });
    }

    /* ---- skills das raças ---- */
    const vivos = f => J.un.filter(u => !u.morto && f(u)), golpe = (u, f, p) => ferir(u, u.vida * f * (u.D.heroi ? PESO.heroi : u.D.grande ? PESO.grande : 1), p, null, true), tonto = (u, t) => { if (!u.morto) u.atord = Math.max(u.atord, u.D.heroi ? t / 2 : t); };
    // por que não dá para soltar agora; vazio quando dá
    J.semSkill = p => p.skill > 0 ? 'espera' : p.raca === 'morto' ? p.caidos.length ? '' : 'caidos' : J.un.some(u => !u.morto && (u.lado === p.lado) === !!SKILLS[p.raca].nossa) ? '' : 'alvo';
    // os inimigos mais perto do castelo de quem soltou, que são os que mais ameaçam
    const ameaca = p => { const c = tempo(p); return vivos(u => u.lado !== p.lado).sort((a, b) => dist2(a, c) - dist2(b, c) || a.id - b.id); };
    function soltar(p) {
      const S = SKILLS[p.raca], seus = vivos(u => u.lado === p.lado), l = S.nossa ? seus : ameaca(p); let alvos = l;
      switch (p.raca) {
        case 'humano': for (const u of l) { u.hp = Math.min(u.vida, u.hp + u.vida * S.cura); u.salvo = S.dur; u.veneno = u.atord = u.lento = u.lentoV = 0; } break;
        case 'anjo': for (const u of l) { u.hp = Math.min(u.vida, u.hp + u.vida * S.cura); gritar(u, S.v, S.dur); } break;
        case 'orc': for (const u of l) gritar(u, S.v, S.dur); break;
        case 'troll': for (const u of l) { gritar(u, S.v, S.dur); u.cresce = S.dur; u.veneno = 0; } break;
        case 'morto': { const c = tempo(p), F = 6, z = 4; alvos = p.caidos.map((q, i, l) => { const f = Math.floor(i / F), k = Math.min(F, l.length - f * F); const u = nascer(p, q.D, c.x + p.dir * (c.r + 1.4 + (Math.ceil(l.length / F) - 1 - f) * 2), k > 1 ? ((i % F) / (k - 1) * 2 - 1) * z : 0, q.nv, true); u.hp = u.vida * S.vida; gritar(u, S.v, S.dur); return u; }); p.caidos = []; break; }
        case 'elfo': for (const u of l) { golpe(u, S.golpe, p); tonto(u, S.dur); } break;
        case 'anao': J.magias.push({ k: 'barragem', p, q: S.tiros, t: 0 }); break;
        case 'demonio': for (let i = 0; i < S.q; i++) { const u = l[Math.floor(i * Math.min(l.length, 24) / S.q)]; J.magias.push({ k: 'queda', p, x: u.x, z: Math.max(-LZ + 1, Math.min(LZ - 1, u.z + (l.length < S.q ? (i - 1) * 1.6 : 0))), t: S.cai + i * .25 }); } break;
        case 'goblin': alvos = l.slice(0, S.max); for (const u of alvos) J.magias.push({ k: 'bomba', p, u, x: u.x, z: u.z, t: S.cai }); break;
        case 'mino': J.magias.push({ k: 'manada', p, x: tempo(p).x, t: 1, ja: new Set() }); break;
      }
      J.ev.push({ t: 'skill', p, alvos: alvos.map(u => [u.x, u.z]) });
    }
    // o que ainda está caindo, correndo ou para explodir
    function magia(q) {
      const p = q.p, S = SKILLS[p.raca], area = (x, z, r, f) => { for (const u of vivos(u => u.lado !== p.lado)) { const e = r + u.r, a = u.x - x, b = u.z - z; if (a * a + b * b < e * e) f(u); } };
      if (q.k === 'manada') {
        q.x += p.dir * S.vel * DT; for (const u of vivos(u => u.lado !== p.lado && !q.ja.has(u.id) && (q.x - u.x) * p.dir >= 0)) { q.ja.add(u.id); golpe(u, S.golpe, p); tonto(u, S.atordoa); if (!u.morto) u.x += p.dir * S.empurra * (u.D.heroi ? .4 : 1); J.ev.push({ t: 'atropelo', x: u.x, z: u.z }); }
        if (q.x * p.dir > CASTELO_X + 4) q.t = 0; return;
      }
      q.t -= DT; if (q.t > .0001) { if (q.u && !q.u.morto) { q.x = q.u.x; q.z = q.u.z; } return; }
      if (q.k === 'barragem') { const l = ameaca(p); if (l.length) { const u = l[Math.floor(rnd() * Math.min(10, l.length))]; J.magias.push({ k: 'obus', p, x: u.x, z: u.z, t: S.cai }); } if (--q.q > 0) q.t = S.cada; return; }
      if (q.k === 'bomba') { if (!q.u.morto) golpe(q.u, S.golpe, p); area(q.x, q.z, S.raio, u => { if (u !== q.u) golpe(u, S.perto, p); }); }
      else area(q.x, q.z, S.raio, u => { golpe(u, S.golpe, p); if (S.atordoa) tonto(u, S.atordoa); });
      if (q.k === 'queda') nascer(p, RACAS.demonio.todas.infernal, q.x, q.z, Math.min(NIVEL.max, 1 + Math.floor(J.t / 180)), true);
      J.ev.push({ t: 'estrondo', x: q.x, z: q.z, r: S.raio, k: q.k });
    }

    /* ---- computador: responde ao que o outro lado tem ---- */
    function pensar(p) {
      const I = p.ia, R = RACAS[p.raca], tem = p.casas.filter(b => b && b.p === p), livre = !J.cheia(p.lado), outros = J.predios.filter(b => b.lado !== p.lado && !b.D.casa), c = tempo(p);
      const eu = J.un.filter(u => !u.morto && u.lado === p.lado).length, eles = J.un.filter(u => !u.morto && u.lado !== p.lado && dist2(u, c) < 900);
      if (p.skill <= 0 && rnd() < [.12, .5, 1, 1][p.humano ? 1 : dificuldade(p)]) { const l = J.un.filter(u => !u.morto && u.alvo && (u.lado === p.lado) === !!SKILLS[p.raca].nossa).length; if ((p.raca === 'morto' ? p.caidos.length >= 8 : l >= 4 + J.n * 2) && ordem(p.i, { t: 'skill' })) return; }
      if (p.ofertas.length) { const o = p.ofertas[0], v = o.map(k => CARTAS[k].r + rnd() * 1.6); return ordem(p.i, { t: 'carta', i: v.indexOf(Math.max(...v)), q: p.pegas + p.revisao }); }
      if (!I.plano) {
        const mil = tem.filter(b => !b.D.casa), op = [], poe = (o, v) => { if (v > 0) op.push([o, v * (.7 + rnd() * .6)]); };
        if (livre) for (const k in R.tropas) { const D = R.tropas[k]; let v = 1; const q = mil.filter(b => b.k === k).length; for (const o of outros) v += (MULT[D.atq][o.D.arm] - MULT[o.D.atq][D.arm]) * .25 * (o.D.custo / 150) / Math.max(3, outros.length) * 3; const ar = outros.filter(o => o.D.voa).length; if (ar && (D.alc > 2 || D.voa) && D.atq !== 'cerco') v += .25 * Math.min(3, ar); if (D.atq === 'cerco') v += mil.length > 5 ? .5 : -.7; if (D.cura || D.invoca) v += mil.length > 2 ? .15 : -.5; if (mil.length < 2 && D.custo > 140) v -= .6; if (tem.length > 12) v += D.custo / 400; poe({ t: 'constroi', k }, Math.max(.05, v - q * .28)); }
        const m = p.mercados, w = p.compras || 1; if (livre && m < COMUNS.mercado.max && mil.length * I.eco >= 3 + m * 2.5) poe({ t: 'constroi', k: 'mercado' }, 1.5);
        if (w < WISP.max && mil.length * I.eco >= w * 1.5) poe({ t: 'wisp' }, 1.5);
        if (livre && I.sem !== 'torre' && tem.filter(b => b.k === 'torre').length < (c.hp < c.vida * .6 ? 2 : 1) && mil.length > 3 && c.ult > J.t - 20) poe({ t: 'constroi', k: 'torre' }, 1.1);
        // as próprias da raça entram com a tropa já formada; a segunda, bem depois
        if (livre && mil.length >= 4) for (const k in R.casas) { const D = R.casas[k], q = tem.filter(b => b.k === k).length; if (D.torre || k === I.sem || q >= D.max || q > 0 && mil.length < 8) continue; const base = D.cura || D.minado || D.lerdo; poe({ t: 'constroi', k }, (base ? c.ult > J.t - 40 ? 1.25 : .5 : 1.1) - q * .35); }
        const hs = tem.filter(b => b.D.heroi).length; for (const k in R.herois) if (J.pode(p, k) && mil.length >= [6, 11, 16][hs] && p.ouro + (p.renda + p.saque / (J.t + 1)) * 110 > J.custo(p, k)[0]) poe({ t: 'constroi', k }, 1.7);
        if (mil.length >= 5) for (const b of mil) if (b.nv < NIVEL.max) poe({ t: 'evolui', c: b.c }, .75 + (livre ? 0 : 1) + b.D.custo / 900 - (b.nv - 1) * .2);
        if (!livre) for (const b of tem) if (b.D.casa && b.nv < NIVEL.max) poe({ t: 'evolui', c: b.c }, 1.1 - b.nv * .15);
        if (mil.length >= 4) for (const k of ['armas', 'couraca']) poe({ t: 'pesquisa', k }, .55 + mil.length * .06 - p.pesq[k] * .12); if (c.hp < c.vida * .55 && mil.length > 5) poe({ t: 'pesquisa', k: 'muralha' }, 1 - c.muralha * .1);
        if (!livre) { const fraco = mil.filter(b => !b.D.heroi && b.D.custo < 150 && b.nv === 1); if (hs < 3 && fraco.length && p.ouro > 1800) { ordem(p.i, { t: 'vende', c: fraco[0].c }); return; } }
        op.sort((a, b) => b[1] - a[1]); I.plano = op.length ? op[0][0] : null; I.espera = J.t + (I.plano && R.herois[I.plano.k] ? 130 : 45); if (!I.plano) return;
        if (dif === 0 && !p.humano && rnd() < .25) { I.plano = null; I.pensa = 4; return; }
      }
      const m = { ...I.plano }; if (m.t === 'constroi') { const l = J.lugarPara(p, m.k); m.c = l.length ? l[Math.floor(rnd() * Math.min(m.k === 'mercado' || m.k === 'minado' ? 3 : 8, l.length))] : -1; }
      if (ordem(p.i, m) || J.t > I.espera || (m.t === 'constroi' && !J.pode(p, m.k))) I.plano = null;
    }

    let proxCarta = CARTA_1, espera = CARTA_1;
    let jogados = 0;
    J.passo = () => {
      // O diário de rede continua contando passos enquanto os dois times votam.
      if (J.votando()) {
        J.passos++;
        for (const c of J.castelos) if (c.falta > 0) votar(c);
        return;
      }
      if (J.fim) { J.t += DT; J.passos++; for (const u of J.un) { u.px = u.x; u.pz = u.z; if (u.morto) u.morto += DT; } return; }
      J.t = ++jogados * DT; J.passos++; for (const c of grade) c.length = 0; for (const u of J.un) if (!u.morto) grade[cz(u.z) * GX + cx(u.x)].push(u);
      for (const p of J.js) { const f = folga(p) * DT; p.ouro += p.renda * f; p.madeira += p.rendaM * f; }
      if (J.t >= proxCarta) { espera += CARTA_MAIS; proxCarta += espera; J.js.forEach(oferecer); } J.proxCarta = proxCarta;
      for (const b of J.predios.slice()) {
        if (!b.vivo) continue; if (b.obra > 0) { b.obra -= DT; if (b.obra <= 0) { b.obra = 0; b.cd = b.D.casa ? 0 : 1.5; } continue; }
        if (b.D.torre) atirador(b, b.D.alc, b.D.dano * NIVEL.torre[b.nv - 1], b.D.atq, b.p); else if (b.D.casa) casa(b);
        else if (b.D.heroi) { if (b.heroi && !b.heroi.morto) { b.cd = b.D.t; continue; } if ((b.cd -= DT) <= 0) { b.cd = b.D.t; b.heroi = nascer(b.p, b.D, b.x + b.p.dir * 1.9, b.z, b.nv + b.p.m.nv); J.ev.push({ t: 'nasce', b }, { t: 'heroi', u: b.heroi }); } }
        else if ((b.cd -= DT) <= 0) { b.cd += b.D.t / b.p.m.nasce; const Q = b.D.q + (b.p.m.leva && rnd() < b.p.m.leva ? b.D.q : 0); for (let q = 0; q < Q; q++) nascer(b.p, b.D, b.x + b.p.dir * 1.9, b.z + (q - (Q - 1) / 2) * 1.1, b.nv + b.p.m.nv); J.ev.push({ t: 'nasce', b }); }
      }
      for (const c of J.castelos) atirador(c, c.alc, c.dano, 'furo', null); for (const g of J.guardas) atirador(g, g.D.alc, g.dano, g.D.atq || 'furo', null);
      if (jogados % 5 === 0) { for (const u of J.un) { u.bDano = 0; u.bCad = 0; u.bVida = 0; } for (const u of J.un) if (u.D.aura && !u.morto) perto(u.x, u.z, 7, o => { if (o.lado === u.lado && o !== u && dist2(o, u) < 49) { if (u.D.aura === 'dano') o.bDano = u.D.auraV; else if (u.D.aura === 'vida') o.bVida = u.D.auraV; else o.bCad = u.D.auraV; } }); }
      const vez = J.un.slice(); if (jogados % 2) vez.reverse(); for (const u of vez) tropa(u); afastar();   // quem age primeiro alterna: a ordem fixa dava vantagem a um lado
      for (const f of J.voo) { f.k += DT / f.dur; if (f.v.x !== undefined && !f.v.morto && f.v.vivo !== false && f.atq !== 'cerco') { f.ax = f.v.x; f.az = f.v.z; }
        if (f.k >= 1) { if (f.torre) { acertarTorre(f); } else { const v = f.v, e = f.atq !== 'cerco' || (v.x - f.ax) * (v.x - f.ax) + (v.z - f.az) * (v.z - f.az) < 2.5; acertar(f.u, e ? v : null, f.ax, f.az); } J.ev.push({ t: 'acerto', x: f.ax, z: f.az, atq: f.atq }); if (J.fim) break; } }
      for (const p of J.js) p.skill = Math.max(0, p.skill - DT * (1 + (p.cartas.reserva || 0)));
      if (J.magias.length) { for (const q of J.magias.slice()) magia(q); J.magias = J.magias.filter(q => q.t > .0001); }
      if (J.bum.length) { const l = J.bum; J.bum = []; for (const q of l) { perto(q.x, q.z, 2.6, o => { if (o.lado !== q.p.lado && !o.morto && (o.x - q.x) * (o.x - q.x) + (o.z - q.z) * (o.z - q.z) < 6.76) ferir(o, q.d, q.p, null, true); }); J.ev.push({ t: 'bum', x: q.x, z: q.z }); } }
      J.voo = J.voo.filter(f => f.k < 1); J.un = J.un.filter(u => u.morto < 2.4);
      if (J.t > FIM && !J.fim) for (const c of J.castelos) { c.hp -= c.vida * .004 * DT * (1 + (J.t - FIM) / 60); if (c.hp <= 0 && !J.fim) { const o = J.castelos[1 - c.lado]; if (o.hp / o.vida < c.hp / c.vida) continue; ferir(c, 1, null, null, true); } }
      if (jogados === FURIA / DT) J.ev.push({ t: 'furia' }); if (jogados === FIM / DT) J.ev.push({ t: 'ruina' });
      for (const p of jogados % 2 ? J.js.slice().reverse() : J.js) if (!p.humano || p.bot) { if ((p.ia.pensa -= DT) <= 0) { p.ia.pensa = [2.2, 1, .6, .3][dificuldade(p)] * (.7 + rnd() * .6); pensar(p); } }
    };
    // resumo da partida num número: duas telas certas dão sempre o mesmo
    J.marca = () => { let h = 7; const m = v => { h = Math.imul(h ^ Math.floor(v * 1000), 16777619) >>> 0; }; for (const u of J.un) { m(u.x); m(u.z); m(u.hp); } for (const p of J.js) { m(p.ouro); m(p.madeira); m(p.pegas); m(p.revisao); m(p.skill); } for (const c of J.castelos) { m(c.hp); m(c.torres); m(c.muralha); } return h; };
    return J;
  }
  const Castelo = { novo, visualDefesa, MAX_TORRES, BONUS, VOTO, GUARDA, RACAS, COMUNS, PESQUISAS, MULT, ATAQUES, ARMADURAS, CORES, RENDA, PREMIO, WISP, CARTAS, RARIDADES, INICIO, NIVEL, vezes, VENDA, FURIA, FIM, CASTELO, CASTELO_X, CELULA, QUADRO, TERRENO, SKILL, SKILLS, DT, MADEIRA_HEROI, tObra, defDe, ondeVai, custoDe, custoNivel };
  if (typeof module !== 'undefined' && module.exports) module.exports = Castelo; else g.Castelo = Castelo;
})(typeof globalThis !== 'undefined' ? globalThis : this);
