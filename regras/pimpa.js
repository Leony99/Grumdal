// Regras do jogo e IA. Não depende de tela: roda no navegador e no Node (para simular partidas).
(g => {
  const RACAS = {
    orc: { nome: 'Orcs', um: 'Orc', frase: 'Equilibrados e teimosos. Quanto mais apanham, mais forte batem.',
      vida: 1.11, dano: 1.06, vel: 1, atk: 1, arm: 0, tropa: 0, nasce: 1, raio: 1,
      talento: ['Fúria', 'Ferido, bate até {}% mais forte.', n => 25 + n * 15], poder: ['Grito de guerra', 'Por {} s a tropa bate 35% mais forte e 25% mais rápido.', n => 8 + n] },
    goblin: { nome: 'Goblins', um: 'Goblin', frase: 'Baixinhos, rápidos e ladrões. Ficam ricos antes de todo mundo.',
      vida: .87, dano: .95, vel: 1.14, atk: 1.08, arm: 0, tropa: 2, nasce: .92, raio: .8,
      talento: ['Mão-leve', 'Cada morte rende {}% mais ouro.', n => 15 + n * 10], poder: ['Chuva de bombas', 'Cada goblin em combate arremessa uma bomba, com {}% da força. No mesmo alvo, só a primeira pega em cheio.', n => 100 + n * 12] },
    morto: { nome: 'Mortos-vivos', um: 'Morto-vivo', frase: 'Quebram fácil, mas nascem rápido e nem sempre ficam no chão.',
      vida: .86, dano: .97, vel: 1, atk: 1, arm: 0, tropa: 1, nasce: .82, raio: .92,
      talento: ['Levanta, preguiçoso', '{}% de chance de se levantar com meia vida ao morrer.', n => 10 + n * 6], poder: ['Erguer os mortos', '{} esqueletos saem da terra junto da tropa e lutam por 25 s.', n => 5 + n] },
    anao: { nome: 'Anões', um: 'Anão', frase: 'Lentos, blindados e mal-humorados. Difíceis de derrubar.',
      vida: 1.08, dano: 1, vel: .88, atk: .96, arm: 2, tropa: 0, nasce: 1.04, raio: .92,
      talento: ['Couro de pedra', 'Todo dano recebido cai {}%.', n => 5 + n * 4], poder: ['Virar pedra', 'Por {} s a tropa recebe só 30% do dano.', n => +(6 + n * .8).toFixed(1)] },
    troll: { nome: 'Trolls', um: 'Troll', frase: 'Compridos e pacientes. Se a briga demora, eles ganham.',
      vida: 1.1, dano: 1.09, vel: 1.05, atk: 1.03, arm: 0, tropa: 0, nasce: 1, raio: .95,
      talento: ['Regeneração', 'Cada troll recupera {}% da vida por segundo.', n => +(1 + n * .6).toFixed(1)], poder: ['Cura vodu', 'A tropa inteira recupera {}% da vida na hora.', n => 45 + n * 6] },
    mino: { nome: 'Minotauros', um: 'Minotauro', frase: 'Poucos, enormes e sem freio. Um golpe acerta vários.',
      vida: 1.49, dano: 1.25, vel: .95, atk: .84, arm: 1, tropa: -3, nasce: 1.3, raio: 1.25,
      talento: ['Pancadão', 'O golpe também dá {}% do dano em quem está em volta.', n => 15 + n * 8], poder: ['Pisão', 'Atordoa e machuca os inimigos perto da tropa, com {}% da força.', n => 100 + n * 12] },
    demonio: { nome: 'Demônios', um: 'Demônio', frase: 'Dano de sobra, paciência nenhuma. Tudo em volta pega fogo.',
      vida: .97, dano: 1.16, vel: 1.03, atk: 1, arm: 0, tropa: 0, nasce: 1.03, raio: 1,
      talento: ['Brasa', 'O golpe queima o alvo: mais {}% do dano em 3 s.', n => 14 + n * 9], poder: ['Chuva de meteoros', 'Seis meteoros caem nos inimigos perto da tropa, com {}% da força. No mesmo alvo, só o primeiro pega em cheio.', n => 100 + n * 12] },
    elfo: { nome: 'Elfos', um: 'Elfo', frase: 'Leves, rápidos e difíceis de acertar. E eles sabem disso.',
      vida: .95, dano: .98, vel: 1.08, atk: 1.1, arm: 0, tropa: 0, nasce: .97, raio: .92,
      talento: ['Esquiva', '{}% de chance de não levar o golpe.', n => 8 + n * 5], poder: ['Véu da floresta', 'Por {} s ninguém consegue mirar na tropa, que bate 40% mais forte.', n => +(4 + n * .6).toFixed(1)] },
    humano: { nome: 'Humanos', um: 'Humano', frase: 'Nada de especial sozinhos. Lado a lado, dão trabalho a qualquer um.',
      vida: 1.02, dano: 1.01, vel: 1, atk: 1, arm: 0, tropa: 1, nasce: .97, raio: .95,
      talento: ['Disciplina', 'Com dois companheiros por perto, bate {}% mais forte.', n => 8 + n * 5], poder: ['Escudo sagrado', 'Por 8 s, cada um ganha um escudo que segura {}% da vida dele.', n => 35 + n * 6] },
    anjo: { nome: 'Anjos', um: 'Anjo', frase: 'Guarda de elite. Menos peões, mais força e resistência por combatente.',
      vida: 1.31, dano: 1.24, vel: 1, atk: .96, arm: 0, tropa: -2, nasce: 1.21, raio: 1.08,
      talento: ['Última luz', 'Abaixo de metade da vida, recebe {}% menos dano.', n => 12 + n * 5], poder: ['Ascensão', 'Cura {}% da vida da tropa. Por 4 s ela causa 35% mais dano e ataca 25% mais rápido.', n => 24 + n * 5] }
  };
  /* Classes: o ofício da tropa. Os números multiplicam os da raça; alc é o alcance de quem luta de longe.
     A habilidade é uma skill ('classe') e melhora com pontos, como o talento da raça. */
  const CLASSES = {
    guerreiro: { nome: 'Guerreiro', frase: 'Machado na mão e linha de frente. Simples e forte.', vida: 1.13, dano: 1.1, vel: 1, atk: 1, arm: .5, alc: 0,
      talento: ['Investida', 'O primeiro golpe em cada inimigo bate {}% mais forte.', n => 40 + n * 20] },
    arqueiro: { nome: 'Arqueiro', frase: 'Atira de longe. Precisa de espaço, porque aguenta pouco.', vida: .84, dano: .82, vel: .96, atk: 1, arm: 0, alc: 6, tiro: 'flecha',
      talento: ['Flecha dupla', '{}% de chance de atirar duas flechas de uma vez.', n => 15 + n * 6] },
    mago: { nome: 'Mago', frase: 'Magia de longe que explode e pega o grupo todo.', vida: .81, dano: .91, vel: .93, atk: .82, arm: 0, alc: 5, tiro: 'magia',
      talento: ['Explosão', 'A magia também dá {}% do dano em quem está em volta do alvo.', n => 28 + n * 8] },
    invocador: { nome: 'Invocador', frase: 'Chama espíritos para lutar.', vida: .9, dano: .83, vel: .94, atk: .92, arm: 0, alc: 4.5, tiro: 'alma',
      talento: ['Chamado', 'A cada 9 s de luta chegam {} espíritos, com 50% da força por 14 s. Valem metade do ouro.', n => 3 + Math.round(n * .4)] },
    ladino: { nome: 'Ladino', frase: 'Duas adagas e pressa. Procura quem já está ferido.', vida: 1.04, dano: 1.07, vel: 1.1, atk: 1.12, arm: 0, alc: 0,
      talento: ['Golpe sujo', 'Bate {}% mais forte em quem está com menos da metade da vida.', n => 30 + n * 14] },
    sacerdote: { nome: 'Sacerdote', frase: 'Bate com a maça e cura os amigos com o mesmo golpe.', vida: 1, dano: .94, vel: 1, atk: 1, arm: 0, alc: 0,
      talento: ['Bênção', 'Cada golpe devolve {} de vida ao aliado mais ferido por perto.', n => Math.round(4 + n * 1.6)] },
    guardiao: { nome: 'Guardião', frase: 'Resiste a qualquer ataque.', vida: 1.2, dano: 1.04, vel: .96, atk: 1, arm: 1.5, alc: 0,
      talento: ['Muro de escudos', 'Recebe {}% menos dano de todos os ataques.', n => 18 + n * 5] },
    engenheiro: { nome: 'Engenheiro', frase: 'Cuida da base: torres melhores e um extra de ouro.', vida: 1.13, dano: 1.12, vel: 1, atk: 1, arm: 0, alc: 0, renda: 1.2,
      talento: ['Oficina', 'As torres atiram {}% mais forte, e garagem e torres ganham metade disso em vida.', n => 30 + n * 12] },
    bombardeiro: { nome: 'Bombardeiro', frase: 'Bombas lentas, fortes no cerco.', vida: .9, dano: 1.15, vel: .9, atk: .72, arm: 0, alc: 5.5, tiro: 'bomba',
      talento: ['Carga de cerco', 'As bombas causam {}% mais dano a torres e garagens.', n => 70 + n * 15] }
  };
  /* Melhorias da loja, sem nível máximo. O equilíbrio vem de duas contas:
     - preço: base + a·nível + b·nível², então cada nível custa mais que o anterior;
     - força: dano, vida e armadura somam sempre o mesmo; o que quebraria o jogo se somasse sem fim
       (velocidade, golpes, cura) usa curva(), que nunca para de subir, mas sobe cada vez menos. */
  const v1 = n => String(+n.toFixed(1)).replace('.', ','), curva = (n, passo, folga) => passo * folga * Math.log(1 + n / folga);
  const preco = (o, a, b, m = 0, c = 0) => n => [Math.round(o + a * n + b * n * n), Math.round(m + c * n)];
  const RENDA = n => .9 + n + n * n * .02, MADEIRA = n => .22 + n * .1;   // ouro e madeira por segundo que entram sozinhos, pelo nível da mina. O ouro de cada nível é maior que o do anterior, para acompanhar o preço. Medida: no nível 5, por minuto, quase dois grupos de Trogloditas
  const VEL = n => curva(n, .04, 12), GOLPES = n => curva(n, .075, 14), NASCE = n => 1 / (1 + n * .05), CURA = n => .04 + curva(n, .01, 10), CADENCIA = n => curva(n, .08, 14);
  const LOJA = {
    arma: { grupo: 'peao', nome: 'Arma', texto: 'A tropa toda bate mais forte.', valor: n => `+${v1(n * 2.8)} de dano`, custo: preco(18, 9, .3) },
    elmo: { grupo: 'peao', nome: 'Elmo', texto: 'A tropa toda aguenta mais pancada.', valor: n => `+${n * 13} de vida`, custo: preco(16, 8, .25) },
    escudo: { grupo: 'peao', nome: 'Escudo', texto: 'Cada golpe recebido tira menos vida.', valor: n => `+${v1(n * 1.5)} de armadura`, custo: preco(14, 7, .25, 4, 2) },
    costas: { grupo: 'peao', nome: 'Capa e asas', texto: 'A tropa anda mais rápido, para caçar ou fugir.', valor: n => `+${v1(VEL(n) * 100)}% de velocidade`, custo: preco(18, 10, .3, 6, 3) },
    luvas: { grupo: 'peao', nome: 'Luvas', texto: 'A tropa bate mais vezes por segundo.', valor: n => `+${v1(GOLPES(n) * 100)}% de golpes`, custo: preco(18, 9, .25) },
    mina: { grupo: 'base', nome: 'Mina de ouro', texto: 'Rende ouro e madeira sozinha, o tempo todo, mesmo sem lutar.', valor: n => `${Math.round(RENDA(n) * 60)} de ouro e ${Math.round(MADEIRA(n) * 60)} de madeira por minuto`, custo: preco(24, 14, .6, 8, 4) },
    comida: { grupo: 'base', nome: 'Alojamento', texto: 'Cada nível dá mais um lugar na tropa e repõe os mortos mais depressa. A garagem cresce junto.', valor: n => `+${n} na tropa, +${n * 5}% de rapidez para nascer`, custo: preco(18, 6, .5, 8, 3) },
    torre: { grupo: 'base', nome: 'Torres', texto: 'As quatro torres atiram mais forte e mais rápido, e aguentam mais. No nível 10 e no 20, cada uma passa a acertar mais um inimigo por vez. A muralha cresce, as entradas estreitam e estacas avançam do lado de fora: quem atira de longe não alcança mais as torres dali.', valor: (n, cartas) => `${n ? `estacas ${ESTACAS(n) >= TORRE_RAIO + 6 ? 'seguram qualquer tiro' : ESTACAS(n) >= TORRE_RAIO + 5 ? 'seguram magos' : ESTACAS(n) >= TORRE_RAIO + 4.5 ? 'seguram invocadores' : 'curtas'}, ` : ''}entradas de ${v1(ABERTURA(n) * 2)} passos, +${Math.round(n * TORRE.forca * 100)}% de dano, +${v1(CADENCIA(n) * 100)}% de tiros, +${Math.round(n * TORRE.vida * 100)}% de vida, ${ALVOS(n, cartas)} ${ALVOS(n, cartas) > 1 ? 'alvos' : 'alvo'} por torre`, custo: preco(18, 9, .25, 10, 4) },
    fogueira: { grupo: 'base', nome: 'Fogueira', texto: 'Perto da garagem, a tropa se cura mais rápido. As construções também se consertam aos poucos.', valor: n => `cura de ${v1(CURA(n) * 100)}% por segundo`, custo: preco(14, 7, .3, 6, 3) }
  };
  /* Cada melhoria comprada, de Peão ou de Base, reforça garagem e torres. A melhoria Torres dá ainda mais vida só às torres (TORRE.vida). */
  /* ABERTURA: do meio de cada lado da base até a ponta da muralha. Encolhe a cada nível de Torres, mas o Super Peão e o chefe sempre passam. */
  const MURO = 9.4, ABERTURA = n => 2.4 + 24.9 / (6 + n);
  /* ESTACAS: até onde, a partir do meio da base, vai o campo de estacas do lado de fora da muralha. Ninguém pisa nele, só nas entradas. No nível 2 a torre fica fora do alcance do invocador, no 3 do mago, no 5 do arqueiro e no 6 do Super Peão que atira.
     TORRE_RAIO: a distância da torre ao meio da base, mais o corpo dela */
  const TORRE_RAIO = 7.9, ESTACAS = n => n ? Math.min(14.5, 11.5 + n * .5) : 0;
  /* A cara das construções da base: 5 fases, uma nova a cada 5 níveis da melhoria. */
  const FASES = [0, 5, 10, 15, 20], fase = n => FASES.filter(q => n >= q).length;
  /* Torre: atira em quem está a 'alc' dela e em qualquer inimigo que já entrou na base. forca e vida: o que cada nível de Torres soma. alvos: quantos inimigos cada uma acerta por vez. */
  const TORRE = { forca: .16, vida: .05, alvos: n => 1 + Math.min(2, Math.floor(n / 10)), dano: t => 8 + t * .027, cad: 1.15, alc: 7.5, base: 9.8 };
  // quantos inimigos cada torre acerta por vez: o que vem do nível e cada cartinha Vigia extra somam
  const ALVOS = (n, cartas) => TORRE.alvos(n) + (cartas ? cartas.vigia : 0);
  const VIDA_BASE = n => 1 + n * .035, DEFESA_BASE = n => 1 + n * .01;
  /* Cartinhas que o chefe dá. r: 0 comum, 1 rara, 2 épica. Quem não tem efeito na hora entra em recalc(). */
  const CARTAS = {
    afiado: { nome: 'Aço afiado', r: 0, texto: 'A tropa bate 15% mais forte.' }, casca: { nome: 'Casca grossa', r: 0, texto: 'A tropa tem 20% mais vida.' },
    pressa: { nome: 'Pé de vento', r: 0, texto: 'A tropa anda 10% mais rápido.' }, maos: { nome: 'Mãos nervosas', r: 0, texto: 'A tropa bate 12% mais rápido.' },
    casa: { nome: 'Casa cheia', r: 0, texto: 'Cabem mais 4 peões na tropa.' }, veio: { nome: 'Veio de ouro', r: 0, texto: 'Mais 60 de ouro por minuto até o fim.' },
    regen: { nome: 'Sangue bom', r: 0, texto: 'A tropa se cura 1,2% por segundo em qualquer lugar.' }, tesouro: { nome: 'Saco de ouro', r: 0, texto: 'Ouro e madeira na hora. Quanto mais tarde, mais vem.' },
    reforco: { nome: 'Reforços', r: 0, texto: 'Chegam 8 peões na hora, mesmo acima do limite.' },
    muralha: { nome: 'Muralha', r: 1, texto: 'Garagem e torres com 35% mais vida.' }, sangria: { nome: 'Sanguessuga', r: 1, texto: 'A tropa cura 6% do dano que causa.' },
    golpe: { nome: 'Olho de águia', r: 1, texto: 'Mais 8% de chance de golpe duplo.' }, espinhos: { nome: 'Espinhos', r: 2, texto: 'Quem bate na sua tropa recebe 20% do dano de volta.' },
    cacador: { nome: 'Caçador de prêmios', r: 1, texto: 'Cada inimigo derrubado rende 30% mais ouro.' }, vigia: { nome: 'Vigia extra', r: 2, texto: 'Cada torre atira em mais um inimigo por vez, além dos que o nível de Torres já dá.' },
    folego: { nome: 'Fôlego', r: 1, texto: 'O poder da raça recarrega 20% mais rápido.' }, ferreiro: { nome: 'Ferreiro amigo', r: 2, texto: '2 níveis de graça em Arma, Elmo e Escudo.' },
    demolidor: { nome: 'Demolidor', r: 2, texto: 'A tropa causa 35% mais dano em construções.' },
    furia: { nome: 'Fúria total', r: 3, texto: 'A tropa bate 25% mais forte e 12% mais rápido.' }, redemoinho: { nome: 'Redemoinho', r: 3, texto: 'Cada golpe acerta também quem está em volta, com 25% da força.' },
    gigante: { nome: 'Gigante lendário', r: 3, texto: 'O Super Peão tem 50% mais vida e dano e fica mais 20 s.' }
  };
  // quem mora no mapa: inimigo de todo mundo, não tem base e não disputa a vitória
  const SELVAGENS = { troglodita: { nome: 'Trogloditas', um: 'Troglodita', raio: .95 }, brutamontes: { nome: 'Brutamontes', um: 'Brutamontes', raio: 1.05 } };
  // skills: custam pontos de nível. As com null usam os números da raça, da classe ou do Super Peão
  const TALENTOS = { raca: null, classe: null, poder: null, critico: ['Olho clínico', '{}% de chance de golpe duplo.', n => n * 6], roubo: ['Sede de sangue', 'Cura {}% do dano causado.', n => n * 5], super: null };
  const MAX_TAL = 5, SUPER = { ouro: 100, espera: 90, dura: n => 40 + n * 5, vida: n => 7 + n * 1.2, dano: n => 2.4 + n * .25 }, ESPERA_PODER = n => 45 - n * 3, VIDA_GARAGEM = 2600, VIDA_TORRE = 1400, CHAMADO = { cada: 9, vive: 14, forca: .5, ouro: .5 }, XP = n => 5 + n * 2, XP_SOZINHO = .2, PERTO = 1.2, DX = 43, DZ = 40, RUINA = n => n > 9 ? 1200 : n > 4 ? 1020 : 900;
  const MAPAS = { x1: [2, 1], '2x2': [2, 2], '3x3': [3, 3], '4x4': [4, 4] }, BASES = m => MAPAS[m][0] * MAPAS[m][1], mapaPara = n => Object.keys(MAPAS).find(m => BASES(m) >= n) || '4x4';
  const MOBS = { primeiro: [30, 70], cada: [40, 100], grupos: [3, 5, 7] }, CHEFE = { primeiro: [110, 187], cada: [99, 220] };
  const AURAS = [
    { nome: 'Comum', cor: '#ffffff', vida: 1, dano: 1, ate: .5 },
    { nome: 'Rara', cor: '#409eff', vida: 1.2, dano: 1.12, ate: .8 },
    { nome: 'Épica', cor: '#bc62ff', vida: 1.45, dano: 1.25, ate: .95 },
    { nome: 'Lendária', cor: '#ffc52b', vida: 1.8, dano: 1.45, ate: 1 }
  ];
  const CAPTURA = { raio: 5, segundos: 5, cada: 55 };   // segundos, sorteados entre os dois
  const NOMES = ['Zé Machadinha', 'Dona Pancada', 'Tonho Marreta', 'Bigode', 'Sebo nas Canelas', 'Marmita', 'Capitão Remendo', 'Ferrugem', 'Tia Cacetada', 'Pé de Chumbo', 'Rapadura', 'Xaveco', 'Juca Torto', 'Mão de Vaca', 'Trovoada', 'Barriga Verde', 'Chico Pancadaria', 'Nhô Cascudo'];
  const CORES = ['#d42a1f', '#2563eb', '#12a594', '#7c3aed', '#f2c511', '#f07818', '#1f9d3a', '#ec5fa8', '#8b949e', '#6fc3ea', '#0f5c46', '#6b4423', '#b8f03a', '#ff9a8c', '#3a2a78', '#f4ecd8'];

  // a cor do time em tons diferentes para cada um: k é a posição da pessoa dentro dele
  const TONS = [0, .38, -.38, .62, -.6, .2, -.2, .5, -.5, .28, -.28, .7, -.68, .1, -.1, .45];
  const tom = (cor, k) => { const v = TONS[k % 16], alvo = v > 0 ? 255 : 0, f = Math.abs(v); return '#' + [1, 3, 5].map(i => { const c = parseInt(cor.slice(i, i + 2), 16); return Math.round(c + (alvo - c) * f).toString(16).padStart(2, '0'); }).join(''); };

  // mapa: quantas bases cabem; n: quantos jogam, em bases sorteadas (as outras ficam vazias)
  // jogadores: os humanos, na ordem [{ nome, raca, classe }]; a IA completa até n
  // times: o time de cada jogador, na ordem deles; sem isso é cada um por si
  function novo({ raca = 'orc', classe = 'guerreiro', n = 4, mapa = mapaPara(n), dif = 1, semente = Date.now() % 1e9, humano = true, jogadores = humano ? [{ nome: 'Você', raca, classe }] : [], racas, classes, times, unificado = false } = {}) {
    let sd = semente >>> 0;
    const rnd = () => { sd = sd + 0x6D2B79F5 | 0; let t = Math.imul(sd ^ sd >>> 15, 1 | sd); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
    const timesAtivos = unificado && times ? [...new Set(times)] : null;
    if (unificado && (!timesAtivos || times.length !== n || timesAtivos.length < 2 || timesAtivos.length > 16 || timesAtivos.some(t => times.filter(v => v === t).length > 4))) throw Error('Times inválidos no modo Unificado');
    if (unificado && BASES(mapa) < timesAtivos.length) mapa = mapaPara(timesAtivos.length);
    if (!unificado) n = Math.max(2, Math.min(n, BASES(mapa)));
    const [GX, GZ] = MAPAS[mapa], LX = GX * DX / 2 + 3, LZ = GZ * DZ / 2 + 3;
    const J = { t: 0, n, unificado, bases: [], terreno: mapa, dif, ruinaEm: RUINA(n), js: [], un: [], ob: [], baus: [], ev: [], voo: [], LX, LZ, GX, GZ, fim: null, ruina: false, rnd };
    const mistura = a => { for (let i = a.length - 1; i > 0; i--) { const k = Math.floor(rnd() * (i + 1)); [a[i], a[k]] = [a[k], a[i]]; } return a; };
    let ids = 1;

    // com times, os aliados ficam em bases vizinhas, e cada time o mais longe que der dos outros
    function juntar(vagas) {
      const livres = vagas.slice(), d = (a, b) => (a[0] - b[0]) * (a[0] - b[0]) + (a[1] - b[1]) * (a[1] - b[1]), postas = [], lugar = [];
      const grupos = [...new Set(times.slice(0, n))].map(t => times.slice(0, n).map((q, i) => q === t ? i : -1).filter(i => i >= 0)).sort((a, b) => b.length - a.length);
      for (const g of grupos) { const meus = []; for (const i of g) { let m = 0, mv = -1e9; livres.forEach((v, k) => { const nota = meus.length ? -meus.reduce((a, q) => a + d(q, v), 0) / meus.length : postas.length ? Math.min(...postas.map(q => d(q, v))) : -k; if (nota > mv + 1e-6) { mv = nota; m = k; } }); lugar[i] = livres[m]; meus.push(livres[m]); livres.splice(m, 1); } postas.push(...meus); }
      // troca de lugar com alguém de outro time enquanto isso deixar os times mais juntos
      const longe = (i, v, menos) => lugar.reduce((a, q, k) => k !== i && k !== menos && times[k] === times[i] ? a + d(q, v) : a, 0);
      for (let mudou = true, voltas = 0; mudou && voltas++ < 20;) { mudou = false; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) if (times[i] !== times[j]) { const a = lugar[i], b = lugar[j]; if (longe(i, b, j) + longe(j, a, i) < longe(i, a) + longe(j, b) - .5) { lugar[i] = b; lugar[j] = a; mudou = true; } } }
      vagas.splice(0, vagas.length, ...lugar, ...livres);
    }
    // muralha: sai dos cantos e deixa uma entrada no meio de cada lado, menor a cada nível de Torres
    let murou = false;
    function murar(p) {
      const fim = ABERTURA(p.up.torre) + .55, k = Math.ceil((MURO - fim) / .9); p.muro = []; p.murado = p.up.torre; p.estaca = ESTACAS(p.up.torre); murou = true;
      for (let i = 0; i <= k; i++) { const a = MURO - (MURO - fim) * i / k; for (const s of [1, -1]) for (const l of [1, -1]) { p.muro.push({ x: p.x + s * a, z: p.z + l * MURO, r: .55 }); if (i) p.muro.push({ x: p.x + s * MURO, z: p.z + l * a, r: .55 }); } }
    }

    // (x, z) está nas estacas de p? folga: o corpo de quem passa
    const naEstaca = (p, x, z, folga) => { const a = Math.abs(x - p.x), b = Math.abs(z - p.z), M = Math.max(a, b); return p.estaca > 0 && M > MURO && M < p.estaca + folga && Math.min(a, b) > ABERTURA(p.murado) - folga; };
    J.naEstaca = (x, z, folga = 0) => J.bases.some(p => naEstaca(p, x, z, folga));

    /* ---- mapa ---- */
    const linX = Array.from({ length: GX }, (_, i) => (i - (GX - 1) / 2) * DX), linZ = Array.from({ length: GZ }, (_, i) => (i - (GZ - 1) / 2) * DZ); J.linX = linX; J.linZ = linZ;
    const vagas = mistura(Array.from({ length: GX * GZ }, (_, i) => [(i % GX - (GX - 1) / 2) * DX, (Math.floor(i / GX) - (GZ - 1) / 2) * DZ]));
    if (times && !unificado) juntar(vagas);
    const outras = mistura(Object.keys(RACAS).concat(Object.keys(RACAS))), nomes = mistura(NOMES.slice()), oficios = mistura(Object.keys(CLASSES).concat(Object.keys(CLASSES)));
    for (let i = 0; i < n; i++) {
      const [x, z] = vagas[unificado ? timesAtivos.indexOf(times[i]) : i], hum = jogadores[i];
      const p = { i, humano: !!hum, x, z, raca: racas ? racas[i] : hum ? hum.raca : outras[i % outras.length], classe: classes ? classes[i] : hum ? hum.classe || 'guerreiro' : oficios[i % oficios.length], cdChama: 4, nome: hum ? hum.nome : nomes[i] || 'Computador ' + (i + 1), time: times ? times[i] : i, cor: times ? tom(CORES[times[i] % 16], times.slice(0, i).filter(t => t === times[i]).length) : CORES[i], ouro: 50, madeira: 25, vivo: true, mortes: 0, baixas: 0, xp: 0, nivel: 1, pontos: 1,
        up: Object.fromEntries(Object.keys(LOJA).map(k => [k, 0])), tal: Object.fromEntries(Object.keys(TALENTOS).map(k => [k, 0])), nasc: 4, cdPoder: 20, cdSuper: 45, fx: {}, predios: [], lugar: 0, ultimoAviso: -99, cartas: Object.fromEntries(Object.keys(CARTAS).map(k => [k, 0])), ofertas: [],
        ia: { pensa: rnd() * 1.5, modo: 'junta', alvo: null, quer: null, espera: 14 + rnd() * 26, caca: null } };
      p.R = RACAS[p.raca]; p.K = CLASSES[p.classe];
      const dx = Math.sign(-x || 1), dz = Math.sign(-z || 1); p.dx = dx; p.dz = dz;
      const sede = unificado && J.bases.find(q => q.time === p.time);
      p.base = sede || p; p.grupo = sede ? sede.grupo : [];
      const pos = p.grupo.length;
      p.saidaX = dx * (pos % 2 ? -1 : 1); p.saidaZ = dz * (pos > 1 ? -1 : 1);
      p.enc = { x: x + p.saidaX * 4.6, z: z + p.saidaZ * 4.6 };
      p.grupo.push(p); J.js.push(p);
      if (sede) {
        p.gar = sede.gar; p.predios = sede.predios;
        for (const k in LOJA) if (LOJA[k].grupo === 'base') Object.defineProperty(p.up, k, {
          enumerable: true, get: () => sede.up[k], set: v => { sede.up[k] = v; }
        });
        continue;
      }
      J.bases.push(p);
      p.gar = { tipo: 'garagem', p, x, z, r: 2.7, hp: VIDA_GARAGEM, max: VIDA_GARAGEM, vivo: true };
      p.predios.push(p.gar);
      for (const [a, b] of [[dx * 7, dz * 7], [dx * 7, -dz * 7], [-dx * 7, dz * 7], [-dx * 7, -dz * 7]]) p.predios.push({ tipo: 'torre', p, x: x + a, z: z + b, r: .9, hp: VIDA_TORRE, max: VIDA_TORRE, vivo: true, cd: 0 });
      murar(p);
    }
    // selvagens: donos de mentira, só para as tropas do mapa seguirem as mesmas regras das outras
    const selvagem = (k, raca, cor, tam, kit) => ({ i: n + k, time: -1, selvagem: true, chefe: raca === 'brutamontes', raca, R: SELVAGENS[raca], K: {}, nome: SELVAGENS[raca].nome, cor, tam, kit, dx: 0, dz: 1, x: 1e6, z: 1e6, vivo: false, mortes: 0, xp: 0, fx: {}, predios: [], nv: 0 });
    J.selva = selvagem(0, 'troglodita', '#d9a514', 1, { arma: 1, elmo: 0, escudo: 0, costas: 0 }); J.chefao = selvagem(1, 'brutamontes', '#7a1020', 2.5, { arma: 2, elmo: 2, escudo: 0, costas: 2 });
    J.times = [...J.js, J.selva, J.chefao];
    // quem é do mesmo time não se ataca; os selvagens são um time só
    const amigo = J.amigo = (a, b) => a.time === b.time; J.equipes = times ? [...new Set(J.js.map(p => p.time))].sort((a, b) => a - b) : null;
    J.contra = J.js.map(p => !J.js.some(q => q.humano && amigo(p, q)));   // a dificuldade só mexe no computador que joga contra alguém
    // chão aberto, sem mato: os cruzamentos e as bases que ficaram vazias
    const cruz = [];
    for (let a = 0; a < GX; a++) for (let b = 0; b < GZ; b++) { if (a + 1 < GX && b + 1 < GZ) cruz.push([linX[a] + DX / 2, linZ[b] + DZ / 2]); }
    J.clareiras = [...cruz, ...vagas.slice(J.bases.length)];
    const longe = (x, z, d) => J.bases.every(p => Math.max(Math.abs(p.x - x), Math.abs(p.z - z)) > d);
    for (let k = 0; k < GX * GZ * 70; k++) { // matinhos nos cruzamentos, longe das estradas
      const x = (rnd() * 2 - 1) * LX, z = (rnd() * 2 - 1) * LZ;
      const ex = Math.min(...linX.map(q => Math.abs(q - x))), ez = Math.min(...linZ.map(q => Math.abs(q - z)));
      if (longe(x, z, 11.6) && ex > 4.5 && ez > 4.5 && J.clareiras.every(([a, b]) => Math.hypot(a - x, b - z) > 6.5) && J.ob.every(o => Math.hypot(o.x - x, o.z - z) > 1.9)) J.ob.push({ x, z, r: rnd() < .8 ? .6 : .85, tipo: rnd() < .8 ? 'arvore' : 'pedra', s: .8 + rnd() * .5 });
    }
    const CO = 4, KX = Math.ceil((LX * 2 + 8) / CO), KZ = Math.ceil((LZ * 2 + 8) / CO), cel = (x, z) => Math.max(0, Math.min(KX - 1, Math.floor((x + LX + 4) / CO))) + KX * Math.max(0, Math.min(KZ - 1, Math.floor((z + LZ + 4) / CO)));
    const obG = Array.from({ length: KX * KZ }, () => []), unG = Array.from({ length: KX * KZ }, () => []);
    J.ob.forEach(o => obG[cel(o.x, o.z)].push(o));
    const perto = (G, x, z, R, f) => { const a = Math.ceil(R / CO), cx = Math.floor((x + LX + 4) / CO), cz = Math.floor((z + LZ + 4) / CO);
      for (let j = Math.max(0, cz - a); j <= Math.min(KZ - 1, cz + a); j++) for (let i = Math.max(0, cx - a); i <= Math.min(KX - 1, cx + a); i++) for (const o of G[j * KX + i]) f(o); };

    /* ---- atributos ---- */
    // A base aplica o melhor bônus de cada tipo sem transferir talentos ou cartas entre jogadores.
    function recalc(p) {
      for (const q of p.grupo) atributos(q);
    }
    function atributos(p) {
      const u = p.up, R = p.R, K = p.K, C = p.cartas, v0 = p.st ? p.st.vida : 0;
      const tc = K.talento[2](p.tal.classe);
      const oficina = Math.max(...p.grupo.map(q => q.classe === 'engenheiro' ? q.K.talento[2](q.tal.classe) / 100 : 0));
      p.st = { vida: Math.round((62 + u.elmo * 13) * R.vida * K.vida * (1 + C.casca * .2)), dano: (8 + u.arma * 2.8) * R.dano * K.dano * (1 + C.afiado * .15 + C.furia * .25), arm: 1 + R.arm + K.arm + u.escudo * 1.5, vel: 4.3 * R.vel * K.vel * (1 + VEL(u.costas)) * (1 + C.pressa * .1), alc: K.alc, atk: 1.15 / (R.atk * K.atk * (1 + GOLPES(u.luvas)) * (1 + (C.maos + C.furia) * .12)),
        cap: 10 + R.tropa + u.comida + C.casa * 4, nasce: 6.2 * R.nasce * NASCE(u.comida), tr: R.talento[2](p.tal.raca), tc, crit: p.tal.critico * .06 + C.golpe * .08, roubo: p.tal.roubo * .05 + C.sangria * .06,
        pod: R.poder[2](p.tal.poder), espera: ESPERA_PODER(p.tal.poder) * .8 ** C.folego, sVida: SUPER.vida(p.tal.super) * (1 + C.gigante * .5), sDano: SUPER.dano(p.tal.super) * (1 + C.gigante * .5), sDura: SUPER.dura(p.tal.super) + C.gigante * 20, cura: CURA(u.fogueira), tiro: (1 + u.torre * TORRE.forca) * (1 + oficina), cad: 1 + CADENCIA(u.torre),
        renda: RENDA(u.mina) + C.veio + (K.renda || 0), rendaM: MADEIRA(u.mina), regen: C.regen * .012, espinhos: C.espinhos * .2, premio: 1 + C.cacador * .3, demo: 1 + C.demolidor * .35 + (p.classe === 'bombardeiro' ? tc / 100 : 0), volta: C.redemoinho * .25, alvos: TORRE.alvos(u.torre) + Math.max(...p.grupo.map(q => q.cartas.vigia)) };
      p.reforco = Object.keys(u).reduce((a, k) => a + (unificado && LOJA[k].grupo !== 'base' ? 0 : u[k]), 0); p.def = DEFESA_BASE(p.reforco); const forte = VIDA_BASE(p.reforco) * (1 + Math.max(...p.grupo.map(q => q.cartas.muralha)) * .35) * (1 + oficina / 2);
      if (p === p.base) for (const b of p.predios) { const m = Math.round((b.tipo === 'torre' ? VIDA_TORRE * (1 + u.torre * TORRE.vida) : VIDA_GARAGEM) * forte); if (b.vivo && m > b.max) b.hp += m - b.max; b.max = m; }
      if (p === p.base && p.vivo && p.murado !== u.torre) murar(p);
      p.poderio = u.arma + u.elmo + u.escudo + u.costas + u.luvas;
      if (v0) for (const k of J.un) if (k.p === p && !k.morto) { const m = p.st.vida * (k.super ? p.st.sVida : k.alma ? CHAMADO.forca : 1); if (m > k.max) { k.hp += m - k.max; k.max = m; } }
    }
    // força dos selvagens pelo nível, que sobe com o tempo de partida
    J.forca = (q, nv) => { q.nv = nv; const base = { alc: 0, tc: 0, crit: 0, roubo: 0, tr: 0, cura: 0, sVida: 1, sDano: 1, regen: 0, espinhos: 0, premio: 1, demo: 1, volta: 0 };
      q.st = q.chefe ? { ...base, vida: Math.round(1600 * nv ** 1.5), dano: 26 * nv ** 1.05, arm: 3 + nv * 2, vel: 3.9, atk: 1.5 } : { ...base, vida: Math.round(70 + nv * 15), dano: 7 + nv * 1.8, arm: 1 + nv * .4, vel: 4.2, atk: 1.2 };
      for (const u of J.un) if (u.p === q && !u.morto) { const max = J.vidaSelvagem(u); u.hp *= max / u.max; u.max = max; } };   // quem já estava no mapa acompanha o grupo novo, com a barra no mesmo lugar
    J.vidaSelvagem = u => Math.round(u.p.st.vida * AURAS[u.raridade || 0].vida);
    J.forca(J.selva, 2); J.forca(J.chefao, 1);
    function nascer(p, x, z, o = {}) {
      const s = p.tam || (o.super ? 1.75 : 1), max = p.st.vida * (o.super ? p.st.sVida : o.alma ? CHAMADO.forca : 1);
      const u = { id: ids++, p, x, z, px: x, pz: z, rot: Math.atan2(p.dx, p.dz), hp: max, max, r: .64 * p.R.raio * s, s, super: !!o.super, vive: o.vive || 0, extra: !!(o.vive), alma: !!o.alma, cd: rnd() * .4, golpe: 0, alvo: null, foco: null, ordem: null, casa: { x, z }, busca: rnd() * .3, anim: 0, at: rnd() * 6, trava: 0, morto: 0, ult: -99, flash: 0, atord: 0, fogo: 0, fogoD: 0, nasc: .35 };
      J.un.push(u); return u;
    }
    J.js.forEach(p => { if (p === p.base) recalc(p); for (let k = 0; k < 6; k++) nascer(p, p.enc.x + (k % 3 - 1) * 1.2, p.enc.z + (Math.floor(k / 3) - .5) * 1.2); });
    J.tropa = p => J.un.filter(u => u.p === p && !u.morto);
    const conta = p => { let c = 0; for (const u of J.un) if (u.p === p && !u.morto && !u.extra) c++; return c; };
    J.conta = conta;

    /* ---- ordens ----
       'mov' é absoluta: larga a briga e só volta a lutar quando chega. 'atk' vai lutando com quem aparecer.
       r: até onde o peão persegue depois de chegar; curto para quem o jogador mandou ficar ali. */
    const PERSEGUE = 11, GUARDA = 6, CALMA = 5, PASSEIO = .55;   // CALMA: segundos sem apanhar até um selvagem começar a se curar
    J.ordenar = (us, x, z, tipo = 'atk', foco = null) => {
      us = us.filter(u => !u.morto); let cx = 0, cz = 0; us.forEach(u => { cx += u.x; cz += u.z; }); cx /= us.length || 1; cz /= us.length || 1;
      us.sort((a, b) => Math.hypot(a.x - x, a.z - z) - Math.hypot(b.x - x, b.z - z)).forEach((u, k) => {
        const a = k * 2.4, r = us.length > 1 ? .8 * Math.sqrt(k) * Math.max(1, u.p.R.raio) : 0;
        let ox = Math.max(-LX, Math.min(LX, x + Math.cos(a) * r)), oz = Math.max(-LZ, Math.min(LZ, z + Math.sin(a) * r)); const g = porte(u); if (fechado[g][qz(oz) * QX + qx(ox)]) { const [i, j] = aberto(g, ox, oz, cx, cz); ox = noX(i); oz = noZ(j); }   // lugar tapado: vai para o livre mais perto
        u.ordem = { t: tipo, x: ox, z: oz, r: tipo === 'mov' && u.p.humano ? GUARDA : PERSEGUE }; u.foco = foco; u.trava = 0; if (unificado) u.cam = null;
        if (tipo === 'mov') { u.alvo = null; u.golpe = 0; } else u.busca = 0;
      });
    };
    J.parar = us => us.forEach(u => { u.ordem = null; u.foco = u.alvo = null; u.golpe = 0; u.casa = { x: u.x, z: u.z, r: GUARDA }; });
    J.encontro = (p, x, z) => { p.enc = { x: Math.max(-LX, Math.min(LX, x)), z: Math.max(-LZ, Math.min(LZ, z)) }; };
    J.temVaga = (p, k) => p.vivo && (k !== 'torre' || p.predios.some(b => b.vivo && b.tipo === 'torre'));
    J.podeComprar = (p, k) => { const n = p.up[k], l = LOJA[k]; if (!J.temVaga(p, k)) return false; const [o, m] = l.custo(n); return p.ouro >= o && p.madeira >= m; };
    J.comprar = (p, k) => { if (!J.podeComprar(p, k)) return false; const [o, m] = LOJA[k].custo(p.up[k]); p.ouro -= o; p.madeira -= m; p.up[k]++; recalc(p); J.ev.push({ t: 'compra', p, k }); return true; };
    J.talento = (p, k) => { if (!p.pontos || p.tal[k] >= MAX_TAL || !p.vivo) return false; p.pontos--; p.tal[k]++; recalc(p); J.ev.push({ t: 'talento', p, k }); return true; };
    J.chamarSuper = p => { if (!p.vivo || p.cdSuper > 0 || p.ouro < SUPER.ouro) return false; p.ouro -= SUPER.ouro; p.cdSuper = SUPER.espera; const u = nascer(p, p.enc.x, p.enc.z, { super: true, vive: p.st.sDura }); J.ev.push({ t: 'super', p, x: u.x, z: u.z }); return u; };

    /* ---- cartinhas ---- */
    function ofertar(p, raridade = 0) {
      const saco = raridade === -1 ? Object.keys(LOJA).filter(k => k !== 'torre' && J.temVaga(p, k)).map(k => 'up:' + k)
        : Object.keys(CARTAS).filter(k => CARTAS[k].r === raridade);
      const tres = [];
      while (tres.length < 3 && saco.length) tres.push(saco.splice(Math.floor(rnd() * saco.length), 1)[0]);
      p.ofertas.push(tres); J.ev.push({ t: 'oferta', p });
    }
    J.ofertar = ofertar;
    J.escolher = (p, k) => {
      if (!p.vivo || !p.ofertas.length || !p.ofertas[0].includes(k)) return false; p.ofertas.shift();
      if (k.startsWith('up:')) {
        const item = k.slice(3);
        p.up[item]++; recalc(p); J.ev.push({ t: 'carta', p, k }); return true;
      }
      p.cartas[k]++;
      if (k === 'tesouro') { p.ouro += Math.round(150 + J.t * .6); p.madeira += Math.round(40 + J.t * .1); }
      if (k === 'ferreiro') for (const q of ['arma', 'elmo', 'escudo']) p.up[q] += 2;
      recalc(p); if (k === 'reforco') for (let i = 0; i < 8; i++) nascer(p, p.enc.x + (i % 4 - 1.5) * 1.2, p.enc.z + (Math.floor(i / 4) - .5) * 1.2);
      J.ev.push({ t: 'carta', p, k }); return true;
    };

    /* ---- dano ---- */
    const escondido = u => u.p && u.p.fx.fumaca > 0 && !u.tipo;
    const escudoGuardiao = p => p.classe === 'guardiao' ? 1 - p.st.tc / 100 : 1;
    function ferir(v, d, de, por, longe) {
      if (v.tipo ? !v.vivo : v.morto) return;
      const p = v.p, S = p.st; if (de && de !== p && amigo(p, de)) return;
      if (v.tipo) d *= .9 / p.def * (por ? de.st.demo : 1);
      else {
        if (p.raca === 'elfo' && por && rnd() * 100 < S.tr) { J.ev.push({ t: 'esquiva', x: v.x, z: v.z }); return; }
        if (p.raca === 'anjo' && v.hp < v.max * .5) d *= 1 - S.tr / 100;
        d /= 1 + S.arm * .06; if (p.raca === 'anao') d *= 1 - S.tr / 100; if (p.fx.pedra > 0) d *= .3; if (p.fx.bencao > 0 && v.escudo > 0) { const k = Math.min(d, v.escudo); v.escudo -= k; d -= k; } d *= escudoGuardiao(p);
      }
      v.hp -= d; v.flash = 1; v.ult = J.t; if (p.chefe && de && !de.selvagem) v.conta[de.i] = (v.conta[de.i] || 0) + d;
      if (por && !por.morto && de.st.roubo) por.hp = Math.min(por.max, por.hp + d * de.st.roubo);
      if (v.tipo) { if (J.t - p.ultimoAviso > 12) { p.ultimoAviso = J.t; J.ev.push({ t: 'ataque', p, x: v.x, z: v.z }); } if (v.hp <= 0) derrubar(v, de); return; }
      if (p.selvagem && por && v.ordem && Math.hypot(v.x - v.casa.x, v.z - v.casa.z) < 6) v.ordem = null;   // apanhou voltando: vira e briga
      if (por && !v.alvo && !(v.ordem && v.ordem.t === 'mov')) v.alvo = por;
      if (por && S.espinhos && !longe && !por.morto && !por.tipo) { por.hp -= d * S.espinhos * escudoGuardiao(de); if (por.hp <= 0) morrer(por, p); }
      if (v.hp <= 0) morrer(v, de);
    }
    function ganhar(p, o, m, x, z) { const f = p.humano || !jogadores.length || !J.contra[p.i] ? 1 : [.7, 1, 1.1, 1.65][dif]; p.ouro += o * f; p.madeira += m * f; if (x !== undefined) J.ev.push({ t: 'ouro', p, x, z, v: Math.round(o) }); }
    const subir = (de, xp) => { de.xp += xp; while (de.vivo && de.xp >= XP(de.nivel)) { de.xp -= XP(de.nivel); de.nivel++; de.pontos++; J.ev.push({ t: 'nivel', p: de }); } };
    // o ouro do chefe é dividido pelo dano de cada um; a cartinha vai para quem bateu mais
    function premiar(v) {
      const q = J.js.filter(p => p.vivo && v.conta[p.i]), tot = q.reduce((a, p) => a + v.conta[p.i], 0); if (!q.length) { J.ev.push({ t: 'chefeMorto', x: v.x, z: v.z }); return; }
      q.sort((a, b) => v.conta[b.i] - v.conta[a.i]).forEach(p => ganhar(p, (110 + J.t * .35) * v.conta[p.i] / tot, 25 * v.conta[p.i] / tot, v.x, v.z)); subir(q[0], 8); J.ev.push({ t: 'chefeMorto', p: q[0], x: v.x, z: v.z }); ofertar(q[0], v.raridade);
    }
    function morrer(v, de) {
      const p = v.p; if (v.morto) return;
      if (p.selvagem) { v.morto = .001; v.hp = 0; v.alvo = null; J.ev.push({ t: 'morte', x: v.x, z: v.z, p, de, super: v.super }); if (p.chefe) premiar(v); else if (de && de.vivo) { ganhar(de, 16 + J.t * .06, 4, v.x, v.z); subir(de, 2); } return; }
      if (p.raca === 'morto' && !v.extra && rnd() * 100 < p.st.tr) { v.hp = v.max * .5; J.ev.push({ t: 'levanta', x: v.x, z: v.z }); return; }
      v.morto = .001; v.hp = 0; v.alvo = null; p.baixas++; J.ev.push({ t: 'morte', x: v.x, z: v.z, p, de, super: v.super });
      if (!de || amigo(de, p) || de.selvagem) return;
      de.mortes++;
      if (!de.vivo || (v.extra && !v.super && !v.alma)) return;
      const ouro = (9 + p.poderio * .45) * (de.raca === 'goblin' ? 1 + de.st.tr / 100 : 1) * de.st.premio;
      ganhar(de, ouro * (v.super ? 4 : v.alma ? CHAMADO.ouro : 1), v.alma ? 0 : 2.2 + p.poderio * .06, v.x, v.z);
      if (!v.alma) subir(de, v.super ? 6 : 1);
    }
    function derrubar(b, de) {
      b.vivo = false; b.hp = 0; obras++; J.ev.push({ t: 'queda', b, x: b.x, z: b.z });
      if (de && de.vivo && !amigo(de, b.p)) ganhar(de, b.tipo === 'torre' ? 24 : 160, b.tipo === 'torre' ? 8 : 50, b.x, b.z);
      if (b.tipo !== 'garagem') return;
      const p = b.p; p.muro = []; p.estaca = 0;
      for (const q of p.grupo) { q.vivo = false; q.quem = de; q.caiuEm = J.t; }
      p.predios.forEach(q => { if (q.vivo) { q.vivo = false; J.ev.push({ t: 'queda', b: q, x: q.x, z: q.z }); } });
      J.un.forEach(u => { if (u.p.base === p && !u.morto) { u.morto = .001; u.hp = 0; } });
      // o lugar é do time, e só sai quando a última garagem dele cai
      const v = J.js.filter(q => q.vivo), sobram = new Set(v.map(q => q.time)); if (!sobram.has(p.time)) J.js.forEach(q => { if (amigo(q, p)) q.lugar = sobram.size + 1; });
      J.ev.push({ t: 'fora', p, de });
      if (sobram.size <= 1) { J.fim = v[0] || de; J.js.forEach(q => { if (amigo(q, J.fim)) q.lugar = 1; }); J.ev.push({ t: 'fim', p: J.fim }); }
    }
    // ja: quem esta mesma chuva (meteoros ou bombas) já acertou; do segundo golpe em diante, só 30% do dano
    const area = (x, z, R, d, de, f, ja) => { perto(unG, x, z, R, u => { if (!amigo(u.p, de) && !u.morto && Math.hypot(u.x - x, u.z - z) < R + u.r) { ferir(u, ja && ja.has(u) ? d * .3 : d, de); if (ja) ja.add(u); if (f) f(u); } });
      for (const p of J.bases) if (!amigo(p, de) && p.vivo && Math.abs(p.x - x) < 14 && Math.abs(p.z - z) < 14) for (const b of p.predios) if (b.vivo && Math.hypot(b.x - x, b.z - z) < R + b.r) ferir(b, d * .5, de); };

    /* ---- poderes ---- */
    const inimigoPerto = (x, z, p, R, predio) => { let m = null, md = R;
      perto(unG, x, z, R, u => { if (!amigo(u.p, p) && !u.morto && !escondido(u)) { const d = Math.hypot(u.x - x, u.z - z) - u.r; if (d < md) { md = d; m = u; } } });
      if (!m && predio) for (const q of J.bases) if (!amigo(q, p) && q.vivo && Math.abs(q.x - x) < 9 + R && Math.abs(q.z - z) < 9 + R) for (const b of q.predios) if (b.vivo) { const d = Math.hypot(b.x - x, b.z - z) - b.r - (b.tipo === 'torre' ? 1 : 0); if (d < md) { md = d; m = b; } }
      return m; };
    J.poder = p => {
      if (!p.vivo || p.cdPoder > 0) return false; const us = J.tropa(p); if (!us.length) return false;
      const S = p.st, luta = us.filter(u => u.alvo), g = luta.length ? luta : us, c = { x: g.reduce((a, u) => a + u.x, 0) / g.length, z: g.reduce((a, u) => a + u.z, 0) / g.length };
      if (p.raca === 'orc') p.fx.grito = S.pod;
      if (p.raca === 'anao') p.fx.pedra = S.pod;
      if (p.raca === 'humano') { p.fx.bencao = 8; us.forEach(u => u.escudo = u.max * S.pod / 100); }
      if (p.raca === 'elfo') { p.fx.fumaca = S.pod; J.un.forEach(u => { if (u.alvo && u.alvo.p === p && !u.alvo.tipo) { u.alvo = u.foco = null; u.golpe = 0; } }); }
      if (p.raca === 'anjo') p.fx.grito = 4;
      if (p.raca === 'troll' || p.raca === 'anjo') us.forEach(u => u.hp = Math.min(u.max, u.hp + u.max * S.pod / 100));
      if (p.raca === 'morto') for (let k = 0; k < S.pod; k++) { const a = k * 6.283 / S.pod, u = nascer(p, c.x + Math.cos(a) * 1.8, c.z + Math.sin(a) * 1.8, { vive: 25 }); u.ordem = us[0].ordem && { ...us[0].ordem }; }
      if (p.raca === 'mino') { const ja = new Set(); us.forEach(m => perto(unG, m.x, m.z, 3.2, u => { if (!amigo(u.p, p) && !u.morto && !ja.has(u) && Math.hypot(u.x - m.x, u.z - m.z) < 3.2) ja.add(u); })); ja.forEach(u => { u.atord = 2; ferir(u, (10 + S.dano * .8) * S.pod / 100, p); }); }
      if (p.raca === 'goblin') { const ja = new Set(); let k = 0; for (const u of g) { if (k >= 12) break; const v = inimigoPerto(u.x, u.z, p, 8, true); if (v) { J.voo.push({ t: 'bomba', x: u.x, z: u.z, ax: v.x, az: v.z, k: 0, dur: .55 + k * .04, p, d: (6 + S.dano * 2.2) * S.pod / 100, R: 1.6, ja }); k++; } } if (!k) return false; }
      if (p.raca === 'demonio') { const al = []; perto(unG, c.x, c.z, 12, u => { if (!amigo(u.p, p) && !u.morto) al.push(u); }); if (!al.length) { const b = inimigoPerto(c.x, c.z, p, 12, true); if (!b) return false; al.push(b); }
        const ja = new Set(); for (let k = 0; k < 6; k++) { const v = al[Math.floor(rnd() * al.length)]; J.voo.push({ t: 'meteoro', x: v.x - 5, z: v.z - 5, ax: v.x + rnd() * 1.6 - .8, az: v.z + rnd() * 1.6 - .8, k: -k * .2, dur: .7, p, d: (8 + S.dano * 1.3) * S.pod / 100, R: 1.6, ja }); } }
      p.cdPoder = S.espera; J.ev.push({ t: 'poder', p, x: c.x, z: c.z }); return true;
    };

    /* ---- caminho: quando há algo no meio, a tropa dá a volta pelo lado mais curto (A* numa grade) ----
       A grade reserva o espaço do corpo e uma margem para as curvas. Garagem ou torre que cai abre passagem. */
    const LQ = .8, QX = Math.ceil((LX * 2 + 2) / LQ), QZ = Math.ceil((LZ * 2 + 2) / LQ), qx = x => Math.max(0, Math.min(QX - 1, Math.floor((x + LX + 1) / LQ))), qz = z => Math.max(0, Math.min(QZ - 1, Math.floor((z + LZ + 1) / LQ))), noX = i => (i + .5) * LQ - LX - 1, noZ = i => (i + .5) * LQ - LZ - 1;
    const porte = u => u.r <= .8 ? 0 : !unificado || u.r <= 1.41 ? 1 : 2;
    const FOLGA = unificado ? [.84, 1.33, 1.55] : [.42, .95], ROTAS = 3, fechado = FOLGA.map(() => new Uint8Array(QX * QZ)), custo = new Float32Array(QX * QZ), veio = new Int32Array(QX * QZ), visto = new Int32Array(QX * QZ), feito = new Int32Array(QX * QZ); let vez = 0, obras = 0, cerca = 0, rotas = 0, limiteRotas = ROTAS;   // ROTAS: quantas se calculam por passo; o resto espera o próximo
    function cercar() {
      fechado.forEach((g, t) => { g.fill(0); const tapa = o => { const R = o.r + FOLGA[t], k = Math.ceil(R / LQ) + 1, a = qx(o.x), b = qz(o.z); for (let j = Math.max(0, b - k); j <= Math.min(QZ - 1, b + k); j++) for (let i = Math.max(0, a - k); i <= Math.min(QX - 1, a + k); i++) if (Math.hypot(noX(i) - o.x, noZ(j) - o.z) < R) g[j * QX + i] = 1; }; J.ob.forEach(tapa); for (const p of J.bases) p.muro.forEach(tapa); for (const p of J.bases) if (p.vivo) p.predios.forEach(b => b.vivo && tapa(b));
        for (const p of J.bases) if (p.estaca) { const R = p.estaca + FOLGA[t]; for (let j = qz(p.z - R); j <= qz(p.z + R); j++) for (let i = qx(p.x - R); i <= qx(p.x + R); i++) if (naEstaca(p, noX(i), noZ(j), FOLGA[t])) g[j * QX + i] = 1; } });
    }
    cercar();
    // dá para ir em linha reta? Quem já está encostado em algo pode sair; a menos de 'para' do destino, não importa o que há
    function reta(t, ax, az, bx, bz, para = 0) { const g = fechado[t], x = bx - ax, z = bz - az, d = Math.hypot(x, z), n = Math.ceil(d / .4); let saiu = false; for (let k = 1; k <= n; k++) { const f = d * k / n; if (d - f < para) return true; if (!g[qz(az + z * k / n) * QX + qx(ax + x * k / n)]) saiu = true; else if (saiu || f > .6) return false; } return true; }
    const hQ = [], hF = [];   // fila de prioridade
    const poe = (q, f) => { let i = hQ.length; hQ.push(q); hF.push(f); while (i) { const a = i - 1 >> 1; if (hF[a] <= f) break; hQ[i] = hQ[a]; hF[i] = hF[a]; i = a; } hQ[i] = q; hF[i] = f; };
    const tira = () => { const topo = hQ[0], q = hQ.pop(), f = hF.pop(), n = hQ.length; if (n) { let i = 0; for (;;) { let c = i * 2 + 1; if (c >= n) break; if (c + 1 < n && hF[c + 1] < hF[c]) c++; if (hF[c] >= f) break; hQ[i] = hQ[c]; hF[i] = hF[c]; i = c; } hQ[i] = q; hF[i] = f; } return topo; };
    function aberto(t, x, z, dx, dz) {   // o quadrinho livre mais perto de (x, z); entre os iguais, o do lado de (dx, dz)
      const g = fechado[t], ti = qx(x), tj = qz(z); if (!g[tj * QX + ti]) return [ti, tj];
      for (let R = 1; R < 8; R++) { let m = 1e9, w = null; for (let b = -R; b <= R; b++) for (let a = -R; a <= R; a++) { const i = ti + a, j = tj + b; if (Math.max(Math.abs(a), Math.abs(b)) !== R || i < 0 || j < 0 || i >= QX || j >= QZ || g[j * QX + i]) continue; const d = Math.hypot(noX(i) - x, noZ(j) - z) + Math.hypot(noX(i) - dx, noZ(j) - dz) * .5; if (d < m) { m = d; w = [i, j]; } } if (w) return w; }
      return [ti, tj];
    }
    function rota(t, x, z, X, Z, para = 0) {   // as viradas até lá; se não dá para chegar, até o lugar mais perto
      const g = fechado[t], [ai, aj] = aberto(t, x, z, x, z), A = aj * QX + ai, [ti, tj] = para < 1 ? aberto(t, X, Z, x, z) : [qx(X), qz(Z)];
      const alto = (i, j) => { const a = Math.abs(i - ti), b = Math.abs(j - tj); return a > b ? a + b * .414 : b + a * .414; }, chega = Math.max(.5, (para - .3) / LQ); let fim = A, melhor = 1e9, voltas = 0; vez++; hQ.length = hF.length = 0; custo[A] = 0; veio[A] = -1; visto[A] = vez; poe(A, 0);
      while (hQ.length && voltas++ < 9000) { const q = tira(); if (feito[q] === vez) continue; feito[q] = vez; const i = q % QX, j = (q - i) / QX, h = alto(i, j); if (h < melhor) { melhor = h; fim = q; if (h < chega) break; }
        for (let b = -1; b <= 1; b++) for (let a = -1; a <= 1; a++) { const m = i + a, k = j + b; if (!a && !b || m < 0 || k < 0 || m >= QX || k >= QZ) continue; const w = k * QX + m; if (g[w] || a && b && (g[j * QX + m] || g[k * QX + i])) continue;
          const c = custo[q] + (a && b ? 1.414 : 1); if (visto[w] === vez && custo[w] <= c) continue; visto[w] = vez; custo[w] = c; veio[w] = q; poe(w, c + alto(m, k)); } }
      const l = []; for (let q = fim; q !== -1; q = veio[q]) l.push([noX(q % QX), noZ(Math.floor(q / QX))]); l.reverse();
      const r = []; let ax = x, az = z, k = 0; while (k < l.length) { let m = k; for (let n = Math.min(l.length - 1, k + 60); n > k; n--) if (reta(t, ax, az, l[n][0], l[n][1])) { m = n; break; } r.push(l[m]); [ax, az] = l[m]; k = m + 1; } return r;
    }
    // para onde pisar agora: a próxima virada, ou nada se dá para ir direto
    function rumo(u, x, z, para) {
      const t = porte(u);
      let c = u.cam;
      const outro = !c || c.obra !== obras || (unificado && c.para !== para) || Math.hypot(c.x - x, c.z - z) > 1.5;
      if (outro || J.t >= c.ate) {
        if (reta(t, u.x, u.z, x, z, unificado ? para : para + .3)) c = u.cam = { x, z, para, obra: obras, l: null, ate: J.t + .4 + u.id % 7 * .05 };
        else if (rotas < limiteRotas) {
          rotas++;
          c = u.cam = { x, z, para, obra: obras, l: rota(t, u.x, u.z, x, z, para), ate: J.t + 2 + u.id % 7 * .1 };
        } else if (outro) {
          if (!unificado) return null;
          // Enquanto espera o A*, só avança pelo trecho visível.
          const f = Math.min(1, 1.2 / Math.hypot(x - u.x, z - u.z));
          return reta(t, u.x, u.z, u.x + f * (x - u.x), u.z + f * (z - u.z)) ? null : false;
        }
      }
      const l = c.l;
      while (l && l.length) {
        const d = Math.hypot(l[0][0] - u.x, l[0][1] - u.z);
        // Só corta a curva se já couber no próximo trecho.
        if ((unificado ? d > .16 : d >= .7) && !(d < 2 && l.length > 1 && reta(t, u.x, u.z, l[1][0], l[1][1]))) break;
        l.shift();
      }
      return l && l.length ? l[0] : null;
    }

    /* ---- peões ---- */
    function andar(u, x, z, dt, para) {
      let dx = x - u.x, dz = z - u.z, d = Math.hypot(dx, dz); if (d <= para) return true;
      const vira = rumo(u, x, z, para); if (vira === false) return false; if (vira) { dx = vira[0] - u.x; dz = vira[1] - u.z; d = Math.hypot(dx, dz) || .01; para = 0; }
      let v = u.p.st.vel * dt * (u.super ? .92 : 1); const nx = dx / d, nz = dz / d; u.mx = nx; u.mz = nz;
      if (v > d - para) v = d - para;
      u.x += nx * v; u.z += nz * v; u.quer = Math.atan2(nx, nz); u.anda = 1; return false;
    }
    function peao(u, dt) {
      const p = u.p, S = p.st; u.px = u.x; u.pz = u.z; u.anda = 0; u.flash = Math.max(0, u.flash - dt * 6); u.nasc = Math.max(0, u.nasc - dt);
      if (u.morto) { u.morto += dt; return; }
      if (u.vive && (u.vive -= dt) <= 0) { u.morto = .001; u.hp = 0; J.ev.push({ t: 'some', x: u.x, z: u.z }); return; }
      if (u.fogo > 0) { u.ult = J.t; u.fogo -= dt; u.hp -= u.fogoD * dt * escudoGuardiao(p); if (u.hp <= 0) { morrer(u, u.fogoP); if (u.morto) return; } }
      let cura = (p.raca === 'troll' ? S.tr / 100 : 0) + S.regen; if (p.selvagem && !u.alvo && J.t - u.ult > CALMA) cura += .08; if (p.vivo && Math.abs(u.x - p.x) < 7 && Math.abs(u.z - p.z) < 7) cura += S.cura;
      if (cura && u.hp < u.max) u.hp = Math.min(u.max, u.hp + u.max * cura * dt * (u.super ? .3 : 1));
      if (u.atord > 0) { u.atord -= dt; u.golpe = 0; return; }
      const rapido = p.fx.grito > 0 ? 1.25 : 1; u.cd -= dt * rapido; const O = u.ordem, foge = O && O.t === 'mov';
      const vale = a => a && (a.tipo ? a.vivo : !a.morto && !escondido(a));
      if (!vale(u.foco)) u.foco = null; if (!vale(u.alvo)) { u.alvo = null; u.golpe = 0; }
      if (!foge && (u.busca -= dt) <= 0) { u.busca = .22 + rnd() * .12; if (p.raca === 'humano') { let k = 0; perto(unG, u.x, u.z, 2.6, o => { if (o.p === p && o !== u && !o.morto) k++; }); u.junto = k > 1; }
        if (u.foco) u.alvo = u.foco; else if (!u.golpe) { const v = inimigoPerto(u.x, u.z, p, 6.8, !p.selvagem); if (v) u.alvo = v; else if (u.alvo && Math.hypot(u.alvo.x - u.x, u.alvo.z - u.z) > 9) u.alvo = null; }
        if (!O && u.alvo && !u.foco && Math.hypot(u.x - u.casa.x, u.z - u.casa.z) > (u.casa.r || PERSEGUE)) { u.alvo = null; u.ordem = { t: 'mov', ...u.casa }; } }
      const a = u.alvo; if (a && u.ronda) u.ronda.luta = J.t;
      if (a && !foge) {
        const d = Math.hypot(a.x - u.x, a.z - u.z), al = u.r + a.r + (S.alc || (p.selvagem ? .5 : PERTO)) + (u.super ? .5 : 0);
        if (d <= al || u.golpe) {
          u.quer = Math.atan2(a.x - u.x, a.z - u.z);
          if (u.golpe) { if ((u.golpe -= dt * rapido) <= 0) { u.golpe = 0; if (d <= al + 1) bater(u, a); } }
          else if (u.cd <= 0) { u.cd = S.atk; u.golpe = S.atk * .5; }
        } else andar(u, a.x, a.z, dt, al - .15);
      } else if (O) {
        if (andar(u, O.x, O.z, dt, .25)) { u.ordem = null; u.casa = { x: O.x, z: O.z, r: O.r }; }
      } else if (u.ronda) rondar(u, dt); else if (Math.hypot(u.x - u.casa.x, u.z - u.casa.z) > 2.5) andar(u, u.casa.x, u.casa.z, dt, .5);
    }
    function bater(u, a) {
      const p = u.p, S = p.st; let d = S.dano * AURAS[u.raridade || 0].dano * (.88 + rnd() * .24) * (u.super ? S.sDano : u.alma ? CHAMADO.forca : 1), cr = false;
      if (p.raca === 'orc') d *= 1 + S.tr / 100 * (1 - u.hp / u.max); if (u.junto) d *= 1 + S.tr / 100; if (p.fx.grito > 0) d *= 1.35; if (p.fx.fumaca > 0) d *= 1.4;
      if (p.classe === 'guerreiro' && u.ini !== a) { u.ini = a; d *= 1 + S.tc / 100; } if (p.classe === 'ladino' && a.hp < a.max * .5) d *= 1 + S.tc / 100;
      if (rnd() < S.crit) { d *= 2; cr = true; }
      if (!S.alc) { acertar(u, a, d, cr); return; }
      const dur = Math.max(.12, Math.hypot(a.x - u.x, a.z - u.z) / 21); for (let k = p.classe === 'arqueiro' && rnd() * 100 < S.tc ? 2 : 1; k--;) J.voo.push({ t: p.K.tiro, x: u.x, z: u.z, v: a, k: 0, dur: dur + k * .09, p, u, d, cr });
    }
    function acertar(u, a, d, cr, longe) {   // o golpe chega: na hora, ou quando a flecha ou a magia alcança o alvo
      const p = u.p, S = p.st;
      J.ev.push({ t: 'golpe', x: a.x, z: a.z, u, cr, d, pr: !!a.tipo });
      if (p.raca === 'demonio' && !a.tipo) { a.fogo = 3; a.fogoD = d * S.tr / 300; a.fogoP = p; }
      ferir(a, d, p, u, longe);
      if (p.classe === 'sacerdote') { let m = null, pior = .98; perto(unG, u.x, u.z, 6, o => { if (amigo(o.p, p) && !o.morto && o.hp / o.max < pior && Math.hypot(o.x - u.x, o.z - u.z) < 6) { pior = o.hp / o.max; m = o; } }); if (m) { m.hp = Math.min(m.max, m.hp + S.tc); if (u.id % 3 === 0) J.ev.push({ t: 'bencao', x: m.x, z: m.z }); } }
      const spl = (u.super ? .5 : p.raca === 'mino' ? S.tr / 100 : 0) + (p.classe === 'mago' ? S.tc / 100 : 0) + S.volta;
      if (p.chefe && (u.pisa = (u.pisa || 0) + 1) % 3 === 0) { J.ev.push({ t: 'pisao', x: u.x, z: u.z }); perto(unG, u.x, u.z, 5, o => { if (!amigo(o.p, p) && !o.morto && Math.hypot(o.x - u.x, o.z - u.z) < 5) { o.atord = .8; ferir(o, d * .5, p); } }); }
      if (spl) perto(unG, a.x, a.z, 2, o => { if (o !== a && !amigo(o.p, p) && !o.morto && Math.hypot(o.x - a.x, o.z - a.z) < 1.9) ferir(o, d * spl, p); });
    }
    const saindo = u => u.p.humano && u.ordem && u.ordem.t === 'mov';   // a tropa de quem joga passa entre os inimigos quando recebe ordem de ir
    function empurrar(dt) {
      rotas = 0; if (unificado) limiteRotas = Math.max(ROTAS, Math.min(12, Math.ceil(J.un.length / 48))); if (murou) { murou = false; obras++; } if (cerca !== obras) { cerca = obras; cercar(); }
      unG.forEach(c => c.length = 0); for (const u of J.un) if (!u.morto) unG[cel(u.x, u.z)].push(u);
      for (const u of J.un) { if (u.morto) continue;
        perto(unG, u.x, u.z, 2.2, o => { if (o.id <= u.id) return; let dx = o.x - u.x, dz = o.z - u.z, d = Math.hypot(dx, dz), m = u.r + o.r; if (d >= m) return; if (d < .01) { dx = rnd() - .5; dz = rnd() - .5; d = Math.hypot(dx, dz) || 1; }
          const sai = o.p !== u.p && (saindo(u) || saindo(o));
          const f = (m - d) / d * (sai ? .1 : .45), wu = o.r / m, wo = u.r / m; u.x -= dx * f * wu; u.z -= dz * f * wu; o.x += dx * f * wo; o.z += dz * f * wo; });
        const bate = o => { const dx = u.x - o.x, dz = u.z - o.z, d = Math.hypot(dx, dz) || .01, m = u.r * .8 + o.r; if (d >= m) return; const nx = dx / d, nz = dz / d; u.x = o.x + nx * m; u.z = o.z + nz * m;
          if (u.anda) { let s = -nz * u.mx + nx * u.mz; s = Math.abs(s) < .05 ? (u.id % 2 ? 1 : -1) : Math.sign(s); u.x += -nz * s * u.p.st.vel * dt * .8; u.z += nx * s * u.p.st.vel * dt * .8; } };
        perto(obG, u.x, u.z, 1.6, bate);
        for (const p of J.bases) if (p.vivo && Math.abs(p.x - u.x) < 11 && Math.abs(p.z - u.z) < 11) { for (const b of p.predios) if (b.vivo) bate(b); if (Math.max(Math.abs(p.x - u.x), Math.abs(p.z - u.z)) > 7.5) p.muro.forEach(bate); }
        // estacas: empurra para fora ou para a entrada, o que estiver mais perto
        for (const p of J.bases) if (p.estaca && naEstaca(p, u.x, u.z, u.r * .8)) { const a = u.x - p.x, b = u.z - p.z, deitado = Math.abs(a) > Math.abs(b), M = Math.max(Math.abs(a), Math.abs(b)), k = Math.min(Math.abs(a), Math.abs(b)), fora = p.estaca + u.r, vao = Math.max(0, ABERTURA(p.murado) - u.r * .8), sinal = v => v < 0 ? -1 : 1;
          if (fora - M <= k - vao) { if (deitado) u.x = p.x + sinal(a) * fora; else u.z = p.z + sinal(b) * fora; } else if (deitado) u.z = p.z + sinal(b) * vao; else u.x = p.x + sinal(a) * vao; }
        u.x = Math.max(-LX, Math.min(LX, u.x)); u.z = Math.max(-LZ, Math.min(LZ, u.z));
        if (u.ordem) { const O = u.ordem, d = Math.hypot(O.x - u.x, O.z - u.z); if (u.meta !== O || d < u.menos - .15) { u.meta = O; u.menos = d; u.trava = 0; } else if (u.anda && (u.trava += dt) > (u.cam && u.cam.l && u.cam.l.length ? 4 : .9) && d < 4) { u.ordem = null; u.casa = { x: u.x, z: u.z, r: O.r }; } }   // perto e sem avançar: o lugar está ocupado, fica por aqui
        if (u.quer !== undefined) { let q = u.quer - u.rot; q = Math.atan2(Math.sin(q), Math.cos(q)); u.rot += q * Math.min(1, dt * 12); }
      }
    }

    /* ---- IA ---- */
    const GOSTO = { anjo: { comida: 2, elmo: 1 }, orc: { arma: 3 }, goblin: { luvas: 2, comida: 2 }, morto: { comida: 4 }, anao: { escudo: 3 }, troll: { elmo: 3 }, mino: { elmo: 2, arma: 2 }, demonio: { arma: 3, luvas: 1 }, elfo: { luvas: 3 }, humano: { arma: 1, elmo: 1, escudo: 1 } };
    function pensar(p) {
      const I = p.ia, us = J.tropa(p), casa = us.filter(u => !u.onda), onda = us.filter(u => u.onda);
      if (p.ofertas.length) { const o = p.ofertas[0]; J.escolher(p, o[Math.floor(rnd() * o.length)]); }
      while (p.pontos) { const k = ['raca', 'raca', 'classe', 'classe', 'critico', 'roubo', 'poder', 'super'][Math.floor(rnd() * 8)]; if (!J.talento(p, k) && Object.values(p.tal).every(v => v >= MAX_TAL)) break; }
      for (let v = 0; v < 3; v++) { if (!I.quer) { const w = { arma: 4, elmo: 4, escudo: 3, costas: 1, luvas: 2, comida: 4, torre: .9, fogueira: .4, mina: J.t < 420 ? 2 : 0 }; for (const k in GOSTO[p.raca]) w[k] += GOSTO[p.raca][k]; const ks = Object.keys(w).filter(k => J.temVaga(p, k)); let s = ks.reduce((a, k) => a + w[k], 0) * rnd(); I.quer = ks.find(k => (s -= w[k]) <= 0) || ks[0]; if (!I.quer) break; }
        if (!J.temVaga(p, I.quer) || J.comprar(p, I.quer)) I.quer = null; else { if (LOJA[I.quer].custo(p.up[I.quer])[1] > p.madeira && rnd() < .3) I.quer = null; break; } }
      let nIni = 0, ix = 0, iz = 0; perto(unG, p.x, p.z, 13, u => { if (!amigo(u.p, p) && !u.morto && Math.hypot(u.x - p.x, u.z - p.z) < 13) { nIni++; ix += u.x; iz += u.z; } });
      const lutando = us.filter(u => u.alvo && !u.alvo.tipo).length;
      if (lutando >= 4 && p.cdPoder <= 0 && rnd() < [.15, .4, .6, 1][J.contra[p.i] ? dif : 1] && (p.raca !== 'troll' || us.reduce((a, u) => a + u.hp / u.max, 0) / us.length < .65)) J.poder(p);
      if (nIni >= 2) { I.caca = null; ix /= nIni; iz /= nIni; const def = nIni > casa.length ? us : casa; J.ordenar(def.filter(u => !u.alvo), ix, iz); if (nIni > us.length * .8 && p.gar.hp < p.gar.max * .8) J.chamarSuper(p); return; }
      if (onda.length) {
        if (!I.alvo || !I.alvo.vivo) I.alvo = null;
        if (onda.length < I.tam * .3 || !I.alvo) { onda.forEach(u => u.onda = false); J.ordenar(onda, p.enc.x, p.enc.z, I.alvo ? 'mov' : 'atk'); I.espera = 5 + rnd() * 10; }
        else { const par = onda.filter(u => !u.ordem && !u.alvo); if (par.length) { const b = I.alvo.predios.find(q => q.vivo && q.tipo === 'torre' && rnd() < .5) || I.alvo.gar; J.ordenar(par, b.x + (rnd() - .5), b.z + (rnd() - .5)); } if (p.ouro > 260 && p.cdSuper <= 0 && rnd() < (dif === 3 && J.contra[p.i] ? 1 : .2)) { const s = J.chamarSuper(p); if (s) { s.onda = true; J.ordenar([s], I.alvo.x, I.alvo.z); } } }
      } else {
        // caçar selvagens por perto: o ouro e a cartinha valem a saída
        if (I.caca) { if (I.caca.morto) I.caca = J.un.find(u => u.p === I.caca.p && u.grupo === I.caca.grupo && !u.morto) || null; const fora = casa.filter(u => Math.hypot(u.x - p.x, u.z - p.z) > 8);
          if (!I.caca || casa.length < 3 || J.t > I.cacaFim) { I.caca = null; J.ordenar(fora, p.enc.x, p.enc.z, 'mov'); } else J.ordenar(casa.filter(u => !u.alvo && !u.ordem), I.caca.x, I.caca.z); return; }
        if (casa.length >= Math.max(5, p.st.cap * .6) && rnd() < .3) { let v = null, vd = 1e9; for (const u of J.un) if (u.p.selvagem && !u.morto && (!u.p.chefe || casa.length >= p.st.cap * .8)) { const d = Math.hypot(u.x - p.x, u.z - p.z) - (u.p.chefe ? 8 : 0); if (d < 36 && d < vd) { vd = d; v = u; } }
          if (v) { I.caca = v; I.cacaFim = J.t + 50; J.ordenar(casa, v.x, v.z); return; } }
        const b = J.baus.find(b => Math.hypot(b.x - p.x, b.z - p.z) < 27); if (b && casa.length > 4 && !I.bau) { I.bau = b; J.ordenar(casa.slice(0, 3), b.x, b.z); } if (I.bau && !J.baus.includes(I.bau)) { I.bau = null; J.ordenar(casa.filter(u => Math.hypot(u.x - p.x, u.z - p.z) > 8), p.enc.x, p.enc.z); }
        if ((I.espera -= 1) <= 0 && casa.length >= p.st.cap * (.75 + rnd() * .2)) {
          let m = null, mv = 1e9; for (const q of J.js) if (!amigo(q, p) && q.vivo) { const v = Math.hypot(q.x - p.x, q.z - p.z) - (J.js.some(o => o !== p && amigo(o, p) && o.ia.alvo === q) ? 18 : 0) + q.gar.hp / 110 + conta(q) * .7 + rnd() * 16 + (q.humano ? [16, 5, 0, -8][dif] : 0); if (v < mv) { mv = v; m = q; } }
          if (m) { I.alvo = m; const vai = J.t > 420 ? casa : casa.slice(0, Math.ceil(casa.length * .85)); vai.forEach(u => u.onda = true); I.tam = vai.length; J.ordenar(vai, m.x + (rnd() - .5) * 6, m.z + (rnd() - .5) * 6); }
        }
      }
    }

    /* ---- passo ---- */
    /* acontecimentos do mapa: baú, grupo de Trogloditas e chefe surgem do nada, em hora e lugar sorteados.
       Com mais jogadores, os selvagens vêm mais vezes. */
    const entre = ([a, b], v = 1) => (a + rnd() * (b - a)) / v, MUITOS = Math.max(1, n / 3), vivos = q => { let c = 0; for (const u of J.un) if (u.p === q && !u.morto) c++; return c; };
    let proxRaro = CAPTURA.cada, proxBau = 30, proxMobs = entre(MOBS.primeiro), proxChefe = entre(CHEFE.primeiro), grupo = 0;
    const lugar = (base, livre, margem = 4) => { for (let k = 0; k < 40; k++) { const x = (rnd() * 2 - 1) * (LX - margem), z = (rnd() * 2 - 1) * (LZ - margem); if (longe(x, z, base) && J.ob.every(o => Math.hypot(o.x - x, o.z - z) > livre) && !J.un.some(u => u.p.selvagem && !u.morto && Math.hypot(u.x - x, u.z - z) < 11)) return [x, z]; } return null; };
    const mora = (u, x, z, ronda) => { u.casa = { x, z, r: 8 }; u.grupo = grupo; u.rot = rnd() * 6.283; u.ronda = ronda; u.ox = x - ronda.cx; u.oz = z - ronda.cz; }, novaRonda = l => ({ cx: l[0], cz: l[1], x: null, z: 0, sai: J.t + 2, ate: 0, luta: -99 });
    // o próximo ponto da ronda: longe das bases, e o caminho até lá também
    function destino(x, z) {
      const sai = longe(x, z, 15) ? 15 : longe(x, z, 13) ? 12.9 : 10; let perto = null, pd = 1e9; for (let k = 0; k < 60; k++) { const X = (rnd() * 2 - 1) * (LX - 4), Z = (rnd() * 2 - 1) * (LZ - 4), d = Math.hypot(X - x, Z - z); if (d < 9 || !longe(X, Z, 15.5) || !J.ob.every(o => Math.hypot(o.x - X, o.z - Z) > 2.4)) continue;
        let livre = true; for (let a = 3; a < d && livre; a += 3) livre = longe(x + (X - x) * a / d, z + (Z - z) * a / d, a < 9 ? sai : 15); if (livre) return [X, Z]; if (d < pd) { pd = d; perto = [X, Z]; } } return perto;
    }
    // chefe e Trogloditas andam pelo mapa; se alguém do grupo está lutando, os outros esperam, e depois a ronda continua
    function rondar(u, dt) {
      const g = u.ronda; u.casa = { x: u.x, z: u.z, r: 8 }; if (J.t - g.luta < 2) return;
      if (g.x === null) { if (J.t < g.sai) return; const l = destino(u.x, u.z); if (!l) { g.sai = J.t + 3; return; } [g.x, g.z] = l; g.ate = J.t + Math.hypot(g.x - u.x, g.z - u.z) / (u.p.st.vel * PASSEIO) * 1.6 + 4; }
      if (andar(u, g.x + u.ox, g.z + u.oz, dt * PASSEIO, .4) || J.t > g.ate) { g.x = null; g.sai = J.t + entre([1.5, 4]); }
    }
    function surgir() {
      if (J.t >= proxMobs) { proxMobs = J.t + entre(MOBS.cada, MUITOS); const l = vivos(J.selva) < Math.ceil(n / 2) * 5 && lugar(15.5, 2.2);
        if (l) { grupo++; J.forca(J.selva, Math.max(2, Math.round(J.t / 30 * 100) / 100)); const ronda = novaRonda(l), tamanho = MOBS.grupos[Math.floor(rnd() * MOBS.grupos.length)]; for (let i = 0; i < tamanho; i++) { const a = i / tamanho * 6.283, x = l[0] + Math.cos(a) * 1.5, z = l[1] + Math.sin(a) * 1.5; mora(nascer(J.selva, x, z), x, z, ronda); } J.ev.push({ t: 'mobs', x: l[0], z: l[1] }); } }
      if (J.t >= proxChefe) { const l = vivos(J.chefao) < Math.ceil(n / 5) && lugar(16.5, 2.8); proxChefe = J.t + (l ? entre(CHEFE.cada, Math.max(1, n / 5)) : 8);
        if (l) { grupo++; J.forca(J.chefao, Math.max(1, J.t / 150)); const u = nascer(J.chefao, l[0], l[1], { super: true }); const sorte = rnd(); u.raridade = AURAS.findIndex(a => sorte < a.ate); u.hp = u.max = J.vidaSelvagem(u); u.conta = {}; mora(u, l[0], l[1], novaRonda(l)); J.ev.push({ t: 'chefe', raridade: u.raridade, x: l[0], z: l[1] }); } }
    }
    // em quem a torre atira: os mais perto dela, entre os que estão ao alcance e os que já entraram na base
    function naMira(b) {
      const p = b.p, l = []; perto(unG, p.x, p.z, 7 + TORRE.alc + 2, u => { if (amigo(u.p, p) || u.morto || escondido(u)) return; const d = Math.hypot(u.x - b.x, u.z - b.z) - u.r; if (d < TORRE.alc || Math.abs(u.x - p.x) < TORRE.base && Math.abs(u.z - p.z) < TORRE.base) l.push([d, u]); });
      return l.sort((a, c) => a[0] - c[0] || a[1].id - c[1].id).slice(0, p.st.alvos).map(q => q[1]);
    }
    J.passo = dt => {
      if (J.fim) { for (const u of J.un) peao(u, dt); empurrar(dt); return; }
      J.t += dt;
      if (!J.ruina && J.t > J.ruinaEm) { J.ruina = true; J.ev.push({ t: 'ruina' }); } if (!J.ruina) surgir();
      for (const p of J.js) { if (!p.vivo) continue;
        ganhar(p, dt * p.st.renda, dt * p.st.rendaM); subir(p, dt * XP_SOZINHO); p.cdPoder = Math.max(0, p.cdPoder - dt); p.cdSuper = Math.max(0, p.cdSuper - dt); for (const k in p.fx) p.fx[k] = Math.max(0, p.fx[k] - dt);
        if (conta(p) < p.st.cap) { if ((p.nasc -= dt) <= 0) { p.nasc = p.st.nasce; const u = nascer(p, p.x + p.saidaX * 3.2, p.z + p.saidaZ * 3.2); J.ordenar([u], p.enc.x + (rnd() - .5) * 4, p.enc.z + (rnd() - .5) * 4); J.ev.push({ t: 'nasce', p, x: u.x, z: u.z }); } } else p.nasc = p.st.nasce;
        if (p.classe === 'invocador' && (p.cdChama -= dt) <= 0) { p.cdChama = .5; const g = J.un.filter(u => u.p === p && !u.morto && u.alvo && !u.extra); if (g.length) { p.cdChama = CHAMADO.cada; const c = g[Math.floor(rnd() * g.length)]; for (let k = 0; k < p.st.tc; k++) { const a = k * 6.283 / p.st.tc, u = nascer(p, c.x + Math.cos(a) * 1.3, c.z + Math.sin(a) * 1.3, { vive: CHAMADO.vive, alma: true }); u.ordem = c.ordem && { ...c.ordem }; u.onda = c.onda; u.alvo = c.alvo; } J.ev.push({ t: 'chamado', p, x: c.x, z: c.z }); } }
        if (p === p.base) for (const b of p.predios) { if (!b.vivo) continue; b.flash = Math.max(0, (b.flash || 0) - dt * 6); if (p.up.fogueira && !J.ruina && b.hp < b.max) b.hp = Math.min(b.max, b.hp + b.max * .04 * (p.st.cura - .04) * dt); if (J.ruina) { b.hp -= b.max * .0042 * dt; if (b.hp <= 0) { derrubar(b, null); if (J.fim) return; continue; } }
          if (b.tipo === 'torre' && (b.cd -= dt) <= 0) { const al = naMira(b); if (al.length) { b.cd = TORRE.cad / p.st.cad; for (const v of al) J.voo.push({ t: 'tiro', x: b.x, z: b.z, v, k: 0, dur: .25 + Math.hypot(v.x - b.x, v.z - b.z) * .012, p, d: TORRE.dano(J.t) * p.st.tiro }); } else b.cd = .2; } }
        if ((!p.humano || p.bot) && (p.ia.pensa -= dt) <= 0) { p.ia.pensa = dif === 3 && J.contra[p.i] ? .4 : 1; pensar(p); if (J.fim) return; }
      }
      for (const u of J.un) peao(u, dt);
      if (J.un.some(u => u.morto > 2.4)) J.un = J.un.filter(u => u.morto <= 2.4);
      empurrar(dt);
      for (const f of J.voo) { f.k += dt / f.dur; if (f.k >= 1) { if (f.u) { if (f.v.tipo ? f.v.vivo : !f.v.morto) acertar(f.u, f.v, f.d, f.cr, true); if (J.fim) break; } else if (f.t === 'tiro') ferir(f.v, f.d, f.p, null, true); else { J.ev.push({ t: 'boom', x: f.ax, z: f.az, R: f.R, q: f.t }); area(f.ax, f.az, f.R, f.d, f.p, null, f.ja); } } }
      J.voo = J.voo.filter(f => f.k < 1);
      if ((proxBau -= dt) <= 0) { proxBau = 34; const l = J.baus.filter(b => !b.raro).length < 3 && lugar(15.5, 2); if (l && !J.baus.some(b => b.raro && Math.hypot(b.x - l[0], b.z - l[1]) < 7)) { const b = { id: ids++, x: l[0], z: l[1], o: Math.round(35 + J.t * .12), m: 15 }; J.baus.push(b); J.ev.push({ t: 'bau', b }); } }
      if ((proxRaro -= dt) <= 0) {
        proxRaro = CAPTURA.cada;
        const l = !J.baus.some(b => b.raro) && lugar(15.5, 2, CAPTURA.raio);
        if (l && J.baus.every(b => Math.hypot(b.x - l[0], b.z - l[1]) > 7)) {
          const b = { id: ids++, x: l[0], z: l[1], raro: true, progresso: 0 };
          J.baus.push(b); J.ev.push({ t: 'bau', b });
        }
      }
      for (const b of J.baus) {
        if (b.raro) {
          let dono = null, disputa = false;
          perto(unG, b.x, b.z, CAPTURA.raio, u => {
            if (u.morto || u.p.selvagem || !u.p.vivo || Math.hypot(u.x - b.x, u.z - b.z) > CAPTURA.raio) return;
            if (dono && !amigo(dono, u.p)) disputa = true;
            if (!dono || u.p.i === b.dono) dono = u.p;
          });
          b.disputa = disputa;
          if (disputa) continue;
          if (!dono || dono.i !== b.dono) { b.progresso = 0; b.dono = dono ? dono.i : null; }
          if (dono && (b.progresso += dt / CAPTURA.segundos) >= .999999) {
            b.foi = true; ofertar(dono, -1);
          }
          continue;
        }
        let q = null; perto(unG, b.x, b.z, 1.6, u => { if (!q && !u.morto && !u.p.selvagem && u.p.vivo && Math.hypot(u.x - b.x, u.z - b.z) < 1.5) q = u; }); if (q) { b.foi = true; ganhar(q.p, b.o, b.m, b.x, b.z); J.ev.push({ t: 'pegou', b, p: q.p }); } }
      J.baus = J.baus.filter(b => !b.foi);
    };
    J.recalc = recalc; J.LOJA = LOJA; J.RACAS = RACAS;
    return J;
  }
  const Sim = { novo, XP, RACAS, CLASSES, LOJA, TALENTOS, MAX_TAL, SUPER, ESPERA_PODER, RENDA, MADEIRA, CADENCIA, TORRE, MURO, ABERTURA, ESTACAS, FASES, fase, tom, CARTAS, SELVAGENS, MAPAS, BASES, mapaPara, MOBS, CHEFE, AURAS, CAPTURA, DX, DZ, RUINA, CORES };
  if (typeof module !== 'undefined') module.exports = Sim; else g.Sim = Sim;
})(typeof window !== 'undefined' ? window : globalThis);
