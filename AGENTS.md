# Contexto para IAs

Grumdal é a versão de computador (Windows, Godot) dos jogos da Struplay. Visão geral no [README](README.md).

## Como se orientar

1. [arquitetura.svg](docs/arquitetura.svg) e [estrutura-pastas.svg](docs/jogo/estrutura-pastas.svg).
2. [fluxo.svg](docs/jogo/fluxo.svg): como um clique vira uma ordem e volta para a tela.
3. O README da pasta em que for mexer.

O original fica em `../Struplay` e é **só para leitura**: serve para copiar regras, textos e comportamento.

## Decisões

| Decisão | Por quê |
|---|---|
| As regras continuam em JavaScript, num processo do Node.js | Os jogos têm de ser iguais aos do navegador. Reescrever em GDScript abriria diferenças |
| As pontes copiam as funções originais da tela e trocam só o que é do navegador | Mesmos avisos, balões, atalhos e motivos de recusa, sem refazer |
| O Godot só desenha: pede um passo por vez e interpola entre dois | As regras andam a 30 ou a 10 passos por segundo; a tela, a 60 quadros |
| Cada modelo vira um lote (MultiMesh), com os movimentos gravados numa imagem | Centenas de tropas na tela sem pesar |
| Modelos feitos por código, em blocos com textura pixelada | Estilo escolhido pelo usuário ("estilo blocos") depois de testar três |
| Uma construção é um modelo só, em camadas por nível | O nível 5 é o 1 com peças a mais: cinco visuais num arquivo |
| Um pacote por raça e por tipo | Quem já tem o jogo baixa só o que mudou |
| O jogo é escolhido dentro da sala, e não no menu | Pedido do usuário |
| O GitHub monta a versão e a VPS a busca (ninguém entra na VPS) | Nenhuma chave da VPS fica no GitHub, e o repositório é público |
| Online: no Castle Wars viajam só as ordens; no Pimp My Peon, o retrato da partida | Como no Struplay. O primeiro tem conta exata em qualquer máquina; o segundo usa `Math.random` |
| A ligação é do Godot (`rede.gd`), e o motor só recebe o que chegou | A sala continua viva entre uma partida e outra, e o motor abre só para jogar |
| Sozinho na sala, a partida roda no computador da pessoa | Não gasta o servidor e funciona sem internet |
| `node.pck` separado do `motor.pck` | Uma mudança de regra baixa 0,4 MB, e não 94 |
| Castle Wars: território irregular, quadrados de 1,6 e tudo em 2x2; o chão segue a raça do castelo | Pedido do usuário |

## Regras e armadilhas

- **Processador:** no máximo 15% em testes e simulações, uma ou duas tarefas pesadas por vez. A placa de vídeo pode ser usada à vontade.
- **Padrão aprovado não muda:** cabelo, barba, rostos e poses seguem a técnica já usada. Cada unidade tem fisionomia própria; criatura não tem cara de gente.
- Mostrar imagem antes de trocar o visual de algo já aprovado.
- Não simular partidas para rever equilíbrio a cada mudança; basta conferir se funciona.
- Dourado só no que está selecionado. A grade só aparece ao escolher onde construir.
- Não apagar o Blender, o Godot nem os arquivos de trabalho.
- Publicar, hospedar ou enviar qualquer coisa só com ordem do usuário. O repositório é `github.com/Leony99/Grumdal`, **público**. Todo envio para a `main` que mexa no jogo vai para os jogadores.
- `regras/castelo.js` e `elfos.js` são deterministas: usar `rnd()` da partida, nunca `Math.random`.
- `atualizador/estilo.gd` e `atualizador/interface/` são cópias feitas pelo `monta.py`: mexer só nos originais, em `jogo/`.
- O `Grumdal.exe` da raiz só abre o de `pronto/Grumdal/`, que depende dos arquivos ao lado dele.
- Jogo que ainda não abre partida fica fora de `PRONTOS`, em `jogo/scripts/tela_sala.gd` e em `servidor/salas.js`.
- Todo `Control` de tela cheia precisa de `MOUSE_FILTER_IGNORE`, ou engole os cliques da partida sem dar erro. Conferir com `--tela mouse:pimpa` e `mouse:castelo`.
- A marca das regras é calculada em dois lugares iguais: `rede.gd` e `servidor/salas.js`.
- Mudou `vps/`? Precisa copiar e rodar o `montar.sh` na VPS.

## Estado atual

- **Pronto:** nove raças, enciclopédia, sala, launcher, Pimp My Peon e Castle Wars online e contra o computador; montagem automática, VPS e salas no ar.
- **Troll and Elves:** só as regras. A ponte está começada em `ferramentas/ponte_elfos.partes.js` (gerada por `faz_ponte_elfos.py`), mas ainda não roda. Falta também testar relevo e neblina, que o `mundo.gd` já prevê.

## Próximos passos

1. Terminar `regras/ponte_elfos.js`, com `P.passos` para o online, e pôr `elfos` nos dois `PRONTOS`.
2. Mostrar os diferenciais de castelo e torres (`BONUS`) na enciclopédia.
3. Com o usuário: nome definitivo e domínio.

## Mudanças recentes

- **2026-12-31:** sala, a pedido do usuário: raça (ou lado) e bônus na esquerda; mapa, times e computador na direita; jogo e Começar embaixo do personagem; a enciclopédia só abre pelo menu. Os bônus são `bonus` e `muda`, em `jogos.json`, tirados das regras.
- **2026-12-31:** Pimp My Peon com escolha de mapa (1x1 a 4x4; ele só cresce sozinho quando falta base) e sem caminhos de terra entre as bases (o Castle Wars mantém a estrada). Os testes com `--tela` não gravam mais as preferências da pessoa.
- **2026-12-31:** Castle Wars, a pedido do usuário: torres com 15% a mais de alcance, votação de até 30 s, Erguer os Mortos no castelo, cores das cartas no placar e tropa grande enfraquecida nas nove raças (cada uma vale perto de 3 construções comuns; antes, de 4 a 6). Botão do meio arrasta a câmera em todos os jogos.
- **2026-12-31:** online do Pimp My Peon e do Castle Wars (`servidor/`); consertados os cliques no mapa, que a tela de fundo engolia desde a 0.5.3.
- **2026-12-31:** Castle Wars joga; território irregular com quadriculado; VPS limpa (saíram o Struplay e o Docker) e montagem automática pelo GitHub.
- **2026-12-31:** documentação criada; `Grumdal.exe` na raiz; versão 0.4.0, com o motor das partidas no pacote `motor.pck`.
- **2026-12-30:** motor em Node.js, pontes, desenho em lote e tela de partida; Pimp My Peon funcionando.
- **2026-12-30:** enciclopédia com o boss, o Espírito e as construções da toca do Troll.
- **2026-12-30:** pedido do diferencial de castelo e torres por raça, com votação no 2x2 e no 3x3.
