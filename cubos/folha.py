# monta as folhas finais: modelos e partida de cada estilo (dois Godots por vez)
import subprocess,sys,os,nucleo
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw,ImageFont
D=nucleo.AQ+'/../provas/';F=lambda *a:print(a[1],subprocess.run([sys.executable,nucleo.AQ+'/foto.py',*a],capture_output=True,text=True,timeout=60).stdout.strip()[:300]);J=[]
for e in '123':J+=[('partida',e,f'_p{e}.png'),('retrato',f'_a{e}.png','1300','1200','1.08,6.4,14,8',f'{e}_recruta_parado,-.72,0,8',f'{e}_maga_parado,.72,0,-4'),('retrato',f'_b{e}.png','1500','1200','2.9,25.5,24,17',f'{e}_quartel,-.2,0,0',f'{e}_recruta_parado,-1.6,4.8,8',f'{e}_maga_parado,1.3,5.0,10',f'{e}_arvore0,-6.6,-1,0')]
with T(2) as t:list(t.map(lambda a:F(*a),J))
f=ImageFont.truetype('C:/Windows/Fonts/palab.ttf',58);ab=lambda n:Image.open(D+n).convert('RGB')
for i,n in enumerate(('Cubinhos pequenos','Blocos com textura pixelada','Cubos grandes arredondados'),1):
    o=Image.new('RGB',(2800,1200));o.paste(ab(f'_a{i}.png'),(0,0));o.paste(ab(f'_b{i}.png'),(1300,0));ImageDraw.Draw(o).text((40,24),f'{i}. {n}',font=f,fill='#ffe3b0',stroke_width=4,stroke_fill='#20160f');o.save(D+f'estilo{i}-modelos.jpg',quality=92);ab(f'_p{i}.png').save(D+f'estilo{i}-partida.jpg',quality=93)
    for x in 'abp':os.remove(D+f'_{x}{i}.png')
o=Image.new('RGB',(2000,1720));[o.paste(Image.open(D+f'estilo{i}-modelos.jpg').resize((1000,428)),(0,573*(i-1)+70)) or o.paste(Image.open(D+f'estilo{i}-partida.jpg').resize((1000,562)),(1000,573*(i-1))) for i in(1,2,3)];o.save(D+'t.jpg')
