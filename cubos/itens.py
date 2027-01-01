# Imagens dos itens, desenhadas por código: python itens.py <pasta> [item …]   → <item>.webp, 192 x 192
# Cada peça é uma forma com relevo (distância até a borda); a luz vem de cima, à esquerda. Nada de modelo 3D nem de programa de imagem.
import sys,os,zlib
import numpy as np
from PIL import Image,ImageFilter
N=96;pi=np.pi;rad=np.radians
X0,Y0=np.meshgrid(np.arange(N)-N/2+.5,N/2-.5-np.arange(N))
H=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],float)/255
P=dict(madeira='#3e2414 #7a4b28 #b07a44',couro='#4a2a16 #8a5630 #c08a52',pano='#5a1f1f #a63a34 #e0705a',pedra='#3c4048 #7c828c #b8bec6',ferro='#3a424e #8a95a4 #e4ecf4',osso='#7a6a4a #d2c298 #fbf4da',aco='#22425e #5a8fc0 #d4f0ff',
 verde='#1a4a2c #3f9a52 #a8f0a0',azul='#173a7a #3a7ee0 #a8dcff',roxo='#3a1a6a #8a46dc #e0b4ff',ouro='#7a4a0c #e0a020 #fff2a0',lava='#5a120c #e0401c #ffd060',preto='#15131c #3a3546 #7a7290',rubi='#5a0a1a #d8203c #ff9a9a',branco='#8a8ea0 #dfe4f0 #ffffff',pele='#1d5f78 #3aa0bc #8ce0ea',folha='#1c4a1e #4a9a34 #b4e868',agua='#0c4a5a #28b0b8 #b0fff0',laranja='#7a300c #e87820 #ffd890')
P={k:[H(c) for c in v.split()] for k,v in P.items()}
METAL={'ferro','aco','ouro','azul','roxo','preto','lava','branco','verde'}
seg=lambda X,Y,a,b:(lambda t:np.hypot(X-a[0]-t*(b[0]-a[0]),Y-a[1]-t*(b[1]-a[1])))(np.clip(((X-a[0])*(b[0]-a[0])+(Y-a[1])*(b[1]-a[1]))/max(1e-9,(b[0]-a[0])**2+(b[1]-a[1])**2),0,1))
class Item:
    def __init__(s,nome):s.r=np.random.default_rng(zlib.crc32(nome.encode()));s.C=np.zeros((N,N,3));s.A=np.zeros((N,N),bool);s.G=np.zeros((N,N,3));s.gira()
    def gira(s,a=0,x=0,y=0,e=1.,vira=1):   # as próximas formas saem giradas, deslocadas e aumentadas
        c,q=np.cos(rad(a)),np.sin(rad(a));x0,y0=X0-x,Y0-y;s.X=(x0*c+y0*q)/e*vira;s.Y=(-x0*q+y0*c)/e;s.e=e;return s
    # ---- formas: positivo por dentro
    def poli(s,p):
        d=np.full((N,N),1e9);dentro=np.zeros((N,N),bool)
        for a,b in zip(p,p[1:]+p[:1]):
            d=np.minimum(d,seg(s.X,s.Y,a,b))
            if a[1]!=b[1]:dentro^=((a[1]>s.Y)!=(b[1]>s.Y))&(s.X<(b[0]-a[0])*(s.Y-a[1])/(b[1]-a[1])+a[0])
        return np.where(dentro,d,-d)
    def esp(s,p):return s.poli(p+[(-x,y) for x,y in p[::-1] if x])   # espelhado no eixo
    def circ(s,x,y,r,ry=None):return r-np.hypot(s.X-x,s.Y-y) if not ry else (1-np.hypot((s.X-x)/r,(s.Y-y)/ry))*min(r,ry)
    def cap(s,a,b,ra,rb=None):
        rb=ra if rb is None else rb;t=np.clip(((s.X-a[0])*(b[0]-a[0])+(s.Y-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2+1e-9),0,1);return ra+(rb-ra)*t-seg(s.X,s.Y,a,b)
    def traco(s,p,r,f=None):
        d=np.full((N,N),-1e9);f=r if f is None else f
        for i,(a,b) in enumerate(zip(p,p[1:])):d=np.maximum(d,s.cap(a,b,r+(f-r)*i/(len(p)-1),r+(f-r)*(i+1)/(len(p)-1)))
        return d
    def aro(s,x,y,r,l):return l-abs(np.hypot(s.X-x,s.Y-y)-r)
    # ---- pinta: pal = paleta; vol = até onde a borda é inclinada; redondo = volume de bola
    def poe(s,d,pal,vol=5,redondo=0,luz=0,borda=1,tex=.1,fio=0):
        d=d*s.e;m=d>0;p=P[pal] if isinstance(pal,str) else pal;metal=pal in METAL if isinstance(pal,str) else 0
        som=np.zeros((N,N),bool);som[3:,2:]=m[:-3,:-2];s.C[som&~m&s.A]*=.55
        q=np.clip(d/vol,0,1);h=np.sqrt(1-(1-q)**2)*vol if redondo else q*vol*.8
        gy,gx=np.gradient(np.where(m,h,0));nz=1/np.sqrt(gx**2+gy**2+1);lz=(-gx*-.55+gy*.62)*nz*1.+nz*.56
        v=np.clip(lz*.95,0,1.15)+(s.r.random((N,N))-.5)*tex+(np.kron(s.r.random((N//4,N//4)),np.ones((4,4)))-.5)*tex*.9
        if metal:v=v+.3*np.exp(-((((X0-Y0*.9)%46)-14)/5.5)**2)*q
        v=np.round(np.clip(v,0,1)*9)/9;t=v[...,None];c=np.where(t<.5,p[0]+(p[1]-p[0])*t*2,p[1]+(p[2]-p[1])*(t*2-1))
        if borda:c=np.where((d<1.35)[...,None],p[0]*.5,c)
        if fio:c=np.where(((d>=1.35)&(d<2.7))[...,None],p[2],c)
        s.C[m]=c[m];s.A|=m
        if luz:s.G[m]=np.maximum(s.G[m],(p[1]*.7+p[2]*.3)*luz)
        return s
    def risco(s,d,pal,f=.0):m=(d>0)&s.A;s.C[m]=P[pal][int(f)];return s
    def gema(s,x,y,r,pal,ry=None):ry=ry or r;s.poe(s.esp2(x,y,r+1.8,ry+1.8),'ouro',2);s.poe(s.esp2(x,y,r,ry),pal,r*.9,luz=.55);s.risco(s.circ(x-r*.3,y+ry*.3,max(1.1,r*.22)),pal,2);return s
    def esp2(s,x,y,a,b):return s.poli([(x,y+b),(x+a*.8,y+b*.35),(x+a*.8,y-b*.35),(x,y-b),(x-a*.8,y-b*.35),(x-a*.8,y+b*.35)])
    def brilha(s,pal,f=.5):   # aura em volta de tudo
        s.aura=(P[pal][1],f);return s
    def salva(s,sai,rar,n=0):
        c=H(rar);r=np.hypot(X0,Y0-4)/60;f=(c*.62)*np.clip(1-r,0,1)[...,None]**1.1+c*.10+np.array((.035,.035,.05));a=np.arctan2(Y0-4,X0)
        if n>3:f=f+c*(.10 if n<9 else .17)*((np.sin(a*9+.4)>.35)&(r>.15))[...,None]*np.clip(1.1-r,0,1)[...,None]
        f=f*(1+(s.r.random((N,N,1))-.5)*.12);im=f
        bl=lambda M,k:np.stack([np.asarray(Image.fromarray((np.clip(M[...,i],0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(k)),float)/255 for i in range(M.shape[2])],2)
        som=bl(np.roll(s.A,(4,3),(0,1))[...,None].astype(float),3);im=im*(1-som*.7)
        if hasattr(s,'aura'):im=im+bl(s.A[...,None].astype(float),5)*s.aura[0]*s.aura[1]*1.7
        fora=s.A.copy()
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):fora|=np.roll(s.A,(dy,dx),(0,1))
        im=np.where(fora[...,None],np.array((.03,.025,.04)),im);im=np.where(s.A[...,None],s.C,im)+bl(s.G,4)*.75+bl(s.G,1.2)*.25
        if n>8:
            for _ in range(5+(n-8)*2):x,y=s.r.integers(6,N-7,2);k=.9;im[y,x]=im[y,x]*(1-k)+(c*.4+.6)*k;im[y-1:y+2,x]=im[y-1:y+2,x]*.5+(c*.4+.6)*.5;im[y,x-1:x+2]=im[y,x-1:x+2]*.5+(c*.4+.6)*.5
        b=np.minimum.reduce([X0+N/2,N/2-X0,Y0+N/2,N/2-Y0]);im=np.where((b<3)[...,None],c*(.95 if n>3 else .7)*np.where(X0-Y0<0,1.05,.7)[...,None],im);im=np.where((b<1)[...,None],.04,im);im=np.where(((b>=3)&(b<4))[...,None],.05,im)
        q=Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8)).resize((192,192),0);q.save(sai,lossless=True);return q
# ======== armas (em pé; o giro deita)
def cabo(o,y0,y1,r=2.6,pal='couro',pomo='ferro'):
    o.poe(o.cap((0,y0),(0,y1),r),pal,r,1);[o.risco(o.cap((-r,y),(r,y+2),.55),pal) for y in np.arange(y0+1,y1-2,4)];o.poe(o.circ(0,y0-1,r+1.7),pomo,3,1)
def espada(o,L=40,w=5,lam='ferro',gua='ferro',g=12,rune='',serra=0,pomo=None,asa=0):
    o.gira(-45,-2,-2);l=[(0,L),(w*.9,L-9)]+([(w+(2.6 if i%2 else -.6),y) for i,y in enumerate(np.linspace(L-14,-14,serra))] if serra else [(w,L-16)])+[(w*.92,-20)];o.poe(o.esp(l),lam,w*.9,fio=0)
    o.risco(o.cap((0,-16),(0,L-13),.9),lam)
    if rune:o.poe(o.cap((0,-14),(0,L-14),1.5),rune,1.5,luz=.9,borda=0);[o.poe(o.esp2(0,y,2.6,3.2),rune,2,luz=.8,borda=0) for y in np.arange(-8,L-14,10)]
    cabo(o,-40,-22,2.5,'couro',pomo or gua);o.poe(o.esp([(0,-17),(g*.6,-17-asa*.2),(g,-15+asa),(g+1,-20+asa),(g*.5,-24),(0,-24)]),gua,3.4)
def machado(o,cab='madeira',lam='ferro',duplo=0,t=1.,pont=0,gem=''):
    o.gira(-38,-2,-3);o.poe(o.cap((0,-42),(0,36),2.6),cab,2.6,1);[o.risco(o.cap((-3,y),(3,y+2),.6),cab) for y in(-36,-32,-28,-24)]
    for s in((1,-1) if duplo else (1,)):o.poe(o.poli([(s*x*t,22+(y-22)*t) for x,y in((0,31),(7,33),(17,41),(22,31),(23,20),(20,8),(15,1),(8,12),(0,14))]),lam,7);o.risco(o.poli([(s*x*t,22+(y-22)*t) for x,y in((9,30),(10.4,30),(10.4,14),(9,14))]),lam)
    if not duplo:o.poe(o.poli([(0,30),(-10*t,26),(-11*t,20),(0,15)]),lam,4)
    if pont:o.poe(o.esp([(0,48),(3.4,38),(0,34)]),lam,3)
    o.poe(o.cap((0,14),(0,32),3.6),'ferro' if lam!='ferro' else 'preto',3,1)
    if gem:o.gema(0,23,4.4,gem)
def lanca(o,lam='ferro',cab='madeira',tri=0,pena='pano',gem=''):
    o.gira(-45);o.poe(o.cap((0,-52),(0,26),2.3),cab,2.3,1);o.poe(o.esp([(0,52),(7.5,32),(4,22),(0,20)]),lam,5);o.risco(o.cap((0,24),(0,44),.7),lam)
    if tri:[o.poe(o.poli([(s*x,y) for x,y in((3,18),(13,24),(16,46),(18.5,24),(13,16),(3,12))]),lam,3) for s in(1,-1)]
    o.poe(o.cap((0,14),(0,20),3.8),'ouro' if tri else 'couro',3,1);[o.poe(o.poli([(s*2,13),(s*8,6),(s*6,-4),(s*2,4)]),pena,3) for s in(1,-1)]
    if gem:o.gema(0,20,4,gem)
def foice(o,lam='roxo',cab='preto',luz=''):
    o.gira(-28,2,-3);o.poe(o.cap((4,-44),(0,36),2.7),cab,2.7,1);o.poe(o.poli([(6,40),(-8,43),(-24,38),(-36,26),(-42,8),(-31,20),(-18,27),(-6,28),(6,27)]),lam,6)
    if luz:o.poe(o.traco([(-4,35),(-18,33),(-30,24),(-36,16)],1.3,.7),luz,1.4,luz=1,borda=0)
    o.poe(o.circ(1,33,5),'ferro' if cab!='ferro' else 'preto',3);o.gema(1,33,3.4,luz or 'rubi')
def d1(o):o.gira(-42);o.poe(o.cap((0,-40),(0,6),2.8,5),'madeira',4,1);o.poe(o.cap((0,10),(0,32),8,11),'madeira',9,1);[o.poe(o.poli([(x,y-2.5),(x+s*9,y),(x,y+2.5)]),'osso',2) for x,y,s in((9,30,1),(-9,26,-1),(8,16,1),(-7,12,-1))];[o.risco(o.cap((-3,y),(3,y+2),.7),'couro',2) for y in(-36,-31,-26)]
def d2(o):o.gira(-45);o.poe(o.poli([(-1,40),(5,26),(7,8),(4,-10),(-5,-10),(-7,6),(-5,24)]),'pedra',5,tex=.3);[o.risco(o.cap(a,b,.7),'pedra') for a,b in(((-3,24),(3,16)),((-5,8),(2,2)))];cabo(o,-36,-10,3.4,'couro','osso');[o.risco(o.cap((-5,y),(5,y-2),1),'osso',1) for y in(-9,-13)]
def d15(o):espada(o,46,8.5,'preto','lava',17,'lava',9,'rubi',5);o.gema(0,-20,5.4,'rubi');[o.poe(o.traco([(s*8,-18),(s*17,-10),(s*16,2)],3,.5),'osso',2.5,1) for s in(1,-1)];o.brilha('lava',.8)
def d14(o):lanca(o,'lava','preto',1,'lava','rubi');o.poe(o.cap((0,24),(0,46),1.4),'laranja',1.4,luz=1,borda=0);o.brilha('lava',.6)
def d10(o):foice(o,'roxo','preto','roxo');o.brilha('roxo',.6)
def d12(o):machado(o,'pano','ouro',1,1.1,1,'rubi');o.brilha('ouro',.35)
def d13(o):espada(o,43,7.5,'lava','preto',14,'laranja',0,'ouro',4);o.brilha('lava',.5)
# ======== defesa
HEA=[(0,38),(14,35),(30,37),(31,8),(24,-16),(12,-30),(0,-39)];TOR=[(0,40),(14,38),(26,32),(26,-28),(14,-36),(0,-40)]
def escudo(o,f,pal,bor,emb='',e=.95,reb=1):
    o.gira(8,0,0,e);R=lambda k:o.circ(0,0,36*k) if f=='r' else o.esp([(x*k,y*k) for x,y in(HEA if f=='h' else TOR)]);o.poe(R(1),bor,6);o.poe(R(.82),pal,7 if f!='r' else 12,f=='r');
    if pal=='madeira':[o.risco(o.cap((x,-30),(x,30),.6)*1+np.minimum(0,R(.8)*9),'madeira') for x in(-18,-9,0,9,18)]
    if f!='r':o.risco(np.minimum(o.cap((0,-40),(0,40),.8),R(.78)),pal,2)
    if reb:[o.poe(o.circ(np.cos(a)*32.6,np.sin(a)*32.6,1.9),'ferro' if bor!='ferro' else 'preto',2,1) for a in np.arange(.2,6.3,pi/4)] if f=='r' else None
    if emb=='umbo':o.poe(o.circ(0,0,10),bor,6,1);o.poe(o.circ(0,0,4),'ferro' if bor!='ferro' else 'preto',3,1)
    elif emb=='cruz':o.poe(o.esp([(0,26),(4,26),(4,8),(19,8),(19,0),(4,0),(4,-26),(0,-26)]),bor,2.6)
    elif emb=='presa':o.poe(o.circ(0,4,9.5),'osso',5,1);o.poe(o.esp([(0,-2),(5,-2),(4,-9),(0,-9)]),'osso',2);[(o.risco(o.circ(s*3.8,4,2.3),'preto'),o.poe(o.traco([(s*8,0),(s*15,2),(s*17,12)],3,.6),'osso',2,1)) for s in(1,-1)]
    elif emb:o.poe(o.esp2(0,2,13,18),bor,3);o.gema(0,2,8,emb,12)
def peito(o,pal,bor,omb='',gem='',placas=0,asas='',malha=0):
    if asas:[o.poe(o.poli([(s*x,y) for x,y in((14,20),(28,40),(45,44),(41,34),(44,28),(38,22),(41,14),(33,11),(34,2),(18,2))]),asas,4) for s in(1,-1)];[o.risco(o.cap((s*18,10+i*5),(s*(37+i),16+i*8),.6),asas) for s in(1,-1) for i in range(3)]
    o.poe(o.esp([(0,24),(9,29),(13,36),(24,31),(28,18),(23,6),(21,-10),(24,-30),(12,-35),(0,-37)]),pal,8);o.poe(o.esp([(0,18),(7,24),(11,34),(6,37),(0,37)]),'preto',3)
    if malha:[o.risco(np.minimum(o.aro(x+(y//4%2)*2,y,2,.55),o.esp([(0,18),(22,18),(20,-30),(0,-34)])),pal,2*(x//4%2)) for y in range(-34,20,4) for x in range(-22,24,4)]
    o.risco(o.cap((0,16),(0,-34),.8),pal);[o.poe(o.esp([(0,y),(21,y+3),(22,y-4),(0,y-8)]),pal,3) for y in((-6,-15,-24) if placas else ())]
    if placas:[o.poe(o.poli([(s*2,16),(s*18,19),(s*20,4),(s*10,-3),(s*2,-1)]),pal,6) for s in(1,-1)]
    o.poe(o.esp([(0,-26),(23,-22),(24,-29),(0,-34)]),bor,2.5);o.poe(o.esp([(0,-25),(5,-25),(5,-35),(0,-35)]),'ouro' if bor!='ouro' else 'ferro',2)
    if omb:[o.poe(o.poli([(s*x,y) for x,y in((13,34),(24,38),(36,32),(40,19),(33,13),(24,18),(16,24))]),omb,7,1) for s in(1,-1)];[o.risco(o.traco([(s*20,26),(s*30,26),(s*36,19)],.8),omb) for s in(1,-1)]
    if gem:o.gema(0,7,6.5,gem,8.5)
def a13(o):[o.poe(o.cap((np.cos(a)*20,8+np.sin(a)*20),(np.cos(a)*44,8+np.sin(a)*44),2.4,.4),'ouro',2,luz=.5) for a in np.arange(0,6.3,pi/8)];o.poe(o.aro(0,8,33,2.6),'ouro',2.6,luz=.4);o.gira(0,0,0,.9);peito(o,'branco','ouro','ouro','rubi',1);o.brilha('ouro',.6)
def a14(o):peito(o,'lava','ouro','preto','laranja',1,'ouro');[o.poe(o.traco([(s*30,30),(s*36,38),(s*34,46)],3.4,.5),'osso',3,1) for s in(1,-1)];o.brilha('lava',.7)
# ======== vida
def maca(o):o.poe(np.maximum(o.circ(-9,-5,20,24),o.circ(9,-5,20,24)),'rubi',16,1);o.risco(o.circ(-15,6,3,5),'rubi',2);o.poe(o.traco([(0,15),(2,24),(7,31)],2.3,1.6),'madeira',2,1);o.poe(o.poli([(5,24),(14,33),(27,32),(20,23),(10,20)]),'folha',4)
def pao(o):o.gira(24);o.poe(o.circ(0,0,38,21),'laranja',14,1);[o.poe(o.cap((x-5,-9),(x+5,11),2.3,2.3),'osso',2,1,borda=0) for x in(-20,-7,6,19)]
def carne(o):o.gira(-42);o.poe(o.cap((0,-42),(0,-14),3.6),'osso',3,1);[o.poe(o.circ(s*4.4,-42,5),'osso',4,1) for s in(1,-1)];o.poe(np.maximum(o.circ(0,10,21,27),o.cap((0,-16),(0,0),8,14)),'pano',15,1);o.poe(o.circ(-3,15,11,14),'laranja',8,1,borda=0);o.risco(o.circ(-9,23,2.4,5),'osso',2)
def frasco(o,liq,f='bola',metal='ferro',e=1.,asa=0):
    o.gira(10,0,0,e);B={'bola':lambda k:o.circ(0,-12,25*k),'cone':lambda k:o.esp([(0,14*k+2),(6*k,14*k+2),(27*k,-28*k-3),(22*k,-34*k),(0,-34*k)]),'alto':lambda k:o.esp([(0,14),(15*k,12*k),(17*k,2),(15*k,-32*k),(0,-35*k)])}[f]
    o.poe(o.cap((0,4),(0,26),7),'branco',5,1);o.poe(B(1),'branco',7,1);o.poe(np.minimum(B(.84),2-s_onda(o)),liq,10,1,luz=.5);o.risco(o.circ(-11,-4,2.6,6),'branco',2)
    for x,y,r in((6,-12,2.2),(-4,-20,1.6),(9,-22,1.5)):o.risco(o.circ(x,y,r),liq,2)
    o.poe(o.cap((-7,24),(7,24),3),metal,3,1);o.poe(o.cap((0,30),(0,35),5),'madeira',4,1)
    if asa:[o.poe(o.traco([(s*8,20),(s*26,20),(s*31,2),(s*22,-6)],3),metal,3,1) for s in(1,-1)];o.poe(o.cap((-16,-35),(16,-35),3.4),metal,3,1)
def s_onda(o):return o.Y+1.5*np.sin(o.X*.35)
def coracao(o,pal,e=1.,gem=0,rac=0):
    o.gira(0,0,0,e);d=np.maximum(np.maximum(o.circ(-15,11,18.5),o.circ(15,11,18.5)),o.esp([(0,20),(16,14),(31.5,2),(16,-20),(0,-38)]));o.poe(d,pal,14,1,luz=.35);o.risco(o.cap((-20,18),(-13,22),2.4),pal,2);o.risco(o.circ(-23,11,1.8),pal,2)
    if gem:[o.risco(np.minimum(o.cap(a,b,.8),d-3),pal,2*(i%2)) for i,(a,b) in enumerate((((0,22),(-12,4)),((0,22),(12,4)),((-12,4),(0,-34)),((12,4),(0,-34)),((-12,4),(12,4)),((-30,10),(-12,4)),((30,10),(12,4))))]
    if rac:o.poe(np.minimum(o.traco([(3,24),(-5,10),(6,0),(-3,-14),(2,-28)],2.2,.8),d-2),'laranja',2,luz=1,borda=0)
def colar(o,pal,gem,dente=0):
    o.poe(o.traco([(np.sin(a)*33,16+np.cos(a)*24) for a in np.linspace(-2.75,2.75,24)],2.7),pal,2.7,1)
    if dente:[o.poe(o.poli([(x-3,y),(x+3,y),(x*1.1,y-14)]),'osso',3) for x,y in((-26,3),(-16,-5),(16,-5),(26,3))]
    o.poe(o.esp2(0,-20,17,21),pal,4);o.gema(0,-20,10.5,gem,14)
def cinto(o):o.gira(-8);o.poe(o.esp([(0,13),(30,11),(44,6),(44,-8),(30,-13),(0,-13)]),'couro',6);[o.risco(o.cap((s*19,-10),(s*44,-5),.7),'couro',2) for s in(1,-1)];[o.poe(o.circ(s*x,0,3),'verde',3,1) for s in(1,-1) for x in(26,36)];o.poe(o.esp([(0,20),(13,17),(17,0),(13,-17),(0,-20)]),'ouro',5);o.gema(0,0,8.5,'rubi',10)
def calice(o,pal,liq,luz=.6):o.poe(o.esp([(0,-38),(19,-38),(17,-32),(5,-27),(4,-10),(0,-10)]),pal,4);o.poe(o.circ(0,-19,7,5),pal,4,1);[o.poe(o.aro(s*25,14,9,2.5),pal,2.5,1) for s in(1,-1)];o.poe(o.esp([(0,26),(26,26),(24,8),(14,-9),(0,-12)]),pal,11,1);o.poe(o.circ(0,26,27,7),pal,3);o.poe(o.circ(0,26,22,4.6),liq,3,luz=luz);[o.gema(x,8,3.8,'rubi') for x in(-14,0,14)];[o.poe(o.circ(x,y,r),liq,r,1,luz=.9,borda=0) for x,y,r in((-8,34,2.6),(6,39,2),(12,33,1.6))]
def h13(o):[o.poe(o.traco([(s*20,20),(s*36,26),(s*38,42)],6,.6),'osso',5,1) for s in(1,-1)];[o.poe(o.poli([(s*26,6),(s*45,16),(s*38,-2),(s*42,-14),(s*16,-20)]),'preto',4) for s in(1,-1)];coracao(o,'lava',.92,0,1);o.brilha('lava',.9)
# ======== cura
def folha(o,x=0,y=0,a=0,e=1.,pal='folha'):o.gira(a,x,y,e);o.poe(o.cap((0,-40),(0,-22),2),pal,2,1);o.poe(o.esp([(0,36),(9,24),(16,6),(13,-12),(0,-26)]),pal,9);o.risco(o.cap((0,-24),(0,30),.9),pal,2);[o.risco(o.cap((0,y),(s*10,y+8),.6),pal,2) for s in(1,-1) for y in(-16,-6,4,14)]
def ervas(o):[folha(o,x,y,a,.72) for x,y,a in((-15,4,26),(15,4,-26),(0,8,0))];o.gira();o.poe(o.cap((-9,-22),(9,-22),4),'pano',4,1);[o.poe(o.circ(x,y,4),'rubi',3,1) for x,y in((-8,-10),(6,-6),(1,-15))]
def cogumelo(o):
    for x,y,e in((17,-14,.55),(-3,2,1)):o.gira(0,x,y,e);o.poe(o.esp([(0,4),(8,4),(9,-20),(13,-34),(0,-38)]),'osso',7,1);o.poe(np.minimum(o.circ(0,2,33,29),o.Y-1),'verde',14,1);[o.poe(o.circ(a,b,r,r*.8),'osso',3,1,borda=0) for a,b,r in((-14,11,5),(3,20,5.5),(17,9,4.5),(-22,5,2.5))]
def anel(o,pal,gem,duplo=0):o.poe(o.aro(0,-10,22,5.2),pal,5,1);o.risco(o.aro(0,-10,22,.7),pal,2);[o.poe(o.poli([(s*4,10),(s*14,14),(s*12,28),(s*3,20)]),pal,3) for s in(1,-1)];o.poe(o.esp2(0,22,15,16),pal,4);o.gema(0,22,10,gem,12);duplo and [o.gema(s*19,3,4.5,gem) for s in(1,-1)]
def orbe(o,pal,base='ferro'):o.poe(o.esp([(0,-22),(20,-16),(25,-34),(16,-40),(0,-40)]),base,5);o.poe(o.circ(0,6,27),pal,20,1,luz=.5);[o.risco(np.minimum(o.traco([(np.cos(a+t)*t*9,6+np.sin(a+t)*t*9) for t in np.linspace(.3,2.6,14)],1.4,.5),o.circ(0,6,24)),pal,2) for a in(0,2.1,4.2)];o.risco(o.circ(-11,17,5,3.5),pal,2);[o.poe(o.traco([(s*18,-20),(s*29,-6),(s*26,10)],3.6,.8),base,3,1) for s in(1,-1)]
def gota(o,pal,e=1.,b=''):
    o.gira(0,0,-2,e)
    if b:[o.poe(o.traco([(s*6,-38),(s*27,-30),(s*35,-8),(s*28,10)],3.6,.7),b,3,1) for s in(1,-1)]
    d=np.maximum(o.circ(0,-9,24),o.esp([(0,42),(7,24),(22.5,0),(0,-9)]));o.poe(d,pal,13,1,luz=.6);o.risco(o.traco([(-13,-16),(-15,-7),(-11,4)],2),pal,2);o.poe(o.esp2(4,-10,6,9),'branco',4,luz=.6,borda=0)
# ======== ritmo
def luva(o,pal,det,garra='',raio=0):
    o.gira(-14,0,-2);[o.poe(o.cap((x,6),(x+k,y),5.6,5),pal,5,1) for x,y,k in((-15,24,-2),(-5,31,-1),(6,31,1),(16,25,2))];o.poe(o.cap((-18,-8),(-31,8),6.4,5.2),pal,5,1);o.poe(o.poli([(-22,10),(22,11),(22,-12),(14,-22),(-14,-22),(-22,-10)]),pal,8);o.poe(o.esp([(0,-19),(16,-19),(21,-40),(0,-42)]),det,5);o.poe(o.cap((-16,-21),(16,-21),2.8),'ouro' if det!='ouro' else pal,2.5,1);[o.poe(o.circ(x,8,3.4),det,3,1) for x in(-15,-5,6,16)]
    if garra:[o.poe(o.poli([(x-4+k,y),(x+4+k,y),(x+k*2.5,y+15)]),garra,3) for x,y,k in((-15,25,-2),(-5,32,-1),(6,32,1),(16,26,2))]
    if raio:rai(o,0,-6,.55)
def rai(o,x,y,e,pal='laranja'):q=[(4,30),(-14,-2),(-2,-2),(-8,-30),(15,6),(3,6),(13,30)];o.poe(o.poli([(x+a*e,y+b*e) for a,b in q]),pal,3,luz=.9)
def bracelete(o):o.gira(-12);o.poe(o.esp([(0,26),(24,22),(28,0),(24,-22),(0,-26)]),'couro',9,1);[o.poe(o.esp([(0,y+4),(26,y+2),(26,y-4),(0,y-4)]),'ferro',3) for y in(17,-17)];[o.poe(o.esp([(0,0)]),'osso') if 0 else o.poe(o.poli([(x-4,-6),(x+4,-6),(x,9)]),'osso',3) for x in(-15,-5,5,15)]
def pena(o,x=0,y=0,a=0,e=1.,pal='branco'):o.gira(a,x,y,e);o.poe(o.poli([(0,44),(9,34),(13,16),(10,10),(13,2),(8,-14),(0,-22),(-9,-10),(-11,4),(-8,10),(-11,20),(-7,34)]),pal,7);o.poe(o.traco([(0,38),(1,0),(-1,-44)],1,1.9),'osso',1.5,1,borda=0)
def penas(o):pena(o,-13,2,24,.85,'verde');pena(o,13,2,-24,.85,'verde');pena(o,0,2,0,.98,'branco');o.gira();o.poe(o.cap((-7,-25),(7,-25),4),'ouro',3,1)
def martelo(o,pal,cabo_,luz):
    o.gira(-35);o.poe(o.cap((0,-42),(0,-6),3),cabo_,3,1);o.poe(o.poli([(-3,-6),(3,-4),(1,1),(-2,-2)]),cabo_,2);o.gira(-22,3,5);o.poe(o.cap((0,-4),(0,20),3),cabo_,3,1);o.poe(o.esp([(0,34),(20,34),(24,30),(24,14),(20,10),(0,10)]),pal,6);[o.poe(o.esp([(0,0)]) if 0 else o.poli([(s*19,37),(s*27,34),(s*27,10),(s*19,7)]),'ferro' if pal!='ferro' else 'ouro',3) for s in(1,-1)];o.poe(o.traco([(-4,35),(3,26),(-5,20),(2,9)],1.7),luz,1.5,luz=1,borda=0)
    o.gira();[o.poe(o.cap(a,b,3.6),'rubi',3,luz=.4) for a,b in(((18,-20),(36,-38)),((36,-20),(18,-38)))]
def bota(o,pal,det,asa='',gem=''):
    for x,y,e in((9,8,.84),(-5,-3,.98)):
        o.gira(0,x,y,e);o.poe(o.poli([(-20,34),(4,34),(5,4),(14,-8),(33,-14),(37,-24),(36,-30),(-20,-30),(-22,-10)]),pal,8);o.poe(o.poli([(-23,-28),(38,-28),(38,-36),(-23,-36)]),'preto',3);o.poe(o.poli([(-23,38),(7,38),(7,27),(-23,27)]),det,4);[o.risco(o.cap((-4,y_),(8,y_+3),1),det,2) for y_ in(18,10,2)];o.poe(o.poli([(22,-12),(38,-20),(38,-30),(24,-30)]),det,4)
        if asa:[o.poe(o.poli([(-14,10-i*7),(-34-4*(2-i),24-i*9),(-30,10-i*8),(-16,2-i*6)]),asa,3) for i in(2,1,0)]
    if gem:o.gema(-8,31,4.5,gem)
def luneta(o):o.gira(-52);[o.poe(o.poli([(-r,a),(r,a),(r*1.04,b),(-r*1.04,b)]),p,r,1) for a,b,r,p in((-42,-14,7.5,'couro'),(-16,10,10,'madeira'),(8,34,13,'couro'))];[o.poe(o.cap((-r,y),(r,y),3),'ouro',3,1) for y,r in((-42,7),(-15,9.4),(9,12.4))];o.poe(o.circ(0,35,16,7),'ouro',3);o.poe(o.circ(0,35,12.4,4.6),'agua',4,luz=.8);o.risco(o.circ(-4,36.5,3,1.2),'agua',2)
B=lambda f,*a,**k:lambda o:f(o,*a,**k)
def com(f,pal,n):
    def g(o):f(o);o.brilha(pal,n)
    return g
F={'dmg_1':d1,'dmg_2':d2,'dmg_3':B(machado,t=.95),'dmg_4':B(espada,36,5.4),'dmg_5':B(lanca),'dmg_6':B(machado,'couro','verde',1,1.),'dmg_7':B(espada,42,7,'aco','ouro',14),'dmg_8':B(lanca,'aco','couro',1,'azul'),'dmg_9':com(B(espada,42,6.6,'preto','roxo',14,'roxo',0,'ouro',3),'roxo',.5),'dmg_10':d10,'dmg_11':com(B(espada,44,8.2,'ouro','branco',16,'laranja',0,'rubi',4),'ouro',.35),'dmg_12':d12,'dmg_13':d13,'dmg_14':d14,'dmg_15':d15,
'armor_1':B(peito,'couro','madeira'),'armor_2':B(escudo,'r','madeira','couro','umbo'),'armor_3':B(peito,'couro','ferro','pedra',placas=1),'armor_4':B(escudo,'r','ferro','verde','umbo'),'armor_5':B(peito,'ferro','couro','verde',malha=1),'armor_6':B(escudo,'h','verde','ferro','presa'),'armor_7':B(escudo,'t','aco','ferro','cruz'),'armor_8':B(peito,'aco','couro','azul','azul',1),'armor_9':com(B(escudo,'h','preto','roxo','roxo'),'roxo',.5),'armor_10':com(B(peito,'roxo','ouro','preto','agua',1),'roxo',.5),'armor_11':com(B(escudo,'t','pano','ouro','laranja'),'ouro',.35),'armor_12':com(B(peito,'ouro','pano','ouro','azul',1),'ouro',.35),'armor_13':a13,'armor_14':a14,
'hp_1':maca,'hp_2':pao,'hp_3':carne,'hp_4':B(frasco,'rubi','bola','ferro',.95),'hp_5':cinto,'hp_6':B(frasco,'rubi','cone','verde',1),'hp_7':B(coracao,'azul',1,1),'hp_8':B(colar,'aco','rubi',1),'hp_9':com(B(coracao,'roxo',1,1),'roxo',.6),'hp_10':com(B(colar,'preto','roxo'),'roxo',.5),'hp_11':com(B(coracao,'ouro',1,1),'ouro',.4),'hp_12':com(B(calice,'ouro','rubi'),'ouro',.35),'hp_13':h13,
'hp_reg_1':B(folha),'hp_reg_2':ervas,'hp_reg_3':cogumelo,'hp_reg_4':B(frasco,'folha','cone','ferro',.95),'hp_reg_5':B(anel,'ferro','folha'),'hp_reg_6':B(frasco,'folha','alto','ouro',1),'hp_reg_7':B(orbe,'azul'),'hp_reg_8':B(anel,'aco','azul',1),'hp_reg_9':com(B(gota,'roxo',.95,'preto'),'roxo',.6),'hp_reg_10':com(B(frasco,'roxo','bola','ouro',.95,1),'roxo',.5),'hp_reg_11':com(B(anel,'ouro','agua',1),'ouro',.4),'hp_reg_12':com(B(gota,'agua',.95,'ouro'),'ouro',.5),
'atk_spd_1':bracelete,'atk_spd_2':B(luva,'couro','madeira'),'atk_spd_3':B(pena),'atk_spd_4':B(luva,'couro','verde','osso'),'atk_spd_5':penas,'atk_spd_6':B(luva,'verde','ferro','ferro'),'atk_spd_7':com(B(luva,'aco','azul','branco',1),'azul',.4),
'disable_repair':com(B(martelo,'roxo','madeira','roxo'),'roxo',.4),'disable_repair_2':com(B(martelo,'ouro','couro','laranja'),'ouro',.4),'troll_boots':com(B(bota,'couro','roxo','osso'),'roxo',.4),'troll_boots_2':com(B(bota,'pano','ouro','branco','agua'),'ouro',.4),'reveal':com(luneta,'roxo',.35)}
RAR=['#8d95a2','#5fc25a','#4a9cff','#b062ff','#ffab2e','#ff4f3e']
def raridade(k):   # 0 comum … 5 lendário
    if k in('disable_repair','troll_boots','reveal'):return 3
    if k in('disable_repair_2','troll_boots_2'):return 4
    n=int(k.split('_')[-1]);return 0 if n<4 else 1 if n<7 else 2 if n<9 else 3 if n<11 else 4 if n<13 else 5
def faz(k,sai):o=Item(k);F[k](o);r=raridade(k);return o.salva(sai,RAR[r],(0,4,6,9,11,13)[r])
if __name__=='__main__':
    d=sys.argv[1];os.makedirs(d,exist_ok=True)
    for k in(sys.argv[2:] or F):faz(k,f'{d}/{k}.webp')
    print(len(sys.argv[2:] or F),'itens')
