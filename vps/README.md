# VPS

Entrega o launcher e as atualizações, e roda as [salas do online](../servidor/README.md). Ubuntu, com o Caddy (site e https), um script em Python e o Node.js.

**Endereço:** `https://163-176-56-53.sslip.io` (o `sslip.io` é um serviço gratuito que transforma o IP em nome, para poder ter https).

## Como uma versão chega ao jogador

1. Um envio para a `main` que mexa em `jogo/`, `regras/`, `servidor/`, `atualizador/` ou nos scripts de montagem dispara o [publicar.yml](../.github/workflows/publicar.yml): monta e testa o launcher do Linux, confere as regras e o online, monta a versão no Windows do GitHub, testa a instalação e publica em *Releases*.
2. A cada minuto, a VPS confere se há versão nova, baixa só o que mudou, confere a soma de cada arquivo e troca tudo de uma vez.
3. O launcher do jogador vê a versão nova ao abrir.
4. O servidor de salas percebe a troca, espera as salas acabarem (até 10 minutos, ou 40 com partida em andamento) e liga de novo com as regras novas.

O número é o do `versao.txt` mais a contagem dentro da série, que começa em zero (`0.7` vira `0.7.0`, `0.7.1`…). As notas que o jogador lê são os títulos dos commits que mexeram no jogo desde a última versão.

A página oferece `/Grumdal.exe` e `/Grumdal.AppImage`, os dois nomes de executável aceitos por `atualizar.py`. O ZIP interno varia por sistema. Os pacotes de conteúdo e regras são comuns aos dois.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `montar.sh` | Prepara uma VPS do zero: copie esta pasta para lá e rode `sudo ./montar.sh` |
| `atualizar.py` | Busca a versão nova. Vira `/usr/local/bin/grumdal-atualizar` |
| `grumdal.service`, `grumdal.timer` | Rodam o script a cada minuto, com um usuário sem senha e sem poderes |
| `grumdal-salas.service` | Mantém o servidor de salas ligado, com limite de memória e de processador |
| `Caddyfile` | O site (pasta `/srv/grumdal/atual`) e o caminho `/api/` para as salas, com https automático |

## Cuidados

- Mudou algo desta pasta? Ela não se atualiza sozinha: copie e rode o `montar.sh` de novo.
- As portas 80 e 443 precisam estar abertas também no painel da Oracle (*Security List*).
- Ver o que aconteceu: `journalctl -u grumdal` (versões) e `journalctl -u grumdal-salas` (online). Versão com defeito não entra: fica a anterior.
- Mudar de endereço: troque o `Caddyfile` e o `atualizador/endereco-publico.txt`. Quem já baixou o jogo continua procurando no antigo.
