# Ferramentas

Os scripts que montam, testam e alimentam o jogo.

| Script | O que faz | Como usar |
|---|---|---|
| `monta.py` | Gera a versão: `pronto/Grumdal` (jogador), `pronto/servidor` (atualizações, página e o launcher independente) e o `Grumdal.exe` da raiz | `python ferramentas\monta.py 0.4.1 "O que mudou"` |
| `launcher.py` e `testa_launcher.py` | Compilam e testam o launcher independente | `python ferramentas/testa_launcher.py` |
| `linux.py`, `linux.Dockerfile` e `testa_linux.py` | Montam e testam o launcher do Linux, dentro do Docker | O GitHub roda a cada envio: veja o [atualizador](../atualizador/README.md#linux-x86-64) |
| `testa_atualizador.py` | Confere o launcher antigo, em Godot, com um servidor falso | `python ferramentas\testa_atualizador.py` |
| `catalogo.cjs` | Textos e números das raças → `jogo/dados/catalogo.json` | `node ferramentas\catalogo.cjs ..\Struplay\site` |
| `jogos.cjs` | A enciclopédia de cada jogo e os bônus da sala → `jogo/dados/jogos.json` | `node ferramentas\jogos.cjs` |
| `mapas.py` | O desenho dos mapas na sala → `jogo/interface/mapa_*.png` | `python ferramentas\mapas.py` |
| `icones.cjs` | Os ícones dos botões → `jogo/dados/icones.json`. Apaga os que só existem aqui (`luneta`, `olho`, `casa`, `sacola`, `mudo`, `silhueta`): devolva-os depois | `node ferramentas\icones.cjs ..\Struplay\site` |
| `sons.py` | Os efeitos sonoros → `jogo/sons/` | `python ferramentas\sons.py` |
| `empacota.gd` | Grava os pacotes usados pelo jogo | (automático) |

As pastas `godot/` e `blender/` são os programas, sem instalação: veja [FERRAMENTAS.md](../docs/FERRAMENTAS.md).

## O que o `monta.py` gera

| Pacote | Conteúdo |
|---|---|
| `Grumdal.pck` | O launcher antigo, em Godot: abre o jogo montado em `pronto/Grumdal/` e vai no ZIP interno |
| `dados/base.pck` | Telas, textos, miniaturas, sons e cenário |
| `dados/unidades-<raça>.pck`, `construcoes-<raça>.pck` | Os modelos de cada raça |
| `dados/construcoes-pm.pck`, `construcoes-te.pck` | Os modelos próprios do Pimp My Peon e do Troll and Elves |
| `dados/motor.pck` | As regras dos jogos |
| `dados/node.pck` | O Node.js (94 MB, quase nunca muda) |
| `dados/versao.json` | A versão, as notas e a soma SHA-256 de cada pacote |
