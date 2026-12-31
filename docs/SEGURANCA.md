# Segurança

Hoje o jogo roda só no computador do jogador. O ponto sensível é a atualização: ela baixa arquivos que depois são executados.

## Ataques barrados

### Launcher

| Ataque | Defesa | Onde |
|---|---|---|
| Trocar a atualização no meio do caminho | Só aceita `https://` (e `http` neste computador, para testes) | `_segura`, em `atualizador/atualizador.gd` |
| Arquivo adulterado ou estragado | A soma SHA-256 de cada pacote precisa bater com a da lista | `_baixar` |
| Lista que tenta gravar fora da pasta (`../fora.pck`) | O nome só pode ter letras minúsculas, números, `_` e `-`, com final `.pck` | `_valida` |
| Resposta enorme para encher o disco | Lista até 1 MB; cada pacote até o tamanho anunciado, no máximo 2 GB | `procurar`, `_baixar`, `_valida` |
| Atualização pela metade | Baixa como `.parte` e só troca os arquivos quando todos chegaram certos | `_baixar` |

### Servidor e montagem

| Ataque | Defesa | Onde |
|---|---|---|
| Invadir a VPS a partir do GitHub | O GitHub não tem acesso a ela: é a VPS que busca a versão | `vps/atualizar.py` |
| Arquivo trocado ou nome malicioso na versão | Soma SHA-256 e nomes conferidos antes de publicar; com defeito, fica a versão anterior | `vps/atualizar.py` |
| Usar o script para mexer no servidor | Roda com um usuário sem senha, que só escreve em `/srv/grumdal` | `vps/grumdal.service` |
| Código de outra pessoa na montagem | Só envios para a `main` publicam. As ações são fixadas por código, e o Godot, pela soma | `.github/workflows/publicar.yml` |

Os casos de adulteração, lista maliciosa e endereço sem https são conferidos pelo `ferramentas/testa_atualizador.py`.

### Partida

| Risco | Defesa | Onde |
|---|---|---|
| Outro programa mandar ordens ao motor | A conversa é por um canal direto entre os dois processos; nenhuma porta de rede é aberta | `jogo/scripts/motor.gd` |
| Ordem inválida (comprar sem ouro, construir fora do lugar) | As regras conferem toda ordem antes de aceitar | `J.ordem`, em `castelo.js` e `elfos.js`; `J.comprar` e as outras, em `pimpa.js` |
| Motor esquecido aberto | É encerrado ao sair da partida e quando o canal se fecha | `desligar`, em `motor.gd`; `motor.js` |

## Dados guardados

- Só o nome, a raça e o jogo escolhidos, em `user://preferencias.json`. Nada é enviado.
- O projeto não tem senhas nem chaves.

## Limites conhecidos

- **A lista de versões não é assinada.** Quem controlar a conta do GitHub ou a VPS pode mandar qualquer coisa aos jogadores. Use a verificação em duas etapas no GitHub.
- **O `Grumdal.exe` não tem assinatura digital:** o Windows pode avisar que o programa é desconhecido.
- **O endereço depende do `sslip.io`**, um serviço de terceiros. Um domínio próprio resolve.
- **O motor copiado para `user://motor` não é conferido de novo.** Quem já mexe nos arquivos do usuário consegue trocá-lo.
- **O executável ainda é o de desenvolvimento** (aparece "(DEBUG)" na janela).
- **Não há proteção contra trapaça:** a partida é só contra o computador. Pela internet, as regras terão de rodar no servidor.

## Como manter

- Mexeu no launcher: rode o teste e atualize a tabela.
- Novo tipo de pedido ao motor: confira os valores nas regras, e não na tela.
- Antes de divulgar para muita gente: assinar a lista de versões e usar o executável final do Godot.
- Nenhuma senha ou chave no projeto: tudo o que está em `jogo/` vai para o jogador.
