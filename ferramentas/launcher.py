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
    # O mesmo monograma nos dois executáveis. Grade de 16 px para a barra de tarefas.
    img=Image.new('RGBA',(256,256))
    d=ImageDraw.Draw(img)
    d.rounded_rectangle((2,2,253,253),48,fill='#11151c',outline='#59412b',width=7)
    d.rounded_rectangle((13,13,242,242),38,outline='#f1b957',width=5)
    g=[(5,3),(12,3),(12,4),(13,4),(13,6),(10,6),(10,5),(6,5),(6,11),(10,11),(10,9),(8,9),(8,7),(13,7),(13,13),(5,13),(5,12),(3,12),(3,4),(5,4)]
    for dy,cor in [(12,'#a2581b'),(0,'#ffbe45')]:
        d.polygon([(x*16,y*16+dy) for x,y in g],fill=cor)
    d.rectangle((80,48,192,61),fill='#ffefac')
    d.rectangle((128,112,208,123),fill='#ffefac')
    d.rectangle((48,65,59,178),fill='#ffe594')
    return img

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
