# Launcher do Grumdal para Windows

O botão do site entrega um único `Grumdal.exe`. O launcher usa Windows Forms do .NET Framework 4.8 e não precisa de arquivos ao lado dele. Abra o mesmo executável para instalar, jogar, atualizar ou desinstalar.

## Funcionamento

- `Launcher.cs` mostra as novidades e os controles. Na primeira abertura só consulta a lista da versão. O download do jogo começa depois de confirmar o destino.
- `Instalacao.cs` sugere `%LocalAppData%\Grumdal` e cria uma subpasta própria ao escolher outro diretório. O caminho e um identificador ficam em `HKCU\Software\Grumdal`. Um marcador na instalação precisa coincidir com esse identificador.
- O site entrega os pacotes e o motor do Godot. O ZIP é interno. Só o executável esperado é extraído e seu SHA-256 é conferido com `ferramentas/godot.sha256`. Não se extrai um ZIP inteiro sobre o destino.
- Só pacotes novos ou danificados são baixados. A versão instalada funciona sem conexão. Os arquivos de jogo ficam em `dados/`.
- A remoção pede confirmação e preserva o launcher. Remove arquivos da instalação e os dados do Grumdal no perfil, incluindo preferências, última sala, motor e caches. Não apaga a pasta pai, nem pastas extraídas de instalações antigas. A pasta criada é removida se ficar vazia.

## Montagem e testes

Na raiz, `python ferramentas/monta.py 0.6.10 "Notas"` gera o executável da raiz e a cópia em `pronto/servidor/Grumdal.exe`. Para compilar só o launcher, use `python ferramentas/launcher.py Grumdal.exe`.

Depois da montagem, `python ferramentas/testa_launcher.py` usa um servidor local, uma pasta temporária e uma chave de registro de teste. As artes vêm de `jogo/interface/`.

A versão anterior em Godot continua em `pronto/Grumdal/` para testar o jogo empacotado. O script `ferramentas/testa_atualizador.py` cobre esse fluxo antigo.
