# Regras

As regras dos três jogos, iguais às do navegador, e o motor que as liga ao Godot. JavaScript puro, sem dependências; roda no Node.js.

| Arquivo | O que faz |
|---|---|
| `pimpa.js`, `castelo.js`, `elfos.js` | As regras e o computador de cada jogo, sem nada de tela |
| `racas.js`, `equipes.js` | O catálogo das raças e a divisão em times |
| `muralhas.js` | O modelo e as medidas da muralha de cada raça, usados pelas pontes |
| `protocolo.js` | O formato dos pacotes do Pimp My Peon online |
| `motor.js` | Lê um pedido por linha (JSON) e devolve uma resposta, na mesma ordem |
| `ponte.js` | Faz o papel da página: guarda botões, avisos e balões, e junta o que o Godot vai desenhar |
| `ponte_pimpa.js`, `ponte_castelo.js`, `ponte_elfos.js` | Painel, ordens e avisos de cada jogo |
| `prova.js` | Roda uma partida no terminal, sem o Godot |
| `testa_castelo.js` | Confere o Castle Wars: território, construção, muralha, torres, votação e fim |
| `testa_eventos.js` | Confere o Pimp My Peon: baús, chefes, classes e modo Unificado |
| `testa_elfos.js` | Confere a ponte do Troll and Elves |

A ponte de Troll and Elves é gerada. Edite `ferramentas/ponte_elfos.partes.js` e rode `python ferramentas/faz_ponte_elfos.py` na raiz. Inclua a ponte gerada no Git. Só a geração precisa do Struplay ao lado.

## Como testar

```powershell
node regras\testa_castelo.js
node regras\testa_eventos.js
node regras\testa_elfos.js
node regras\prova.js pimpa 60
```

A `prova.js` mostra o painel no fim de 60 segundos de partida, o tempo por passo e os últimos avisos.

## Como funciona

1. O Godot abre `node motor.js` e manda `abrir`, com o jogo, a raça e os times.
2. A cada passo, ele pede `q`: a ponte avança a partida e devolve tropas, tiros, efeitos e painel.
3. Cliques e teclas vão na hora, como pedidos próprios. Todos estão em [pedidos.svg](../docs/regras/pedidos.svg).

**Online:** o `abrir` traz `net` (o começo da partida vindo do servidor) e cada `q` traz o que chegou dele. As ordens saem em `sai`, para o Godot enviar. Ver [`servidor/`](../servidor/README.md).

A resposta traz o tamanho nos 8 primeiros caracteres, para o Godot ler de uma vez.

## Cuidados

- Mudar `castelo`, `elfos`, `equipes`, `pimpa`, `protocolo` ou `racas` muda a marca das regras: quem não atualizou o jogo não entra nas salas novas.
- Mudou uma regra? Rode `node ferramentas/jogos.cjs`, para a enciclopédia e os bônus da sala acompanharem. Mudou um mapa? `python ferramentas/mapas.py`.
- `castelo.js` e `elfos.js` usam só o sorteio da partida (`rnd`), para dar sempre o mesmo resultado com a mesma semente.
- **Castle Wars, novidade daqui:** cada raça tem um diferencial de castelo (vale para o time) e um de torres (vale para elas), em `BONUS`. Em time com mais de uma raça, há votação de até 30 segundos (acaba antes se todos votarem), e o empate vai para sorteio. A partida só anda depois que os dois times terminam.
- **Castle Wars, torres:** duas da entrada e até seis vindas de cartas (`MAX_TORRES`), todas na muralha do time.
- **Pimp My Peon, modo Unificado:** cada time (até 16, de até 4 pessoas) divide uma base. A garagem, as torres e as melhorias da base são do time; talentos e cartas, de cada um.
- **Dificuldades:** Manso, Normal, Bravo e Mogador (`dif` de 0 a 3). O Mogador só vale para o computador adversário.
