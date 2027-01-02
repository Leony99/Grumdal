// O catálogo das raças: a base de que todos os jogos tiram unidades e construções. Só nomes, textos e quem sai de onde; os números ficam nas regras de cada jogo.
// quartel, arcano, arsenal e colosso (a da tropa grande) formam tropa (forma: as chaves dela); altarh chama os heróis. Os modelos das construções estão em casas.js e cidades.js, e os das unidades em tropas.js e herois.js; os da tropa grande, em grandes.js.
const Racas = (() => {
  const casa = (nome, texto, ...forma) => ({ nome, texto, forma }), sede = (nome, texto) => ({ nome, texto });
  const RACAS = {
    humano: {
      trabalho: { campones: ['Camponês', 'Planta, colhe, minera e ergue as construções do reino.'] },
      sede: sede('Castelo', 'O centro do reino. Cresce de casa de madeira a castelo de pedra.'), garimpo: ['Mina de Ouro', 'Escorada em madeira, com trilho e carrinho.'], lar: ['Fazenda', 'Alimenta a tropa: cada uma sustenta mais gente.'], loja: ['Mercado', 'Os mercadores do reino trazem ouro o tempo todo.'],
      quartel: casa('Quartel', 'Treina quem luta com espada, escudo, arco e lança.', 'recruta', 'arqueiro', 'cavaleiro'), arcano: casa('Santuário Arcano', 'Onde se estuda a luz que cura.', 'clerigo'), arsenal: casa('Oficina Real', 'Constrói as máquinas de cerco e cria os grifos.', 'trabuco', 'grifo'), colosso: casa('Forja do Titã', 'A armadura é batida aqui, inteira, e só depois alguém acende o que vai dentro.', 'titan'), altarh: ['Altar dos Reis', 'Os heróis do reino atendem ao chamado aqui.']
    },
    orc: {
      trabalho: { servente: ['Servente', 'Carrega pedra, corta lenha e quase não reclama.'] },
      sede: sede('Fortaleza de Ferro', 'Onde o chefe manda. Ganha paliçada, torres e ferro.'), garimpo: ['Garimpo de Guerra', 'O ouro que paga a próxima batalha.'], lar: ['Toca', 'Couro e osso: a tribo dorme aqui.'], loja: ['Barraca de Troféus', 'Troca o que a tribo trouxe da guerra por ouro.'],
      quartel: casa('Covil de Guerra', 'Forma os guerreiros da tribo e doma os lobos.', 'bruto', 'cacador', 'lobo'), arcano: casa('Tenda dos Espíritos', 'Os xamãs falam com o trovão.', 'xama'), arsenal: casa('Pátio das Feras', 'Prende os ogros e monta as catapultas.', 'ogro', 'catapulta'), colosso: casa('Curral dos Mamutes', 'Cerca reforçada duas vezes. Continua pequena.', 'mamute'), altarh: ['Altar do Trovão', 'Quando troveja, um herói da tribo volta.']
    },
    morto: {
      trabalho: { coveiro: ['Coveiro', 'Cava túmulos e minas com a mesma pá.'] },
      sede: sede('Cidadela Sombria', 'O coração do império dos mortos. As agulhas crescem a cada nível.'), garimpo: ['Mina Assombrada', 'As costelas de um gigante seguram o teto.'], lar: ['Zigurate', 'Guarda a energia que mantém os mortos de pé.'], loja: ['Tumba das Relíquias', 'Vende o que foi enterrado com os reis.'],
      quartel: casa('Ossuário', 'Junta ossos e carne em soldados.', 'esqueleto', 'carnical'), arcano: casa('Templo Sombrio', 'Os necromantes estudam, e os espectros atravessam as paredes.', 'necromante', 'espectro'), arsenal: casa('Abatedouro', 'Costura as aberrações e arma os lança-ossos.', 'aberracao', 'lancaossos'), colosso: casa('Sepulcro do Dragão', 'A cova onde um dragão inteiro aprende a voar de novo.', 'dracolich'), altarh: ['Altar das Sombras', 'Os heróis caídos levantam aqui.']
    },
    elfo: {
      trabalho: { wisp: ['Wisp', 'Luz da floresta: colhe madeira sem ferir a árvore e vira a semente das construções.'] },
      sede: sede('Salão da Copa', 'Uma árvore gigante que abriga o povo inteiro e cresce com ele.'), garimpo: ['Mina Enraizada', 'As raízes abrem a pedra e trazem o ouro.'], lar: ['Casa na Árvore', 'De tenda a vila inteira entre os galhos.'], loja: ['Feira da Clareira', 'Cristais e luzes trocados por ouro.'],
      quartel: casa('Ancião da Guerra', 'Uma árvore antiga que ensina a lutar.', 'lamina', 'arqueira', 'pantera'), arcano: casa('Ancião da Sabedoria', 'Os druidas e as fadas aprendem em volta da fonte.', 'druida', 'fada'), arsenal: casa('Raiz-Mãe', 'Dela nascem os Ents, as árvores que andam.', 'ent'), colosso: casa('Clareira do Cervo', 'Pedras em pé e um arco de galhos: ele aparece quando a floresta chama.', 'cervo'), altarh: ['Altar da Lua', 'A lua crescente chama os heróis da floresta.']
    },
    anao: {
      trabalho: { mineiro: ['Mineiro', 'Picareta, lampião e muita teimosia.'] },
      sede: sede('Fortaleza sob a Montanha', 'Escavada na rocha. Cada nível desce mais fundo e sobe mais alto.'), garimpo: ['Mina Profunda', 'Portão de pedra, runas e o melhor veio de todos.'], lar: ['Cervejaria', 'Sem ela, nenhum anão trabalha.'], loja: ['Cofre', 'Barras de ouro guardadas e emprestadas a juros.'],
      quartel: casa('Salão dos Escudos', 'Forma a linha de frente e os fuzileiros.', 'guardiao', 'fuzileiro'), arcano: casa('Círculo Rúnico', 'Onde se aprende a escrever com raio.', 'runista'), arsenal: casa('Arsenal', 'Pólvora, canhões e máquinas que voam.', 'dinamiteiro', 'canhao', 'giro'), colosso: casa('Fábrica a Vapor', 'Portão largo, trilho e fornalha: sai um tanque por vez.', 'tanque'), altarh: ['Bigorna dos Heróis', 'Três marteladas chamam um herói.']
    },
    demonio: {
      trabalho: { servo: ['Servo das Cinzas', 'Carrega brasa nas costas e enxofre nas mãos.'] },
      sede: sede('Cidadela Infernal', 'Uma rachadura no mundo que vira cidadela.'), garimpo: ['Veio de Enxofre', 'O ouro sai derretido.'], lar: ['Casulo', 'Os menores crescem no calor dele.'], loja: ['Banca dos Pactos', 'Assine aqui. O ouro vem na hora.'],
      quartel: casa('Fosso dos Condenados', 'Solta diabretes, cães e guardas.', 'diabrete', 'cao', 'guarda'), arcano: casa('Templo das Chamas', 'As bruxas acendem o fogo, e as gárgulas acordam.', 'bruxa', 'gargula'), arsenal: casa('Cratera', 'A lava sobe em colunas, e os infernais saem dela.', 'infernal'), colosso: casa('Canil Infernal', 'Três bocas para uma fera só.', 'cerbero'), altarh: ['Trono Infernal', 'Quem senta nele comanda a legião.']
    },
    goblin: {
      trabalho: { sucateiro: ['Sucateiro', 'Conserta tudo com o que achou no lixo.'] },
      sede: sede('Metrópole de Sucata', 'Começa torto e termina torto, só que maior e com foguete.'), garimpo: ['Mina Escorada', 'Cai toda semana e é reerguida todo dia.'], lar: ['Barraco', 'Três andares, nenhum alinhado.'], loja: ['Mercado Negro', 'Vende de tudo, sem nota.'],
      quartel: casa('Cortiço', 'Junta briga, estilingue e javali.', 'trombadinha', 'estilingue', 'javali'), arcano: casa('Laboratório Fedorento', 'Se borbulha, serve de arma.', 'alquimista'), arsenal: casa('Oficina Maluca', 'Bombas, balões e máquinas que quase funcionam.', 'jogabomba', 'balao'), colosso: casa('Garagem da Broca', 'A saída é pelo buraco que ela mesma fez na parede.', 'broca'), altarh: ['Palco dos Famosos', 'Luzes acesas: o herói vai se apresentar.']
    },
    troll: {
      trabalho: { lenhador: ['Lenhador', 'Conhece cada árvore da mata, principalmente as que derrubou.'] },
      sede: sede('Templo Ancestral', 'Palha, totens e, no alto, a grande serpente.'), garimpo: ['Gruta de Ouro', 'A máscara na entrada espanta ladrão.'], lar: ['Palafita', 'Alta, para o rio não levar.'], loja: ['Barraca de Vodu', 'Máscaras, poções e promessas.'],
      quartel: casa('Cabana de Guerra', 'Reúne brigões, lanceiros e hienas.', 'brigao', 'lanceiro', 'hiena'), arcano: casa('Templo da Serpente', 'O vodu e a serpente alada moram juntos.', 'vodu', 'serpente'), arsenal: casa('Oca dos Totens', 'Esculpe totens que andam.', 'totem'), colosso: casa('Ninho dos Três-Chifres', 'Ovos do tamanho de um troll. Não encoste.', 'tricorne'), altarh: ['Altar das Máscaras', 'Cada máscara é um herói à espera.']
    },
    mino: {
      trabalho: { lavrador: ['Lavrador', 'Puxa o arado sozinho.'] },
      sede: sede('Palácio do Labirinto', 'Colunas, chifres e corredores onde só a manada não se perde.'), garimpo: ['Pedreira de Ouro', 'Blocos inteiros, tirados no braço.'], lar: ['Moinho', 'Mói o grão da manada.'], loja: ['Feira do Planalto', 'Vasos, grãos e ouro.'],
      quartel: casa('Casa dos Chifres', 'Ensina a machadada e a chifrada.', 'machadeiro', 'arremessador', 'touro'), arcano: casa('Círculo dos Anciões', 'Pedras em roda, onde os velhos leem o céu.', 'anciao'), arsenal: casa('Pátio de Cerco', 'Armaduras pesadas e aríetes.', 'couracado', 'ariete'), colosso: casa('Pedestal do Colosso', 'Os escultores terminam, descem do andaime e correm.', 'talos'), altarh: ['Altar do Touro', 'Os heróis da manada juram diante dele.']
    },
    anjo: {
      trabalho: { centelha: ['Centelha', 'Espírito de luz que recolhe madeira para sua equipe.'] },
      sede: sede('Cidadela do Sol', 'A cúpula protege a fonte de luz dos Anjos.'), garimpo: ['Mina da Aurora', 'O ouro se reúne em torno do cristal suspenso.'], lar: ['Morada', 'Abriga a guarda celestial.'], loja: ['Mercado', 'A balança de ouro marca o centro do comércio.'],
      quartel: casa('Quartel da Guarda', 'Treina a linha de frente e os arqueiros alados.', 'vigia', 'arqceleste', 'guardadivino'), arcano: casa('Observatório', 'Os salmistas aprendem as canções das estrelas.', 'salmista'), arsenal: casa('Arsenal Solar', 'Monta balistas e equipa os cavaleiros.', 'balista', 'pegaso'), colosso: casa('Trono do Serafim', 'A espada no trono anuncia a chegada do Serafim.', 'serafim'), altarh: ['Altar dos Arcanjos', 'Três luzes chamam Miguel, Gabriel e Rafael.']
    }
  };
  // a lista é a mesma para todas as raças, com a mesma função; cada uma tem o seu nome e o seu modelo
  const ESTRUTURA = { sede: 'Centro da cidade', garimpo: 'Mina', lar: 'Fazenda', loja: 'Mercado' }, COMBATE = { quartel: 'Quartel', arcano: 'Casa de magia', arsenal: 'Oficina de guerra', colosso: 'Casa da tropa grande', altarh: 'Altar dos heróis', torre: 'Torre de defesa' };
  // o diferencial: construções que só aquela raça tem, cada uma com um efeito que as outras não têm
  const ESPECIFICAS = { anjo: ['portalluz', 'farol'], humano: ['capela', 'forja'], orc: ['tambor', 'saque'], morto: ['cripta', 'cemiterio'], elfo: ['poco', 'bosque'], anao: ['runas', 'fundicao'], demonio: ['altar', 'portal'], goblin: ['sucata', 'minado'], troll: ['cabana', 'fogueira'], mino: ['labirinto', 'arena'] };
  // o combatente básico da raça: é ele o peão (e, maior, o Super Peão) do Pimpa Meu Peão
  const PEAO = { anjo: 'vigia', humano: 'recruta', orc: 'bruto', morto: 'esqueleto', elfo: 'lamina', anao: 'guardiao', demonio: 'diabrete', goblin: 'trombadinha', troll: 'brigao', mino: 'machadeiro' };
  const FORMAM = ['quartel', 'arcano', 'arsenal', 'colosso'];
  // de que construção sai cada coisa. Construção própria da raça (torre, capela...) responde com a própria chave
  const casaDe = (r, k) => k === 'mercado' ? 'loja' : FORMAM.find(q => RACAS[r][q].forma.includes(k)) || (HEROIS[r].includes(k) ? 'altarh' : k === 'casa' ? 'quartel' : k);
  const HEROIS = { anjo: ['miguel', 'gabriel', 'rafael'], humano: ['marechal', 'arquimaga', 'paladino'], orc: ['duelista', 'vidente', 'senhor'], morto: ['semcabeca', 'dama', 'lich'], elfo: ['guardabosque', 'cacadora', 'dragao'], anao: ['martelo', 'polvora', 'golem'], demonio: ['ceifador', 'brasas', 'lorde'], goblin: ['barao', 'mecha', 'trambolho'], troll: ['rubro', 'mascarado', 'reitroll'], mino: ['chifre', 'oraculo', 'reimino'] };
  // toda construção tem um nome só e o nível em romano: Salão da Copa III
  const romano = n => { let t = ''; for (const [v, q] of [[10, 'X'], [9, 'IX'], [5, 'V'], [4, 'IV'], [1, 'I']]) while (n >= v) { t += q; n -= v; } return t; };
  return { romano, PEAO, RACAS, HEROIS, FORMAM, ESTRUTURA, COMBATE, ESPECIFICAS, casaDe };
})();
if (typeof module !== 'undefined') module.exports = Racas;
