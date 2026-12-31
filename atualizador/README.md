# Atualizador (launcher)

O que abre primeiro: pergunta ao servidor qual é a versão nova, baixa só os pacotes que mudaram, confere cada um e libera o **Jogar**. Feito em Godot 4.8.

## Como funciona

1. Lê `dados/versao.json` (a versão instalada) e `dados/endereco.txt` (onde ficam as atualizações).
2. Baixa o `versao.json` do servidor e compara a soma SHA-256 de cada pacote.
3. Baixa o que falta como `.parte` e só troca os arquivos quando tudo chegou inteiro.
4. **Jogar** abre o mesmo executável com o pacote `dados/base.pck`.

Sem endereço ou sem internet, dá para jogar a versão instalada. O endereço que vai para os jogadores está em `endereco-publico.txt`; no `pronto/Grumdal` deste computador ele fica vazio. A `pagina.html` é a página de download. O caminho até o jogador está em [vps](../vps/README.md).

## Como testar

```powershell
python ferramentas\testa_atualizador.py
```

Monta um servidor falso neste computador e confere 7 casos: do zero, sem novidade, versão nova, arquivo com defeito, lista maliciosa, servidor fora do ar e endereço sem https.

## Cuidados

- `estilo.gd` e `interface/` são cópias do jogo, refeitas pelo `monta.py`.
- As proteções estão em [SEGURANCA.md](../docs/SEGURANCA.md).
