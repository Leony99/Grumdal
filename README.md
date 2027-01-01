# Grumdal

Jogos de estratégia para Windows e Linux x86-64, com nove raças em blocos pixelados. É a versão de computador dos jogos da Struplay, com unidades, construções, mapas e telas novos. O Troll and Elves segue os números do "Troll vs Elves 4", do Dota 2.

**Para jogar**, baixe o [launcher para o seu sistema](https://163-176-56-53.sslip.io/), dê permissão de execução se estiver no Linux, clique em **Instalar** e escolha a pasta. Use o mesmo arquivo para jogar, atualizar ou desinstalar. (`Grumdal` é o nome em uso, ainda não é o definitivo.)

## O que funciona

| Parte | Situação |
|---|---|
| Launcher e atualização | Funciona: um envio ao GitHub vira versão nova para todos (ver [vps](vps/README.md)) |
| Enciclopédia (a base e uma por jogo) | Funciona |
| Sala (jogo, mapa, times, computador em quatro dificuldades) | Funciona pela internet, com código; sem conexão, só neste computador. Raça, classe ou lado se escolhem depois do **Começar** |
| Configurações | Vídeo (três predefinições, FPS, sombras) e som |
| Pimp My Peon | Funciona com amigos (até 16, ou 64 no modo Unificado) e contra o computador |
| Castle Wars | Funciona com amigos (até 6) e contra o computador |
| Troll and Elves | Funciona com amigos (até 12) e contra o computador |

## As partes

| Pasta | O que é | Feito com |
|---|---|---|
| [`jogo/`](jogo/README.md) | O jogo: telas, desenho das partidas, enciclopédia e sons | Godot 4.8 (GDScript) |
| [`regras/`](regras/README.md) | As regras dos três jogos e o motor que calcula a partida num processo à parte | JavaScript (Node.js) |
| [`servidor/`](servidor/README.md) | As salas do online: quem está em cada uma e as partidas entre amigos | Node.js |
| [`atualizador/`](atualizador/README.md) | Instalação, atualização, jogo e desinstalação | C# e Windows Forms ou Python e Tk |
| [`cubos/`](cubos/README.md) | O código que desenha os modelos, as miniaturas e as peças de interface | Python |
| [`ferramentas/`](ferramentas/README.md) | Montar a versão, testar o launcher, gerar textos, ícones e sons | Python e Node.js |
| [`vps/`](vps/README.md) | O servidor que entrega o launcher e as atualizações, e liga as salas | Caddy e Python |

**Atualização automática:** a cada envio para a `main` que mexa no jogo, o GitHub monta a versão, publica em *Releases* e a VPS a entrega aos launchers.

O resto, que não vai para o GitHub (menos `imagens/`): `pronto/` é o que o jogador recebe (gerado), `provas/` são fotos de conferência, `imagens/` são as artes aprovadas e `modelos/` é a primeira leva de modelos, feita no Blender e fora de uso.

## Como rodar

```powershell
# o projeto, sem montar a versão
ferramentas\godot\Godot_v4.8-stable_win64.exe --path jogo
```

```powershell
# montar uma versão nova: atualiza pronto\ e o Grumdal.exe
python ferramentas\monta.py 0.4.1 "O que mudou"
```

## Documentos

| Documento | O que explica |
|---|---|
| [arquitetura.svg](docs/arquitetura.svg) | O projeto inteiro numa imagem |
| [SEGURANCA.md](docs/SEGURANCA.md) | O que está protegido e o que ainda não está |
| [FERRAMENTAS.md](docs/FERRAMENTAS.md) | Os programas externos que cada parte usa |
| [Pastas](docs/jogo/estrutura-pastas.svg) | O que fica em cada pasta |
| [Fluxo do código](docs/jogo/fluxo.svg) | Uma compra na partida, do clique até a tela |
| [Telas](docs/jogo/telas.svg) | As telas do jogo e como se vai de uma a outra |
| [Pedidos do motor](docs/regras/pedidos.svg) | O que o jogo pede ao motor e o que recebe |
| [AGENTS.md](AGENTS.md) | O contexto para uma IA continuar o trabalho |

## Próximos passos

1. Mostrar os bônus do castelo e das torres na enciclopédia.
2. Escolher o nome definitivo e um domínio próprio.
