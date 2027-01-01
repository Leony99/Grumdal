"""Compila o launcher independente. As molduras, o fundo e o letreiro são os mesmos do jogo."""
from pathlib import Path
from PIL import Image, ImageDraw
import subprocess, tempfile, os, sys
R = Path(__file__).resolve().parents[1]
A = R/'atualizador'
I = R/'jogo'/'interface'

def arte(nome):
    return Image.open(I/nome).convert('RGBA')

def icone():
    # A janela do jogo e os dois launchers usam o mesmo monograma.
    return arte('monograma.png')

def placa(cor,w,h):
    img=Image.new('RGBA',(w,h),'#1a1d20')
    ImageDraw.Draw(img).rounded_rectangle((0,0,w-1,h-1),9,fill=cor,outline='#42454a')
    return img

def imagens():
    fundo=Image.new('RGBA',(900,540),'#101215')
    fundo.alpha_composite(arte('letreiro.png').resize((412,89),getattr(Image,'Resampling',Image).LANCZOS),(244,28))
    for y,h in [(144,212),(362,162)]:
        fundo.alpha_composite(placa('#1a1d20',828,h),(36,y))
    return [('fundo',fundo),('jogar',placa('#ffc455',210,78)),('remover',placa('#30343a',210,40)),('inativo',placa('#30343a',210,78))]

def compilar(saida, teste=None):
    csc=next(Path(os.environ['WINDIR']).glob('Microsoft.NET/Framework64/v4*/csc.exe'))
    cmd=[csc,'/nologo','/codepage:65001','/target:winexe','/platform:x64','/optimize+','/out:'+str(saida)]
    cmd+=['/r:System.'+r+'.dll' for r in ('Windows.Forms','Drawing','IO.Compression','IO.Compression.FileSystem','Web.Extensions')]
    with tempfile.TemporaryDirectory() as t:
        t=Path(t)
        ic=t/'icone.ico'
        icone().save(ic,sizes=[(n,n) for n in (16,24,32,48,64,128,256)])
        cmd+=['/win32icon:'+str(ic)]
        for k,img in imagens():
            p=t/(k+'.png');img.save(p);cmd+=['/resource:'+str(p)+','+k]
        cmd+=['/resource:'+str(A/'endereco-publico.txt')+',endereco','/resource:'+str(R/'ferramentas/godot.sha256')+',godot.sha256']
        if teste: cmd+=['/define:TESTE','/main:Teste',teste]
        subprocess.run(cmd+[A/'Instalacao.cs',A/'Launcher.cs'],check=True,cwd=R)
if __name__=='__main__':
    compilar(Path(sys.argv[1]).resolve(),*sys.argv[2:])
