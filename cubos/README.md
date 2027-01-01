# Cubos

O código que desenha tudo do jogo: personagens, construções, árvores, miniaturas e molduras. Python com numpy e Pillow, sem programa de modelagem.

| Arquivos | O que geram |
|---|---|
| `nucleo.py`, `estilo2.py`, `leve.py` | A base: grade de cubinhos, texturas e a gravação no formato `.blo` |
| `gente2.py`, `racas2.py`, `feras2.py`, `armas2.py`, `golpes.py`, `fichas.py` | Corpos, cabeças, feras, armas e poses |
| `gente2.py` (humanos) e `r_<raça>.py` | As unidades de cada raça |
| `r_jogos.py` | Os peões, os selvagens e o Espírito do Pimp My Peon |
| `obra.py` e `p_<raça>.py` | As construções, em camadas do nível 1 ao 5 |
| `p_muralhas.py` | A muralha de cada raça no Castle Wars |
| `p_jogos.py` | As construções que só existem num jogo |
| `cenario.py`, `leves.py` | Árvores e pedras: as detalhadas (menu) e as leves (mapas) |
| `minis.py`, `ui2.py` | As miniaturas e as molduras em pixels |
| `itens.py` | As imagens dos itens do Troll and Elves, direto em pixels, sem modelo (`python itens.py ../jogo/miniaturas/itens`) |
| `fotos.py`, `folha2.py`, `finais.py`, `galeria.py` | Folhas de fotos, para conferir |

Os arquivos dos estilos 1 e 3 (`estilo1.py`, `gente3.py`...) são os testes que não foram escolhidos.

## Como usar

Rode de dentro da pasta `cubos`. Cada comando grava em `jogo/blocos/`:

```powershell
python r_orcs.py bruto xama
```

```powershell
python p_orc.py sede torre
```

```powershell
python p_muralhas.py
```

```powershell
python minis.py
```

O último refaz as miniaturas (`python minis.py muralhas`, só as das muralhas). Para refazer todas as raças, `bash todas.sh`; para as construções, `bash obras.sh orc`.

## Cuidados

- O `nucleo.py` já limita o processador: rode no máximo dois ao mesmo tempo.
- O azul dos modelos é a cor do time: o jogo o troca pela cor de cada jogador.
- Peça com nome `n3_...` aparece do nível 3 em diante; `n1a2_...`, só nos níveis 1 e 2.
