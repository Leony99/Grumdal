# folha com os 11 humanos de um estilo: python galeria.py 2 saida.jpg [pose] [nomes]
import subprocess,sys,os,nucleo
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw,ImageFont
D=nucleo.AQ+'/../provas/';e,sai=sys.argv[1:3];pose=sys.argv[3] if len(sys.argv)>3 else 'parado'
N=[('campones','Camponês',1.12,6.2,14),('recruta','Recruta',1.2,6.3,14),('arqueiro','Arqueiro',1.0,5.5,14),('clerigo','Clérigo',1.2,6.2,14),('cavaleiro','Cavaleiro',1.75,9.2,48),('trabuco','Trabuco',1.35,9.2,52),('grifo','Grifo',1.6,11.5,28),('titan','Titã de Aço',1.35,8.6,14),('marechal','Aldric Valforte',1.95,9.6,14),('maga','Ysolda Verin',1.12,6.2,14),('paladino','Dom Teobaldo',1.15,6.6,14)]
if len(sys.argv)>4:N=[n for n in N if n[0] in sys.argv[4:]]
F=lambda q:subprocess.run([sys.executable,nucleo.AQ+'/foto.py','retrato',f'_g{q[0]}.png','620','720',f'{q[2]},{q[3]},{q[4]},10',f'{e}_{q[0]}_{pose},0,0,0'],capture_output=True,text=True,timeout=60).stdout
with T(3) as t:R=list(t.map(F,N))
[print(n[0],r[:300]) for n,r in zip(N,R) if 'foto ok' not in r];c=4;o=Image.new('RGB',(620*min(c,len(N)),720*-(-len(N)//c)),'#5d818c');f=ImageFont.truetype('C:/Windows/Fonts/palab.ttf',40);d=ImageDraw.Draw(o)
for i,n in enumerate(N):o.paste(Image.open(D+f'_g{n[0]}.png').convert('RGB'),(i%c*620,i//c*720));d.text((i%c*620+310,i//c*720+690),n[1],font=f,fill='#ffe3b0',stroke_width=4,stroke_fill='#20160f',anchor='ms');os.remove(D+f'_g{n[0]}.png')
o.save(D+sai,quality=92)
