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
- Jogo que ainda não abre partida fica fora de `PRONTOS`, em `jogo/scripts/tela_sala.gd`.

## Estado atual

- **Pronto:** nove raças, enciclopédia, sala, launcher, Pimp My Peon e Castle Wars contra o computador; montagem automática e VPS (falta ver as portas abertas na Oracle e a primeira versão publicada).
- **Troll and Elves:** só as regras. Faltam a ponte e testar relevo e neblina, que o `mundo.gd` já prevê.

## Próximos passos

1. Escrever `regras/ponte_elfos.js` e pôr `elfos` em `PRONTOS`.
2. Mostrar os diferenciais de castelo e torres (`BONUS`) na enciclopédia.
3. Jogar os três com mouse e teclado de verdade.
4. Com o usuário: nome definitivo e online.

## Mudanças recentes

- **2026-12-31:** Castle Wars joga; território irregular com quadriculado; VPS limpa (saíram o Struplay e o Docker) e montagem automática pelo GitHub.
- **2026-12-31:** documentação criada; `Grumdal.exe` na raiz; versão 0.4.0, com o motor das partidas no pacote `motor.pck`.
- **2026-12-30:** motor em Node.js, pontes, desenho em lote e tela de partida; Pimp My Peon funcionando.
- **2026-12-30:** enciclopédia com o boss, o Espírito e as construções da toca do Troll.
- **2026-12-30:** pedido do diferencial de castelo e torres por raça, com votação no 2x2 e no 3x3.
