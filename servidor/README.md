# Servidor de salas

O online: cria salas com código, liga cada jogador à dele e roda as partidas com as mesmas regras do jogo. Node.js, com uma dependência só (`ws`). Fica na VPS, atrás do Caddy, em `/api/`.

## Rodar e testar

```powershell
npm ci --prefix servidor
```

```powershell
node servidor\servidor.js
```

O jogo usa o servidor local com `-- --servidor=http://localhost:8787` no fim do comando.

```powershell
node servidor\testa.js
```

Confere as permissões da sala e joga os três jogos pela rede, com três pessoas, pausa, queda e volta. Com um endereço no fim, testa um servidor que já está no ar.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `servidor.js` | Endereços, ligações, limites e o relógio das partidas |
| `salas.js` | A sala de cada jogo: pessoas, dono, pronto, pausa, queda, volta e as ordens que ela aceita |
| `testa.js` | Os testes |

## Como funciona

1. `POST /api/sala?jogo=castelo` devolve o código. Quem o tem entra por WebSocket em `/api/sala/CODIGO`.
2. Quem criou escolhe o jogo, os lugares e o computador; os outros dão o **pronto**. Trocar de jogo não tira ninguém.
3. No **Começar**, abre a escolha de raça e classe, ou de lado, por até 30 segundos. A partida começa antes se todos confirmarem. Quem criou pode cancelar, e a escolha também para se alguém sair.
4. Quem cai vira computador e retoma o lugar ao voltar. Qualquer um pausa e continua.

| | Pimp My Peon | Castle Wars e Troll and Elves |
|---|---|---|
| Pessoas | 16, ou 64 no modo Unificado | 6 no Castle Wars e 12 no Troll and Elves |
| O que viaja | O retrato da partida, 15 vezes por segundo | Só as ordens aceitas, 10 vezes por segundo |
| Quem calcula | O servidor | O servidor e todas as telas, conferindo a conta a cada 5 s |

Em Troll and Elves, escolha Elfo, Troll ou Tanto faz. Sem computador, a sala exige pelo menos duas pessoas e reserva uma vaga para cada lado no sorteio.

## Cuidados

- Todos precisam das mesmas regras: a marca delas vai na entrada, e quem tem outra versão recebe o aviso para atualizar.
- As partidas vivem na memória. Sair uma versão nova não as derruba (ver [vps](../vps/README.md)).
- Mensagem nova em `receber`, `jogada` ou `ler`: conferir tipo, dono e limites, e pôr um caso no `testa.js`.
