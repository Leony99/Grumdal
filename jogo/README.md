# Jogo

O jogo em si, em Godot 4.8 (GDScript): menu, sala, enciclopédia e partida. Ele desenha e recebe os cliques; quem calcula a partida é o motor, em [`regras/`](../regras/README.md).

## Como rodar

```powershell
ferramentas\godot\Godot_v4.8-stable_win64.exe --path jogo
```

Para conferir uma tela sem jogar, o jogo abre, tira a foto e fecha:

```powershell
ferramentas\godot\Godot_v4.8-stable_win64_console.exe --path jogo --windowed -- --tela partida:pimpa:6 ../provas/foto.png
```

No lugar de `partida:jogo:segundos` podem entrar `menu`, `sala:jogo` (com `:0:mapas`, clica nos mapas e lados), `salarede:jogo` (a mesma sala, num servidor de teste) ou `enciclopedia:raca:item:nivel:jogo`. Os detalhes estão no `principal.gd`. Nada do que o teste escolhe fica salvo nas preferências.

Para conferir os cliques e as teclas, `mouse:pimpa`, `mouse:castelo` e `mouse:elfos` jogam com eventos de verdade e dizem `ok` ou `FALHA`. Rode depois de mexer em telas: uma camada por cima do mapa engole os cliques sem dar erro.

## Pastas

| Pasta | O que tem |
|---|---|
| `scripts/` | O código (tabela abaixo) |
| `blocos/` | Os modelos (`.blo`), feitos em [`cubos/`](../cubos/README.md) |
| `miniaturas/`, `interface/` | Fotos dos modelos e molduras em pixels |
| `dados/` | Textos e números da enciclopédia e dos bônus da sala, e os ícones, gerados em [`ferramentas/`](../ferramentas/README.md) |
| `shaders/`, `sons/` | O desenho dos blocos, do chão e das barras; os efeitos sonoros |

## Scripts

| Script | O que faz |
|---|---|
| `principal.gd`, `dados.gd` | Troca as telas; guarda as raças, as preferências e como a sala está montada |
| `tela_menu.gd`, `tela_sala.gd`, `tela_enciclopedia.gd` | As telas fora da partida |
| `tela_partida.gd` | Liga o motor, manda cliques e teclas e aplica as respostas |
| `rede.gd` | A ligação com o servidor de salas: criar, entrar, voltar quando cai |
| `motor.gd` | A conversa com o processo do motor, fora da linha da tela |
| `mundo.gd`, `tropas.gd` | O mapa, a câmera, os efeitos e o desenho das tropas em lote |
| `painel.gd`, `comando.gd` | Tudo que fica por cima do mapa: recursos, minimapa, botões, balões e placar |
| `boneco.gd`, `palco.gd`, `cenario.gd`, `luz.gd` | Um modelo que se mexe, o palco da enciclopédia, o cenário do menu e a luz |
| `estilo.gd` | O visual das telas: molduras, letras, botões |
| `cena.gd`, `fotos.gd` | Fotografam cenários e modelos, para as miniaturas e as conferências |

## Cuidados

- Fora do Godot, os modelos vêm dos pacotes em `dados/*.pck`, ao lado do executável.
- As preferências ficam em `user://preferencias.json`, e o motor é copiado para `user://motor`.

Diagramas: [pastas](../docs/jogo/estrutura-pastas.svg), [fluxo do código](../docs/jogo/fluxo.svg) e [telas](../docs/jogo/telas.svg).
