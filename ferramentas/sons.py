# Os sons das partidas, feitos na hora como no navegador: python ferramentas/sons.py → jogo/sons/*.wav
import numpy as np,wave,os
R=44100;rng=np.random.default_rng(4);D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../jogo/sons');os.makedirs(D,exist_ok=True)
def faz(nome,l):
    s=np.zeros(int(R*(max(q[-1]+q[-2] for q in l)+.03)))
    for q in l:
        n=int(R*q[-2]);t=np.arange(n)/R;d,at=q[-2:]
        if q[0]=='t':
            _,f,f2,tipo,v=q[:5];f2=max(20,f2);fase=np.cumsum(f*(f2/f)**(t/d))/R;w={'sine':np.sin(2*np.pi*fase),'square':np.sign(np.sin(2*np.pi*fase)),'triangle':2*abs(2*(fase%1)-1)-1,'sawtooth':2*(fase%1)-1}[tipo];g=v*.16
        else:
            _,f,v=q[:3];w=rng.uniform(-1,1,n);k=2*np.pi*f/R;al=np.sin(k)/1.6;b0,a0,a1,a2=al,1+al,-2*np.cos(k),1-al;y=np.zeros(n);x1=x2=y1=y2=0.
            for i in range(n):x=w[i];o=(b0*x-b0*x2-a1*y1-a2*y2)/a0;x2,x1,y2,y1=x1,x,y1,o;y[i]=o
            w=y;g=v*.3
        i=int(at*R);s[i:i+n]+=w*g*(.0001/max(g,.0002))**(t/d)
    s=np.clip(s*1.6,-1,1);w=wave.open(os.path.join(D,nome+'.wav'),'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((s*32000).astype('<i2').tobytes());w.close()
T=lambda f,f2,d,tipo,v,at=0:('t',f,f2,tipo,v,d,at);C=lambda d,f,v,at=0:('c',f,v,d,at)
S=dict(golpe=[C(.07,1900,.7),T(210,90,.08,'triangle',.7)],morte=[T(190,60,.28,'sawtooth',.5),C(.15,500,.5)],ouro=[T(1250,1300,.07,'square',.22),T(1880,1900,.12,'square',.2,.06)],compra=[C(.05,3200,.8),T(900,860,.18,'triangle',.9),T(1350,1300,.25,'triangle',.6,.05)],nao=[T(160,120,.16,'square',.35)],nivel=[T(f,f,.22,'triangle',.8,i*.08) for i,f in enumerate((523,659,784,1047))],
 poder=[T(110,330,.5,'sawtooth',.8),C(.5,700,.7)],boom=[T(130,32,.4,'sine',1.6),C(.3,380,1.1)],ataque=[T(330,330,.22,'sawtooth',.5),T(247,247,.35,'sawtooth',.5,.22)],queda=[T(90,25,1,'sine',2),C(.9,260,1.5)],ordem=[T(300,420,.07,'triangle',.5)],vitoria=[T(f,f,.4,'triangle',1,i*.13) for i,f in enumerate((392,523,659,784,1047))],derrota=[T(f,f*.98,.5,'sawtooth',.5,i*.22) for i,f in enumerate((330,294,247,196))])
for k,l in S.items():faz(k,l)
print(len(S),'sons')
