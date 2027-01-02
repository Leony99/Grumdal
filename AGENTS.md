# Contexto para IAs

Grumdal é a versão de computador (Windows e Linux x86-64, Godot) dos jogos da Struplay. Visão geral no [README](README.md).

## Como se orientar

1. [arquitetura.svg](docs/arquitetura.svg) e [estrutura-pastas.svg](docs/jogo/estrutura-pastas.svg).
2. [fluxo.svg](docs/jogo/fluxo.svg): como um clique vira uma ordem e volta para a tela.
3. O README da pasta em que for mexer.

O original fica em `../Struplay` e é **só para leitura**: serve para copiar regras, textos e comportamento.

## Decisões

| Decisão | Por quê |
|---|---|
| As regras continuam em JavaScript, num processo do Node.js | Vieram do navegador e rodam iguais no jogo e no servidor. Reescrever em GDScript abriria diferenças |
| Troll and Elves com os números, os itens e os layouts do "Troll vs Elves 4" (Dota 2) | Pedido do usuário. Não é mais o do Struplay |
| Os 6 espaços de itens ficam em `regras/itens.js`, sem nada do Troll and Elves | Outros jogos vão usar |
| As pontes copiam as funções originais da tela e trocam só o que é do navegador | Mesmos avisos, balões, atalhos e motivos de recusa, sem refazer |
| O Godot só desenha: pede um passo por vez e interpola entre dois | As regras andam a 30 ou a 10 passos por segundo; a tela, a 60 quadros |
| Cada modelo vira um lote (MultiMesh), com os movimentos gravados numa imagem | Centenas de tropas na tela sem pesar |
| Modelos feitos por código, em blocos com textura pixelada | Estilo escolhido pelo usuário ("estilo blocos") depois de testar três |
| Uma construção é um modelo só, em camadas por nível | O nível 5 é o 1 com peças a mais: cinco visuais num arquivo |
| Um pacote por raça e por tipo | Quem já tem o jogo baixa só o que mudou |
| O jogo é escolhido dentro da sala, e não no menu | Pedido do usuário |
| O GitHub monta a versão e a VPS a busca (ninguém entra na VPS) | Nenhuma chave da VPS fica no GitHub, e o repositório é público |
| Online: no Castle Wars e no Troll and Elves viajam só as ordens; no Pimp My Peon, o retrato da partida | Como no Struplay. Os dois primeiros têm conta exata em qualquer máquina. O Pimp My Peon usa `Math.random` |
| A ligação é do Godot (`rede.gd`), e o motor só recebe o que chegou | A sala continua viva entre uma partida e outra, e o motor abre só para jogar |
| Sozinho na sala, a partida roda no computador da pessoa | Não gasta o servidor e funciona sem internet |
| `node.pck` separado do `motor.pck` | Uma mudança de regra baixa 0,4 MB, e não 94 |
| Raça, classe ou lado se escolhem depois do Começar, com 30 s no online | A sala mostra só jogo, mapa e times |
| Fora da partida, o jogo anda a 15 FPS | Poupar a placa de vídeo nos menus |
| Launchers em C# (Windows) e Python (Linux), e não em Godot | Um arquivo só instala, atualiza e desinstala |
| Castle Wars: território irregular, quadrados de 1,6 e tudo em 2x2; o chão segue a raça do castelo | Pedido do usuário |

## Regras e armadilhas

- **Processador:** no máximo 15% em testes e simulações, uma ou duas tarefas pesadas por vez. A placa de vídeo pode ser usada à vontade.
- **Padrão aprovado não muda:** cabelo, barba, rostos e poses seguem a técnica já usada. Cada unidade tem fisionomia própria; criatura não tem cara de gente.
- **Construção não leva réplica de tropa nem cabeça de Minotauro** (pedido do usuário): usar armas, ferramentas, torres, fogo e símbolos da raça.
- Mostrar imagem antes de trocar o visual de algo já aprovado.
- Não simular partidas para rever equilíbrio a cada mudança; basta conferir se funciona.
- Dourado só no que está selecionado. A grade só aparece ao escolher onde construir.
- Não apagar o Blender, o Godot nem os arquivos de trabalho.
- Publicar, hospedar ou enviar qualquer coisa só com ordem do usuário. O repositório é `github.com/Leony99/Grumdal`, **público**. Todo envio para a `main` que mexa no jogo vai para os jogadores.
- `regras/castelo.js` e `elfos.js` são deterministas: usar `rnd()` da partida, nunca `Math.random`.
- `atualizador/estilo.gd` e `atualizador/interface/` são cópias feitas pelo `monta.py`: mexer só nos originais, em `jogo/`.
- O `Grumdal.exe` da raiz é o launcher público independente, feito em C# por `ferramentas/launcher.py`. Teste com `python ferramentas/testa_launcher.py`. A pasta `pronto/Grumdal/` serve para testar o jogo montado sem instalar. O launcher Linux vem de `atualizador/linux.py` e é empacotado por `ferramentas/linux.py`.
- Jogo que ainda não abre partida fica fora de `PRONTOS`, em `jogo/scripts/tela_sala.gd` e em `servidor/salas.js`.
- Todo `Control` de tela cheia precisa de `MOUSE_FILTER_IGNORE`, ou engole os cliques da partida sem dar erro. Conferir com `--tela mouse:pimpa`, `mouse:castelo` e `mouse:elfos`.
- A marca das regras é calculada em dois lugares iguais: `rede.gd` e `servidor/salas.js`.
- `cubos/p_obsidiana.py` guarda peças que Goblins, Trolls e Minotauros usam nas construções: mexer nele muda essas raças. O que é só dos Demônios fica em `p_demonio.py`.
- Mudou `vps/`? Precisa copiar e rodar o `montar.sh` na VPS.

## Estado atual

- **Pronto:** dez raças, enciclopédia, sala, launcher, Pimp My Peon, Castle Wars e Troll and Elves online e contra o computador; montagem automática, VPS e salas no ar.
- **Modos e dificuldades:** o Pimp My Peon tem o modo Unificado (times de até 4 numa base, 64 pessoas). Os três jogos têm Manso, Normal, Bravo e Mogador.
- **Testes das regras:** `testa_castelo.js`, `testa_eventos.js` (Pimp My Peon) e `testa_elfos.js`, em `regras/`, e `servidor/testa.js`. O GitHub roda todos a cada envio.
- **Troll and Elves:** números em `elfos_tabela.js`, mapas em `elfos_mapas.js` (23), regras em `elfos.js` e tela em `ponte_elfos.js`, escrita à mão. Mudou número ou mapa: `node ferramentas/jogos.cjs` e `python ferramentas/mapas.py`.
- **Velocidade do Troll and Elves (1x, 2x, 4x):** como no Dota, o relógio não muda. Ela multiplica ouro e madeira e mexe no ouro inicial e na recarga do Troll (`VELOCIDADES`, em `elfos.js`).
- **Lado no Troll and Elves:** a sala é um grupo só; cada um pede o lado depois do Começar, e `escalar()`, em `servidor/salas.js`, sorteia os Trolls entre quem pediu.
- **Item novo no Troll and Elves:** número e frase em `elfos_tabela.js`, desenho em `cubos/itens.py` e, no `.import` da imagem, `mipmaps/generate=true` (sem isso, ela fica serrilhada).
- **Manto comprido (`ro` em `cubos/`):** tem pernas como os outros, finas por baixo do pano, e a barra é dividida em quatro panos que seguem as pernas (`panos` e `afina`, em `gente2.py`; ângulos em `golpes.py`). Só a Dama (`flutua`) não tem pernas.
- **Trabalhador do Castle Wars:** é o da raça do castelo do time (`trabalhador()`, em `ponte_castelo.js`). Nas regras, ele continua se chamando `wisp`.
- **Voador novo:** o jogo só bate peça chamada `asaD` e `asaE`, e as pernas precisam de ângulos iguais dos dois lados, senão ele anda no ar. `bate`, no `.blo`, aumenta a batida (exemplo: `voo()`, em `cubos/r_anjos.py`). A asa deita pela `plumaD`/`plumaE`, com os ângulos de `voo()`, em `golpes.py`; quem não voa, como a Ignessa, mantém a asa da pose parada.
- **Escudo:** `escudo()`, em `golpes.py`, prende qualquer arma `escudo*` do lado de fora do antebraço. `sobe_escudo`, na ficha, levanta o braço (exemplo: Recruta).
- **Ficou de fora do mapa do Dota:** lojas do livro e do urso, botas 3, Dmg 16 a 18, trabalhadores 6 a 9 e o construtor, convite de bandeira, aspectos, mascotes e doações.

## Próximos passos

1. Mostrar os diferenciais de castelo e torres (`BONUS`) na enciclopédia.
2. Com o usuário: nome definitivo e domínio.

## Mudanças recentes

- **2027-01-02:** os peões das oito raças antigas do Pimp My Peon ganharam o corpo e o rosto das tropas básicas de hoje. Eles são modelos próprios (`r_jogos.py`): mudou uma tropa básica em `tropas.py`, mude também `base_()` e `marca()` e gere os peões de novo.
- **2027-01-02:** construções revistas: saíram as réplicas de tropas e as cabeças de Minotauro, os Minotauros ganharam nível 5 monumental, a Cratera trocou o infernal e o meteoro por colunas de lava, e a Raiz-Mãe e a Clareira do Cervo têm árvores anciãs (`Ancia`, em `p_elfo.py`). A Ignessa perdeu o fogo da cabeça. As outras árvores dos Elfos trocam de copa a cada nível, sempre mais larga (`coroa`, em `p_elfo.py`): nunca só empilhar folhas.
- **2027-01-02:** asas deitadas em todos os voadores, escudo preso de lado no antebraço, Ent, Dragão-Fada e asa do Grifo refeitos, espada do Aldric menor e mais cinco tropas retocadas. Nos Mortos-vivos, os Espectros entraram no lugar dos Morcegos, com os mesmos números (o id também mudou).
- **2027-01-02:** 35 das 64 tropas comuns das raças antigas retocadas (`cubos/tropas.py`), mais simples que os heróis, para eles se destacarem: Ogro de duas cabeças, Aberração zumbi, Serpente Alada de asas abertas, Canhão com boca de dragão. Saíram os modelos e o código que ninguém usava mais; as árvores das capas são feitas na hora, fora do jogo.
- **2027-01-02:** os 24 heróis das oito raças antigas refeitos no nível dos Anjos, cada um com corpo próprio (`cubos/h_<raça>.py`, com peças em `herois.py`). Aldric virou guerreiro de espada de duas mãos, Helga virou Helgar e, no lugar do Jin'mbala, entrou a Zeh'lani, encantadora de serpentes. O id no código não mudou.
- **2027-01-01:** Demônios refeitos em "Brasa viva" (carvão rachado com fogo por dentro: tropas em `r_demonios.py`, edifícios e muralha em `p_demonio.py`) e com a premissa de horda: 4 Diabretes ou 2 das outras tropas comuns por vez, cada um com cerca de metade da força. Anjos são o contrário: poucos e fortes. Os bônus dos dois jogos seguem isso. "Abismo" saiu dos nomes, porque será outra raça.
- **2027-01-01:** capas novas dos três jogos e imagem parada no menu, no lugar do cenário 3D, feitas com os modelos do jogo (`cubos/capas.py`): limpas, sem efeitos soltos, e com ação. O usuário recusou a arte gerada por IA.
- **2027-01-01:** Castle Wars: cada time colhe madeira com o trabalhador da raça do castelo, e não mais só com o Wisp. O Super Peão saiu da enciclopédia, por ser o próprio peão em tamanho maior.
- **2027-01-01:** raça nova, os Anjos (`r_anjos.py` e `p_anjo.py`). O Cavaleiro de Pégaso e o Arqueiro Celeste batem asas, o Salmista segura a harpa e o Serafim bate com o fio da espada.
- **2027-01-01:** Troll and Elves: sala com um grupo só, Troll sorteado entre quem marcar e velocidade 1x, 2x ou 4x na configuração.
- **2027-01-01:** as 11 unidades de manto comprido, que deslizavam, agora andam: pernas iguais às dos outros e manto que abre com o passo.
- **2027-01-01:** os 66 itens têm imagem própria (`cubos/itens.py` → `jogo/miniaturas/itens/`), raridade e frase, na loja, na bolsa, no cartão e na enciclopédia. Trabalhador maior; Anjo e Torre da Visão menores.
- **2027-01-01:** Troll and Elves refeito com os números do "Troll vs Elves 4": 23 mapas, 37 torres, 15 wisps, trabalhador, mercado de madeira, base do Troll com cinco lojas e 6 espaços de itens. A enciclopédia mostra cada nível e ganhou a aba Itens.
- **2027-01-01:** o Elfo do Troll and Elves é o druida (era o Ent); o Super Peão usa o mesmo modelo do peão do jogador, só maior; heróis do Castle Wars com uma aura em cubos para cada raça (`auras.gd`; quem mexe é o `aura.gdshaderinc`). Corrigido o desenho do Arqueiro e do Lança-Ossos.
- **2027-01-01:** configurações de vídeo e som (`configuracoes.gd`, `luz.gd`), com três predefinições e FPS à escolha; desenho do Troll and Elves mais leve (contribuição pela primeira *pull request*).
