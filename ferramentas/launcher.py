"""Compila o launcher independente. As molduras, o fundo e o letreiro são os mesmos do jogo."""
from pathlib import Path
from PIL import Image, ImageOps
import subprocess, tempfile, os, sys
R = Path(__file__).resolve().parents[1]
A = R/'atualizador'
I = R/'jogo'/'interface'

def arte(nome):
    return Image.open(I/nome).convert('RGBA')

def placa(nome,w,h):
    base=arte(nome+'.png')
    img=Image.new('RGBA',(w,h))
    for x,a,b in [(0,0,20),(20,20,w-40),(w-20,76,20)]:
        for y,c,d in [(0,0,20),(20,20,h-40),(h-20,76,20)]:
            for i in range(0,b,56):
                for j in range(0,d,56):
                    img.paste(base.crop((a,c,a+min(56,b-i),c+min(56,d-j))),(x+i,y+j))
    return img

def imagens():
    fundo=ImageOps.fit(arte('fundo.webp'),(900,540))
    fundo.alpha_composite(arte('letreiro.png').resize((482,104),getattr(Image,'Resampling',Image).LANCZOS),(76,22))
    fundo.alpha_composite(placa('painel',828,212),(36,144))
    fundo.alpha_composite(placa('painel',828,162),(36,362))
    return [('fundo',fundo),('jogar',placa('verde',210,78)),('remover',placa('cinza',210,40)),('inativo',placa('cinza',210,78))]

def compilar(saida, teste=None):
    csc=next(Path(os.environ['WINDIR']).glob('Microsoft.NET/Framework64/v4*/csc.exe'))
    cmd=[csc,'/nologo','/codepage:65001','/target:winexe','/platform:x64','/optimize+','/out:'+str(saida)]
    cmd+=['/r:System.'+r+'.dll' for r in ('Windows.Forms','Drawing','IO.Compression','IO.Compression.FileSystem','Web.Extensions')]
    with tempfile.TemporaryDirectory() as t:
        t=Path(t)
        ic=t/'icone.ico'
        Image.open(R/'jogo/miniaturas/guardiao.webp').convert('RGBA').crop((62,51,187,176)).save(ic,sizes=[(16,16),(32,32),(48,48),(125,125)])
        cmd+=['/win32icon:'+str(ic)]
        for k,img in imagens():
            p=t/(k+'.png');img.save(p);cmd+=['/resource:'+str(p)+','+k]
        cmd+=['/resource:'+str(A/'endereco-publico.txt')+',endereco','/resource:'+str(R/'ferramentas/godot.sha256')+',godot.sha256']
        if teste: cmd+=['/define:TESTE','/main:Teste',teste]
        subprocess.run(cmd+[A/'Instalacao.cs',A/'Launcher.cs'],check=True,cwd=R)
if __name__=='__main__':
    compilar(Path(sys.argv[1]).resolve(),*sys.argv[2:])
