# folha de personagens com enquadramento automático: python folha2.py saida.jpg pose "Nome=id" …   (pose pode vir junto: id/golpe; ângulo: id@40)
import sys,os,subprocess,numpy as np,nucleo
from PIL import Image,ImageDraw,ImageFont
D=os.path.abspath(nucleo.AQ+'/../provas');sai,pose=sys.argv[1:3];L=[]
for q in sys.argv[3:]:
    t,i=q.split('=') if '=' in q else(q,q);i,a=(i.split('@')+['16'])[:2];i=i if '/' in i else i+'/'+pose;n='2_'+i.replace('/','_');f=open(nucleo.AQ+'/cena/malhas/'+n+'.bin','rb');k=np.fromfile(f,np.int32,2)[0];p=np.fromfile(f,np.float32,k*3).reshape(-1,3);g=np.radians(float(a));x=p[:,0]*np.cos(g)-p[:,2]*np.sin(g);h=p[:,1].max();w=2*abs(x).max();L.append((t,n,f'{n}:{h*.5-.02:.2f}:{max(h*2.75,w*3.0)+abs(p[:,2]).max()+.3:.2f}:{a}'))
r=subprocess.run([sys.executable,nucleo.AQ+'/foto.py','folha',D]+[q[2] for q in L],capture_output=True,text=True,timeout=80).stdout
if 'foto ok' not in r:print(r[:1500])
c=4;o=Image.new('RGB',(620*min(c,len(L)),720*-(-len(L)//c)),'#4f7078');F=ImageFont.truetype('C:/Windows/Fonts/palab.ttf',40);d=ImageDraw.Draw(o)
for i,(t,n,_) in enumerate(L):
    a=f'{D}/_f_{n}.png'
    if os.path.exists(a):o.paste(Image.open(a).convert('RGB'),(i%c*620,i//c*720));os.remove(a);d.text((i%c*620+310,i//c*720+694),t,font=F,fill='#ffe3b0',stroke_width=4,stroke_fill='#20160f',anchor='ms')
o.save(D+'/'+sai,quality=92)
