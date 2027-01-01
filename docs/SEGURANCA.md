# Segurança

Dois pontos sensíveis: a atualização, que baixa arquivos que depois são executados, e o servidor de salas, que recebe mensagens de qualquer um.

## Ataques barrados

### Launcher público em C# (atualizador/Instalacao.cs)

| Ataque | Defesa | Onde |
|---|---|---|
| Trocar a atualização no meio do caminho | Só aceita `https://` (e `http` neste computador, para testes) | `Abrir` e endereço incorporado na compilação |
| Arquivo adulterado ou estragado | A soma SHA-256 de cada pacote precisa bater com a da lista | `Instalar` |
| Lista que tenta gravar fora da pasta (`../fora.pck`) | O nome só pode ter letras minúsculas, números, `_` e `-`, com final `.pck` | `Ler` |
| Resposta enorme para encher o disco | Lista até 1 MB; cada pacote até o tamanho anunciado, no máximo 2 GB | `Copiar` e `Ler` |
| Atualização pela metade | Baixa como `.parte` e só troca os arquivos quando todos chegaram certos | `Instalar` |

A pasta precisa ter a marca registrada pelo instalador. A remoção preserva o launcher, ignora arquivos pessoais na pasta de instalação e recusa junções. O hash do executável do Godot vem incorporado no launcher.

No Linux (`atualizador/linux.py`), a lista e os pacotes passam pela mesma conferência de soma, e o Godot e o Node.js têm a soma de cada um conferida antes de rodar. O teste é `ferramentas/testa_linux.py`.

### Servidor e montagem

| Ataque | Defesa | Onde |
|---|---|---|
| Invadir a VPS a partir do GitHub | O GitHub não tem acesso a ela: é a VPS que busca a versão | `vps/atualizar.py` |
| Arquivo trocado ou nome malicioso na versão | Soma SHA-256 e nomes conferidos antes de publicar; com defeito, fica a versão anterior | `vps/atualizar.py` |
| Usar o script para mexer no servidor | Roda com um usuário sem senha, que só escreve em `/srv/grumdal` | `vps/grumdal.service` |
| Código de outra pessoa na montagem | Só envios para a `main` publicam. As ações são fixadas por código, e o Godot, pela soma | `.github/workflows/publicar.yml` |

O launcher público é testado por `ferramentas/testa_launcher.py`. O anterior, em Godot, tem testes separados em `ferramentas/testa_atualizador.py`.

### Salas (online)

| Ataque | Defesa | Onde |
|---|---|---|
| Ordem inválida ou pelo jogador errado | O servidor confere tipo, dono e limites de cada mensagem, e roda a partida com as mesmas regras | `receber`, `jogada` e `ler`, em `servidor/salas.js` |
| Mexer na sala dos outros | Só quem criou muda as opções e começa; o lugar de quem caiu só volta com a chave dele | `receber`, `entrar` |
| Mudar a sala durante a escolha de personagem | Só passam raça, classe ou lado, até a pessoa confirmar; só quem criou cancela | `receber` |
| Adivinhar códigos | 6 caracteres sorteados com gerador seguro (887 milhões) | `sortear`, em `servidor/servidor.js` |
| Encher o servidor | 8 salas por minuto e 40 ligações por endereço, 200 salas, 800 ligações, mensagens de até 4 KB e 40 por segundo | `servidor/servidor.js` |
| Site de fora usando as salas pelo navegador | Pedido com origem de site é recusado | `servidor/servidor.js` |
| Uma sala com defeito derrubar as outras | O erro fecha só aquela sala | `ligar` |
| Invadir a VPS pelo servidor de salas | Só atende por trás do Caddy, com usuário sem poderes, sem escrita em disco e com limite de memória e processador | `vps/grumdal-salas.service` |
| Servidor adulterado na versão | Soma SHA-256 e só nomes esperados ao abrir o `salas.zip` | `vps/atualizar.py` |

### Partida

| Risco | Defesa | Onde |
|---|---|---|
| Outro programa mandar ordens ao motor | A conversa é por um canal direto entre os dois processos; nenhuma porta de rede é aberta | `jogo/scripts/motor.gd` |
| Ordem inválida (comprar sem ouro, construir fora do lugar) | As regras conferem toda ordem antes de aceitar | `J.ordem`, em `castelo.js` e `elfos.js`; `J.comprar` e as outras, em `pimpa.js` |
| Motor esquecido aberto | É encerrado ao sair da partida e quando o canal se fecha | `desligar`, em `motor.gd`; `motor.js` |

## Dados guardados

- O launcher guarda caminho e identificador em `HKCU\Software\Grumdal`. No Linux, em `~/.config/grumdal`. O jogo guarda o nome, a raça, o jogo e as configurações de vídeo e som, em `user://preferencias.json`, e a chave da última sala, em `user://ultima_sala.json`.
- Online, o servidor recebe o nome, a raça e as ordens, só na memória, enquanto a sala existe. Quem está na sala vê o nome.
- O projeto não tem senhas nem chaves.

## Limites conhecidos

- **A lista de versões não é assinada.** Quem controlar a conta do GitHub ou a VPS pode mandar qualquer coisa aos jogadores. Use a verificação em duas etapas no GitHub.
- **O `Grumdal.exe` não tem assinatura digital:** o Windows pode avisar que o programa é desconhecido.
- **O endereço depende do `sslip.io`**, um serviço de terceiros. Um domínio próprio resolve.
- **O motor copiado para `user://motor` não é conferido de novo.** Quem já mexe nos arquivos do usuário consegue trocá-lo.
- **O executável ainda é o de desenvolvimento** (aparece "(DEBUG)" na janela).
- **Um jogo adulterado vê o que está escondido no Castle Wars e no Troll and Elves:** todas as telas calculam a partida inteira. Mandar ordem proibida não funciona.
- **As salas vivem na memória:** se o servidor cair, a partida se perde.

## Como manter

- Mexeu no launcher: rode o teste e atualize a tabela.
- Novo tipo de pedido ao motor: confira os valores nas regras, e não na tela.
- Antes de divulgar para muita gente: assinar a lista de versões e usar o executável final do Godot.
- Nenhuma senha ou chave no projeto: tudo o que está em `jogo/` vai para o jogador.
