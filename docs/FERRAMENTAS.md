# Ferramentas externas

Os programas de que o projeto precisa e como usá-los sem deixar nada instalado.

| Parte | Ferramentas externas |
|---|---|
| [Jogo e atualizador](#jogo-e-atualizador) | Godot 4.8 |
| [Regras e servidor](#regras-e-servidor) | Node.js |
| [Cubos e scripts](#cubos-e-scripts) | Python 3.11, com numpy e Pillow |
| [Launcher do Linux](#launcher-do-linux) | Docker (o GitHub já tem) |
| [Modelos antigos](#modelos-antigos) | Blender 5.2 (não faz falta para o jogo) |

Quem só joga não precisa de nada disso: vai tudo junto na versão.

## Jogo e atualizador

### Godot 4.8

- **Para quê:** abrir o projeto, desenvolver e gerar os pacotes. O executável dele também é o que vai para o jogador.
- **Onde está:** em `ferramentas/godot/`, sem instalação.
- **Se faltar:** baixe o `Godot_v4.8-stable_win64.exe.zip` em [godotengine.org](https://godotengine.org/download/archive/) e descompacte nessa pasta.
- **Remover:** apague a pasta.

## Regras e servidor

### Node.js

- **Para quê:** calcular as partidas (`motor.js`) e gerar os textos da enciclopédia. O `monta.py` põe o `node.exe` no `node.pck`. Também roda o servidor de salas (na VPS, o do Ubuntu).
- **Biblioteca do servidor:** só a `ws`, baixada com `npm ci --prefix servidor`.
- **Versão usada:** 24. Precisa estar no `PATH` ao montar a versão.
- **Se faltar:** baixe o `.zip` para Windows em [nodejs.org](https://nodejs.org/), descompacte numa pasta temporária e ponha-a no `PATH` só daquele terminal.
- **Remover:** apague a pasta.

## Cubos e scripts

### Python 3.11, numpy e Pillow

- **Para quê:** gerar modelos, miniaturas e sons, montar a versão e testar o launcher.
- **Só durante o uso**, num ambiente separado:

```powershell
python -m venv .venv
```

```powershell
.venv\Scripts\pip install numpy Pillow
```

- **Remover:** apague a pasta `.venv`.

O `monta.py` usa também o compilador de C# do .NET Framework (`csc.exe`), que já vem no Windows, para fazer o `Grumdal.exe` da raiz.

## Launcher do Linux

### Docker

- **Para quê:** montar e testar o `Grumdal.AppImage` e o `linux.zip` num Ubuntu 22.04. O GitHub faz isso a cada envio, então só é preciso aqui para testar antes.
- **Usar:** os comandos estão no job `linux` do [publicar.yml](../.github/workflows/publicar.yml).
- **Remover:** `docker rmi grumdal-linux` e, se foi instalado só para isso, o próprio Docker.

## Modelos antigos

### Blender 5.2

- **Para quê:** fez os primeiros modelos, esculpidos, já apagados. Os de hoje, em blocos, são feitos por código e não precisam dele.
- **Onde está:** em `ferramentas/blender/`, sem instalação. Fica guardado a pedido do dono do projeto.
