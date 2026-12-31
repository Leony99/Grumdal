# VPS

Entrega o launcher e as atualizações. É só um site de arquivos: nenhum código do jogo roda nela. Ubuntu, com o Caddy (site e https) e um script em Python.

**Endereço:** `https://163-176-56-53.sslip.io` (o `sslip.io` é um serviço gratuito que transforma o IP em nome, para poder ter https).

## Como uma versão chega ao jogador

1. Um envio para a `main` que mexa em `jogo/`, `regras/` ou `atualizador/` dispara o [publicar.yml](../.github/workflows/publicar.yml): confere as regras, monta a versão no Windows do GitHub e publica em *Releases*.
2. A cada minuto, a VPS confere se há versão nova, baixa só o que mudou, confere a soma de cada arquivo e troca tudo de uma vez.
3. O launcher do jogador vê a versão nova ao abrir.

O número é o do `versao.txt` mais a contagem de montagens (`0.5` vira `0.5.7`). As notas que o jogador lê são os títulos dos commits que mexeram no jogo desde a última versão.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `montar.sh` | Prepara uma VPS do zero: copie esta pasta para lá e rode `sudo ./montar.sh` |
| `atualizar.py` | Busca a versão nova. Vira `/usr/local/bin/grumdal-atualizar` |
| `grumdal.service`, `grumdal.timer` | Rodam o script a cada minuto, com um usuário sem senha e sem poderes |
| `Caddyfile` | O site: pasta `/srv/grumdal/atual`, com https automático |

## Cuidados

- Mudou algo desta pasta? Ela não se atualiza sozinha: copie e rode o `montar.sh` de novo.
- As portas 80 e 443 precisam estar abertas também no painel da Oracle (*Security List*).
- Ver o que aconteceu: `journalctl -u grumdal`. Versão com defeito não entra: fica a anterior.
- Mudar de endereço: troque o `Caddyfile` e o `atualizador/endereco-publico.txt`. Quem já baixou o jogo continua procurando no antigo.
