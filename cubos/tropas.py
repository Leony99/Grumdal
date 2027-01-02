# Tropas das oito raças antigas, no nível novo: cada uma com um ou dois elementos marcantes. O que não está aqui continua no r_<raça>.py
# uso: python tropas.py [zz] [nomes…]   (zz grava zz_<nome>, sem trocar o do jogo)
import sys,leve
from herois import *
import gente2
from gente2 import HUM
T_={}
def tropa(f):T_[f.__name__.rstrip('_')]=f;return f
def muda(o,f={},c={},**k):   # cópia da ficha com corpo (f), cabeça (c) e o resto trocados
    q=dict(o,**k);b=q.get('f','humano');q['f']=dict(FIS[b] if isinstance(b,str) else b,**f);q['c']=dict(o['c'],**c);return q
def mais(*fs):   # junta vários desenhos numa peça só
    fs=[f for f in fs if f];return lambda *a:[f(*a) for f in fs]
def pronto(nome,o,e=None,fim=None,**k):o={a:b for a,b in o.items() if b is not None};P=pessoa(o);fim and fim(P,o['f']);fecha(nome,P,o,e or o.get('grande',1),**k)
def lados(P,n='braco'):return [(s,P[n+l][0]) for s,l in((-1,'D'),(1,'E'))]
def espinhos(P,F,n=4,L=5,cor=OSSO[2]):   # espinhos nas costas
    g=P['tronco'][0];[g.cap((0,y,-F['d']+1),(0,y+3,-F['d']-L+abs(i-n/2)),1.9,.5,cor) for i,y in enumerate(np.linspace(F['q']+3,F['q']+F['h']-1,n))]
def troca(P,a,g):P[a]=(g,*P[a][1:])
def aljava(P,F,n='couro',pen=('#2b62cf','#f0ece2'),x=5):
    g=G(40,70,40,30);g.cap((0,-10,0),(-3,7,0),3.4,3.4,pix(T(n)),var=.03);g.torno((-3,0),(6,8.4),(4,4),OURO,METAL,var=.03)
    for i,(a,b) in enumerate(((-2,0),(0,1.4),(1.6,-1),(0,-1.6))):g.cap((a-3.4,8,b),(a-4.6,15,b),.6,.6,'#c9a878');g.caixa((a-6,13,b-1),(a-3.4,17,b+1),pen[i%2])
    P['aljava']=(g,(x,F['q']+9,-F['d']-5),'tronco')
def reta(c='aco',L=24,w=3,fio='#eef4f8',luz=None,cabo=COUROE):   # lâmina reta de ponta cortada: a mão fica no meio do cabo (y=0)
    g=G(30,90,16,14);f=pix(T(c));m=lambda X,Y:(X>-w)&(X<w)&(Y<6+L-np.clip(w-X,0,9)*1.2);g.livre((-w,5,-1),(w,6+L,1),lambda X,Y,Z:m(X,Y),f,METAL,var=.05);g.livre((-w,5,-1),(w,6+L,1),lambda X,Y,Z:X>w-1.3,luz or fio,LUZ if luz else METAL,'pinta',var=.02)
    ouro(g,(-w-1,4,-2),(w+1,6,2));g.caixa((-1,-4,-1),(1,4,1),cabo);ouro(g,(-1.9,-6,-1.9),(1.9,-4,1.9));return golpes.vira(g,-1)
def brasao(w,h,n='azul',fr='aco',ponta=1,k=.9):   # escudo alto com leão em relevo
    g=G(60,80,24,40);m=lambda X,Y,e=0:(abs(X)<(w-e)*np.where(Y<0,np.sqrt(np.clip(1.02-(np.clip(-Y,0,99)/(h-e))**2.2,0,1)) if ponta else 1,1))&(Y<h*.72-e)&(Y>-h+e)
    g.livre((-w,-h,-1),(w,h,1),lambda X,Y,Z:m(X,Y),pix(T(n)),var=.02);g.livre((-w,-h,-1),(w,h,2),lambda X,Y,Z:m(X,Y)&~m(X,Y,2),OURO if fr=='ouro' else pix(T(fr)),METAL,var=.03);leao3(g,0,1,1,k);return g
# ---- humanos
HB=dict(pele='clara',ca='calca',bo='couro',mo='couro',semxale=1)
@tropa
def recruta():
    def elmo(h):
        mat(h,(-6,7,-6),(6,12,6),'aco',1,0);ouro(h,(-7,7,-7),(7,8.4,7));h.caixa((-1,3,6),(1,12,7.4),OURO,METAL);h.caixa((-7,0,-7),(7,8,-3),malhinha,METAL,var=0);[mx(h,s,(5,1,-3),(7,8,4),'aco',3,0) for s in(-1,1)]
        for z in range(-8,5):h.caixa((-1,12,z),(1,14+3*np.sqrt(max(0,1-((z+1)/7.5)**2)),z+1),pix(T('azul')),var=.05)
    o=A(**dict(HB,bo='aco'),f=dict(FIS['humano'],w=7),tr='malha',pe='aco',cinto=('couro','rubi'),sa=('azul',6),tanga=('azul',7,None),mg='azul',an='aco',D='espada',E='escudo',sobe_escudo=dict(bracoE=(-20,0,17),anteE=(-80,0,-8)),tipo='lamina',c=HF_(olho='#3a78c8',cab=('castanho','curto'),boca='seria',x=elmo))
    def fim(P,F):[placas(a,s,2,'aco',2,2,None) for s,a in lados(P)];troca(P,'armaE',brasao(8,12))
    pronto('recruta',o,1.0,fim)
def HF_(**k):return dict(dict(w=5,h=10,d=5,ye=5,nariz=[(2,3,6,2)],sob=2,orelha=(1,0,3)),**k)
def capuz2(h,n,fr='ouro',bico=6):   # capuz pontudo, com a ponta caída para trás
    f=pix(T(n));h.caixa((-7,-2,-7),(7,11,3),f,modo='novo',var=.02);h.caixa((-7,9,-6),(7,12,6),f,var=.02);[bx(h,s,(5.4,-1,2),(7,11,6.4),f,var=.02) for s in(-1,1)];h.caixa((-5,12,-5),(5,14,4),f,var=.02);pr=(0,12,-3)
    for t in np.linspace(.1,1,8):p=(0,12-t*5,-3-t*bico*1.5);h.cap(pr,p,4*(1-t*.7),4*(1-t*.8),f,var=.02);pr=p
    fr and [ouro(h,a,b) for a,b in(((-7,11,6),(7,12,7)),((-7,-1,6),(-5.6,11,7)),((5.6,-1,6),(7,11,7)))]
@tropa
def arqueiro():
    def cab(h):capuz2(h,'azul');h.cap((6,10,2),(10,17,-3),1.2,.6,'#f0ece2')
    o=A(**dict(HB,pele='morena',ca='marrom'),f=dict(FIS['humano'],w=6,q=17),tr='creme',cor='couro',cinto=('couro','rubi'),sa=('azul',6),mg='creme',an='couro',D='flecha',E='arco',tipo='arco',c=HF_(cab=('castanho','franja'),olho='#5fae4a',sob=2,boca='sorriso',cic=1,x=cab))
    def fim(P,F):capona(P,F,'azul',L=17,larg=4,fundo=4);aljava(P,F);placas(P['bracoE'][0],1,2,'couro',2,1,None)
    pronto('arqueiro',o,1.0,fim)
def cavaleiro_arma(P):   # pluma e capa para quem monta
    h=P['cabeca'][0];[h.caixa((-1,11,z),(1,13+4*np.sqrt(max(0,1-((z+2)/7.5)**2)),z+1),pix(T('azul')),var=.05) for z in range(-9,5)];h.caixa((-1,2,-9),(1,13,-6),pix(T('azul')),var=.05)
    g=G(50,50,40,40);f=pix(T('azul'));u=lambda Y:np.clip(-Y/24,0,1);g.livre((-16,-25,-22),(16,1,2),lambda X,Y,Z:(abs(X)<6+6*u(Y))&(abs(Z+1+13*u(Y)**1.1-np.sin(X*.8)*u(Y))<1.3),lambda X,Y,Z:f(X,np.floor(Y/2),Z)*(.86+.18*np.cos(X*.8))[...,None],var=.02);g.livre((-16,-25,-22),(16,1,2),lambda X,Y,Z:(Y<-22.4)|(abs(X)>4.8+6*u(Y)),OURO,METAL,'pinta',var=.03)
    y=max(v[1][1] for k,v in P.items() if k[:5]=='braco');P['capam']=(g,(0,y+2,-5),'tronco');return P
@tropa
def cavaleiro():
    def cav():
        B=gente2.cavalo2(('#3a3436','#4a4244','#585052','#746a6a'));h=B['cara'][0];mat(h,(-4,-3,-4),(4,5.4,4),'aco',1,0);mat(h,(-3,-1,4),(3,3.6,11),'aco',2,0);ouro(h,(-4,4,-4),(4,5.9,-2));ouro(h,(-1,3.6,0),(1,5.9,11));[bx(h,s,(3.4,0,1),(4.6,2,3),'#67ccff',LUZ,var=0) for s in(-1,1)];h.cap((0,5,4),(0,14,8),1.5,.4,OUROC,METAL);[h.caixa((-1,5,z),(1,11-abs(z+3),z+1),pix(T('azul')),var=.05) for z in range(-7,1)]
        n=B['pesc'][0];[mat(n,(-4,y,1),(4,y+3,6.6),'aco',y,0) for y in(-3,1,5,9)];[ouro(n,(-4,y,6),(4,y+1,7.2)) for y in(-3,1,5,9)];return B
    gente2.faz('cavaleiro',p=lambda o:cavaleiro_arma(gente2.pessoa2(o)),cav=cav)
@tropa
def grifo():
    def gri():
        B=gente2.grifo2();n=B['pesc'][0];mat(n,(-5,-3,-3),(5,2,6),'aco',1,0);ouro(n,(-5,1,-4),(5,2.4,7));mat(n,(-4.6,12.6,-4),(4.6,15.4,6.4),'aco',2,0);ouro(n,(-1,13,0),(1,16.4,8));[n.cap((0,y,-4),(0,y+6,-9-i),2.2,.6,'#a87a42') for i,y in enumerate((2,7,12))];g=B['tronco'][0];mat(g,(-7,16,6),(7,25,14.4),'aco',1,0);leao3(g,0,20,15,.9)
        for s,l in((-1,'D'),(1,'E')):
            w=asa_ave(s,CG);[w.cap((s*(4+k*6),15*np.sin((4+k*6)/38*2.2),1.4),(s*(9+k*6),15*np.sin((9+k*6)/38*2.2),1.4),2.5,2.3,(T('aco')[2],OURO)[k%2],METAL,var=.03) for k in range(4)];B['asa'+l]=(w,(s*5,24,3),'tronco')
        return B
    gente2.faz('grifo',p=lambda o:cavaleiro_arma(gente2.pessoa2(o)),gri=gri)
@tropa
def titan():   # fortaleza que anda: escudo do tamanho dele e martelo de cerco
    LZ='#8fdcff'
    def elmo(h):
        mat(h,(-7,-3,-7),(7,11,7),'aco',1,0);mat(h,(-5,11,-5),(5,13,5),'aco',2,0);ouro(h,(-8,8,-8),(8,10,8));h.caixa((-1.4,-3,7),(1.4,13,8.8),OURO,METAL);h.caixa((-6,4,6.4),(6,6.4,7.6),'#10141a',var=0);[bx(h,s,(1.8,4.4,7),(5.4,6,8),LZ,LUZ,var=0) for s in(-1,1)];[h.caixa((x,-2,6.6),(x+1,2,7.8),'#10141a',var=0) for x in(-5,-3,3,5)]
        for s in(-1,1):traco(h,[(s*7,9,0),(s*12,13,-1),(s*13,22,-2),(s*9,29,-1)],2.6,.8,OUROC,METAL)
    def peito(g,F,Y):
        z=F['d']+1;mat(g,(-10,Y(5),z-1),(10,Y(13),z+2),'aco',1,0);[ouro(g,(-11,Y(a),z-1),(11,Y(a)+1.6,z+3)) for a in(4.6,12.6)];leao3(g,0,int(Y(9)),z+3,1.2)
    def martelo():
        g=G(90,120,50,40);haste(g,-16,26,'ferro',1);mat(g,(-15,20,-8),(15,37,8),'aco',1);[ouro(g,(x,19,-9),(x+2.4,38,9)) for x in(-15.6,13.4)];ouro(g,(-3,19,-9),(3,38,9));[g.caixa((-1,24,z),(1,33,z+1.4),LZ,LUZ,var=0) for z in(-10,9)];g.cap((0,38,0),(0,44,0),2.4,.6,OUROC,METAL);return golpes.vira(g)
    o=A(f=dict(w=11,d=7,q=17,h=20,b=4,la=12,lf=11,lm=6,t=8,p=5,cz=1),pele='clara',tr='malha',pe='acoesc',pe2='ferro',cinto=('couro','rubi'),sa=('aco',8,1),tanga=('azul',12,None),tw=5,mg='malha',an='acoesc',mo='preto',ca='acoesc',bo='aco',x=peito,D='martelo_g',E='escudo',tipo='lamina',semxale=1,c=HF_(w=6,x=elmo))
    def fim(P,F):
        g=brasao(11,19,'azul','ouro',1,1.5);troca(P,'armaE',g);troca(P,'armaD',martelo())
        for s,a in lados(P):placas(a,s,5,'acoesc',3,2,LZ,LUZ)
    pronto('titan',o,1.14,fim)
# ---- orcs
def pele_lobo(h,n='pelo',olho='#ffc21a'):   # cabeça de lobo vestida como capuz
    f=pix(T(n));h.caixa((-6,8,-7),(6,13,6),f,var=.03);h.caixa((-3.4,9,6),(3.4,12,12),f,var=.03);h.caixa((-1.4,11,11),(1.4,13,13),'#1a1412');[bx(h,s,(3.6,11,5),(5.6,13,7.4),olho,LUZ,var=0) for s in(-1,1)];[bx(h,s,(a,6,z),(a+1,8.4,z+1.4),OSSO[2]) for s in(-1,1) for a,z in((2,10.4),(3,8))]
    for s in(-1,1):[bx(h,s,(3+i*.5,12+i*1.5,-3),(6-i*.3,14+i*1.5,0),T(n)[1]) for i in range(3)]
    h.caixa((-7,-3,-8),(7,9,-4),f,modo='novo',var=.03)
@tropa
def bruto():
    def fim(P,F):
        for s,a in lados(P):mat(a,(-6,-1,-6),(6,4,6),'ferro',1,0);[traco(a,[(s*x,3,z),(s*(x+2),8,z),(s*(x+1),13-abs(z)*.5,z)],2,.5,OSSO[2]) for x,z in((1,-3),(4,2))];ouro(a,(-6,-1,-7),(6,.4,7))
        [b.caixa((-4.6,y,-4.6),(4.6,y+2,4.6),T('ferro')[2],METAL,var=.05) for s,b in lados(P,'ante') for y in(-7,-4)];g=P['armaD'][0]
    o=muda(ORCS['bruto'],f=dict(w=9,b=5,cv=14,cz=5,la=10,lf=9,lm=6),omE=None,tw=4,c=dict(w=5,presas=[(3,0,7,2)],pint=('mascara','#2b62cf'),x=lambda h:h.cap((0,11,-4),(0,20,-8),2.2,1,fio('preto'),var=0)))
    pronto('bruto',o,1.06,fim)
@tropa
def cacador():
    def fim(P,F):capona(P,F,'pelo',L=18,larg=4,rasga=6,fundo=4);aljava(P,F,'pelo',('#c8302a','#f0ece2'));placas(P['bracoE'][0],1,2,'couro',2,1,None)
    o=muda(ORCS['cacador'],f=dict(w=6,q=15,cv=10,cz=4),manto=None,c=dict(cab=None,x=pele_lobo));pronto('cacador',o,1.04,fim)
@tropa
def lobo():
    def placa(P):h=P['cara'][0]
    def armad(h):mat(h,(-4.6,3,-4),(4.6,5.6,5.6),'ferro',1,0);mat(h,(-2.4,1.6,5),(2.4,3.4,10),'ferro',2,0);[h.cap((0,5,z),(0,9-i,z-2),1.3,.4,OSSO[2]) for i,z in enumerate((4,1,-2))]
    def cara():h=LOBO['cara']();armad(h);return h
    L=dict(LOBO,cara=cara,x=mais(LOBO['x'],lambda g:([mx(g,s,(6.6,14,4),(8.4,24,13),'ferro',1,0) for s in(-1,1)],[bx(g,s,(8.4,17,z),(11,19,z+2),OSSO[2]) for s in(-1,1) for z in(6,10)])))
    def bandeira_(P,o,F):
        g=G(40,90,30,20);g.caixa((-1,-6,-1),(1,42,1),COUROE);mat(g,(-1,22,-16 if 0 else -1.2),(13,40,.2),'azul',1,0);ouro(g,(-2,39,-2),(14,41,1));[g.caixa((x,22-(x%5),-1),(x+2,23,0),T('azul')[1]) for x in range(0,12,3)];caveira(g,6,31,0,1,1);g.cap((0,42,0),(0,48,0),1.6,.4,OSSO[2]);P['band']=(g,(-3,F['q']+5,-F['d']-3),'tronco')
    R=dict(CAVLOBO,xp=bandeira_,c=dict(CAVLOBO['c'],presas=[(3,0,5,2)]));faz_fera('lobo',L,R,E2*1.14,E2*.97,27)
@tropa
def ogro():   # duas cabeças que não se entendem
    def fim(P,F):
        g,p,q=P['cabeca'];P['cabeca']=(g,(p[0]-9,p[1]+3,p[2]),q);c=dict(ORCS['ogro']['c'],cab=('preto','moicano',6),to='cego' if 0 else 'amarelo',ch=[('tapa','x',1)],triste=1,brinco=1,presas=[(1,0,6,2)]);P['cabeca2']=(cabeca(dict(pele='orcama',c=c)),(p[0]+9,p[1]+1,p[2]-1),q)
        b=P['tronco'][0];y=F['q']+3;mat(b,(-6,y,F['d']+F['barr']),(6,y+9,F['d']+F['barr']+2),'ferro',1,0);[b.cap((x,y+5,F['d']+F['barr']+1),(x*1.2,y+6,F['d']+F['barr']+6),1.5,.4,OSSO[2]) for x in(-4,0,4)]
        [mat(a,(-6,-1,-6),(6,4,6),'ferro',2,0) or [traco(a,[(s*x,3,0),(s*(x+2),9-x*.5,0)],2,.5,OSSO[2]) for x in(0,4)] for s,a in lados(P)]
    o=muda(ORCS['ogro'],f=dict(w=15,d=7,b=6,lm=7,barr=5),omE=None,c=dict(w=5),tw=5);pronto('ogro',o,1.14,fim)
# ---- mortos
@tropa
def esqueleto():
    def elmo(h):[h.caixa((-1,13,z),(1,14.5+4*np.sqrt(max(0,1-((z+2)/8)**2))+acaso(np.float64(z),1)*1.4,z+1),pix(T('azul')),var=.08) for z in range(-10,5)];[traco(h,[(s*6,9,0),(s*10,12,0),(s*11,17,1)],1.7,.6,OSSO[1]) for s in(-1,1)]
    def fim(P,F):
        capona(P,F,'azul',L=18,larg=3,rasga=10,fundo=4);troca(P,'armaD',reta('ferro',26,3,'#b8a890'));g=P['tronco'][0];yc=F['q']+8;g.elip((0,yc,0),(2.4,3,2),FV[1],LUZ,'novo',var=0);[placas(a,s,2,'ferro',2,1,None,friso='ferro') for s,a in lados(P)]
    o=muda(MORTOS['esqueleto'],f=dict(cv=4),omD=None,c=dict(x=mais(MORTOS['esqueleto']['c'].get('x'),elmo)));pronto('esqueleto',o,1.05,fim)
PELES.update(zumbi=('#3f5148','#586d5e','#6e8472','#95a992'),podre=('#6a5660','#877079','#9c858a','#bda8a6'))
CRU=('#4a1418','#6e1f22','#8c2f2e','#b04a42')   # carne exposta
def mancha(g,a,b,cor,dens=.3,n=3,sem=0):   # pele apodrecida: placas irregulares de outra cor
    g.livre(a,b,lambda X,Y,Z:acaso(X//n+sem,Y//n,Z//n)<dens,cor if isinstance(cor,str) else pix(cor),0,'pinta',var=.04)
def costelas(g,x0,x1,y0,y1,z,n=3):   # buraco no corpo com as costelas à mostra
    g.caixa((x0,y0,z-3),(x1,y1,z),0,0,'-');g.caixa((x0,y0,z-4),(x1,y1,z-2.9),pix(CRU),var=.05)
    for i in range(n):y=y0+(i+.5)*(y1-y0)/n;g.caixa((x0,y-.6,z-2),(x1,y+.6,z-.2),pix(T('osso')),var=.03)
def podre_cab(h,w=5):   # cabeça de zumbi: um olho aceso e o outro vazio, bochecha rasgada com os dentes à mostra, crânio aberto
    mancha(h,(-9,-4,-9),(9,14,9),PELES['zumbi'][0],.22,2,5)
    h.caixa((1,5,3.8),(4.2,8,5.2),'#120c0c',0,'pinta',var=0);h.caixa((-4,5,4),(-1,8,5.2),'#1a1410',0,'pinta',var=0);h.caixa((-3.2,5.6,4.6),(-1.4,7.4,5.6),'#d8ff5a',LUZ,var=0)
    h.caixa((-1,3,4),(1,5,5.2),'#1a1212',0,'pinta',var=0)
    h.caixa((-3,-4,0),(3,-1,5),pix(PELES['zumbi']),var=.04);h.caixa((-4,-1,2),(4,2,5.2),'#2a0c0e',var=0);[h.caixa((x,y,4.4),(x+1,y+1.2,5.8),OSSO[2+(x%2)]) for x in range(-4,4) for y in(1.2,-1.6) if (x+int(y))%4]
    h.caixa((2,-1,0),(w+.6,3,4.6),pix(CRU),0,'pinta',var=.05)
    h.caixa((0,9,-4),(w+1,12,2),0,0,'-');h.elip((2.6,8.6,-1),(2.8,2.6,3),lambda X,Y,Z:np.where((np.floor(X+Z)%2<1)[...,None],H('#c87a80'),H('#a0565e')),0,var=.03)
    for i in range(7):x=-w-.6+i*.5;h.caixa((x,9-i%3*4-3,-5+i*1.1),(x+1,10.6,-4+i*1.1),'#3a3a34')
PELES.update(ghoul=('#352d38','#4f4451','#6a5c6b','#948395'));PAL.update(calcav=('#5c4a38','#7c664c','#98805f','#b89e7a'));VIVA=('#3e1210','#6a2016','#8e3420','#b4512c')   # carne viva
def cab_ghoul(h):   # crânio redondo, sem orelha nem nariz, e a bocarra rasgada de cima a baixo
    pl=PELES['ghoul'];h.elip((0,8.6,-1),(5.4,5.4,6),pix(pl),var=.05);h.caixa((-4.4,3,-4),(4.4,8,5.4),pix(pl),var=.05);h.caixa((-3.4,-3,-3),(3.4,4,1),pix(PELES['ghoul']),var=.05)
    h.caixa((-3.6,-1.4,.6),(3.6,4,3.8),'#1c0508',var=0);h.caixa((-3.8,-3.8,0),(3.8,-1.2,5.2),pix(pl),var=.05)   # garganta e queixo
    for s in(-1,1):
        bx(h,s,(1.2,6.2,4),(4.4,8.6,5.6),'#120a10',var=0);bx(h,s,(2.2,6.8,5),(3.4,8,6.2),'#ffd060',LUZ,var=0);bx(h,s,(.5,4.8,5),(1.4,6,6),'#120a10',var=0);bx(h,s,(1,8.6,4),(4.8,9.6,6.2),pl[2],var=.03)
        [h.cap((s*3.8,4,z),(s*3.8,-1.4,z+.4),.7,.6,VIVA[1+k%2]) for k,z in enumerate((.8,2.4))]   # tiras da bochecha
    h.livre((-7,8,-8),(7,17,7),lambda X,Y,Z:abs(X-1.6-np.sin(Z*.8))<.6,VIVA[1],0,'pinta',var=.03)
def dentes_ghoul():   # em cubinhos de meio tamanho (a malha encolhe no fim), para cada dente afinar até a ponta
    g=G(30,30,24,15);DN=('#efe3bc','#d8c590','#b39a62')
    def d(x,y,L,b,sg,z=0,t=0):   # raiz em y, ponta para sg
        for k in range(L):w=b*(1-k/L)/2;c=x+t*k/L;yy=y+sg*k;g.caixa((c-max(w,.5),min(yy,yy+sg),z-1),(c+max(w,.5),max(yy,yy+sg),z+1),DN[2] if k==0 else DN[int(x+9)%2],var=.02)
    for x,L,b,t in((-5.5,6,3,.8),(-2.5,3,2,-.4),(-.2,4,2,.4),(2.5,3,2,0),(5.5,7,3,-.8)):d(x,5,L,b,-1,1,t)
    for x,L,b,t in((-4,4,2,.3),(-1.6,3,2,.4),(1.4,4,2,0),(4,3,2,-.4)):d(x,-5,L,b,1,0,t)
    f=leve.faces(g);f['P']=f['P']*.5;g.leve=f;return g
@tropa
def carnical():   # devorador de cadáveres: pele e osso, peito aberto em carne viva, garras compridas e calça rasgada
    pl=PELES['ghoul'];V=pix(VIVA)
    def fim(P,F):
        P['dentes']=(dentes_ghoul(),(0,1.3,4.4),'cabeca')
        g=P['tronco'][0];q,h,w,d=F['q'],F['h'],F['w'],F['d'];y0,y1=q+7,q+h-3
        g.caixa((-w-3,q+1,-d-3),(w+3,y0,d+3),0,0,'-');g.caixa((-2.4,q,-d+1),(2.4,y0+1,d-1),pix(pl),var=.05);g.caixa((-2.4,q,d-2),(2.4,y0,d-1),V,0,'pinta',var=.05)   # cintura de osso
        g.caixa((-w+.6,y0,d-1.8),(w-.6,y1,d+1),0,0,'-');g.caixa((-w+.6,y0,d-2.8),(w-.6,y1,d-1.7),'#3a0c0e',var=.05);g.caixa((-1,y0,d-2),(1,y1,d+.8),V,var=.04)
        for k,y in enumerate(np.linspace(y0,y1-1.6,5)):[traco(g,[(0,y+1.4,d+.2),(s*(w-1),y+.8,d+.3),(s*(w+.2),y-.2,d-2)],.8,.75,('#e0b48a','#c98f66')[k%2]) for s in(-1,1)]
        g.livre((-w-2,y0-1,d-3),(w+2,y1+2,d+3),lambda X,Y_,Z:(Z<d+1.6-(abs(X)>w-1))&(abs(X)<w+1)&((Y_>y1-2.2+1.5*np.sin(X*1.3))|(X>1.4+1.3*np.sin(Y_*1.1)+(Y_-y0)*.2)&(Y_<y0+6)|(X<-w+1.4+np.sin(Y_*1.7))),pix(pl),0,'+',var=.05)   # pele rasgada por cima: só parte das costelas aparece
        for y in range(q+1,q+h,3):g.cap((0,y,-d+.6),(0,y+1,-d-1.6),1.1,.5,pl[3])
        for s,b in lados(P,'ante'):
            I=np.argwhere(b.f);y=I[:,1].min()-b.o[1]+1
            [b.cap((x,y+1,.5),(x*1.7,y-5,2),.9,.75,pix(pl)) for x in(-2,0,2)];[b.cap((x*1.7,y-5,2),(x*1.6,y-10,5.4),.75,.3,'#2a1a1a') for x in(-2,0,2)];b.cap((s*-2,y+3,1),(s*-4.6,y-1,4),.9,.35,'#2a1a1a')
        for l,o_ in(('D',0),('E',3)):   # calça em farrapos, aberta na coxa e no joelho
            c=P['perna'+l][0];c.livre((-3,-9+o_,1),(2,-3+o_,9),lambda X,Y_,Z:((X+.5)/1.7)**2+((Y_+6-o_)/2.6)**2<1,V,0,'pinta',var=.05)
            k=P['canela'+l][0];k.livre((-6,-99,-6),(6,2,9),lambda X,Y_,Z:Y_<-1-acaso(np.floor(X/1.5),np.floor(Z/1.5),o_)*4,pix(pl),0,'pinta',var=.05);[k.cap((x,-2,z),(x*1.3,-7-(x>0)*2,z*1.3),.8,.4,PAL['calcav'][1]) for x,z in((-2.4,1.6),(2.4,1.8),(0,-2.6))]
        f=pix(T('azul'));mat(g,(-w,q-1,-d-1),(w,q+2,d+1),'calcav',1,0);g.livre((-w-1,q-9,-d-2),(w+1,q+2.4,d+2),lambda X,Y_,Z:((Z>d)|(Z<-d))&(abs(X+1.5*(Z>0))<2.6+(Z<0))&(Y_>q-7+acaso(np.floor(X/2),5)*5),f,var=.04)   # trapo do time na cintura
        a=P['bracoE'][0];a.caixa((-2.7,-7,-2.7),(2.7,-3,2.7),f,var=.04);a.cap((2.4,-5,-1),(4,-11,-2),.8,.5,T('azul')[2])
    bd={'bracoD':(-4,0,-38),'anteD':(-44,0,26),'bracoE':(-30,0,34),'anteE':(-36,0,-6),'pernaD':(-16,0,-13),'canelaD':(20,0,2),'pernaE':(-4,0,15),'canelaE':(22,0,-2),'cabeca':(-4,-6,8)}
    o=A(f=dict(FIS['humano'],w=5,d=3,q=22,h=20,b=2,la=13,lf=12,lm=3,p=2,t=11,cv=12,cz=4),pele='ghoul',ca='calcav',bo='pele',tipo='punho',semxale=1,
        q=dict(parado=bd,anda=dict(bd,bracoD=(-44,0,-26),bracoE=(6,0,28),pernaD=(22,0,-8),canelaD=(26,0,0),pernaE=(-36,0,8),canelaE=(22,0,0)),golpe={'bracoD':(-130,8,-14),'anteD':(-26,0,0),'bracoE':(-70,-10,30),'anteE':(-30,0,0),'cabeca':(-16,0,0)}),c=dict(sem=1,x=cab_ghoul))
    pronto('carnical',o,1.02,fim)
@tropa
def aberracao():   # zumbi inchado, costurado com pedaços de corpos diferentes: barriga aberta, um braço de cada cor e um terceiro nas costas
    def cab(h):podre_cab(h);mat(h,(-6,8,-6),(0,11,6),'ferro',1);[h.caixa((x,9,6),(x+1,10,7),ACOC,METAL) for x in(-5,-2)]
    def cor(P,n,pl):g=P[n][0];g.livre((-20,-40,-20),(20,20,20),lambda X,Y,Z:np.ones(np.broadcast(X,Y,Z).shape,bool),pix(PELES[pl]),0,'pinta',var=.04)
    def fim(P,F):
        g=P['tronco'][0];q,h,d,w=F['q'],F['h'],F['d'],F['w'];Y=lambda k:q+int(round(k*h/14));zb=d+5
        g.livre((-w-3,q-2,-d-3),(w+3,Y(15),zb+3),lambda X,Y_,Z:X>3+np.sin(Y_*.7),pix(PELES['zumbi']),0,'pinta',var=.04);mancha(g,(-w-3,q-2,-d-3),(w+3,Y(15),zb+3),PELES['podre'][0],.16,3,4)
        g.livre((-7,q+1,d-1),(6,Y(9),zb+4),lambda X,Y_,Z:((X+.5)/6)**2+((Y_-Y(4.6))/(h*.27))**2<1,0,0,'-');g.caixa((-7,q,d-2),(7,Y(9),d+.6),pix(CRU),var=.05)   # barriga aberta
        for i,y in enumerate((Y(2.6),Y(4),Y(5.4))):traco(g,[(-4.5,y,d+2),(-1.5,y+1.4,d+3.2),(1.5,y-.6,d+3.2),(4,y+.8,d+2)],1.25,1.25,('#c0606a','#a84a56','#d07a7e')[i])
        traco(g,[(2,Y(3),d+3),(3,q+2,zb+1.5),(2,q-4,zb+2),(3.4,q-8,zb+1)],1.2,1,'#b85662')
        [g.caixa((x,Y(7.6),d+1),(x+1.2,Y(9),d+4),OSSO[2]) for x in(-4,-1.4,1.2,3.8)];costura(g,[(3+int(round(np.sin(y*.7))),y) for y in range(Y(9),Y(13))],d+1);costura(g,[(-w+2+i,Y(10)) for i in range(8)],d+1)
        [cor(P,n,'zumbi') for n in('bracoE',)];a=P['bracoD'][0];mancha(a,(-12,-30,-12),(12,9,12),PELES['podre'][0],.25,3);[a.caixa((x,-4,5),(x+1,-3,9),'#2a1a16',0,'pinta',var=0) for x in(-4,-1,2)]
        b=P['bracoE'][0];mat(b,(-6,-2,-6),(7,5,6),'ferro',1,0);[traco(b,[(x,4,0),(x+1,10,0)],1.6,.5,ACOC,METAL) for x in(0,5)]
        k=G(70,70,50,40);pele(k,(-3,-3,-3),(3,11,3),PELES['zumbi']);k.cap((1,10,0),(7,21,5),2.8,2.4,pix(PELES['zumbi']),var=.04);k.cap((6,18,4),(7,21,5),1.6,1.6,OSSO[2]);pele(k,(4,20,2),(11,26,9),PELES['zumbi']);[k.cap((x,25,z),(x+(x-7)*.5,31,z+3),1.1,.5,pix(PELES['zumbi'])) for x,z in((5,4),(7.5,3),(10,4),(11,7))];k.caixa((-4,1,-4),(4,2,4),'#2a1a16',0,'pinta');P['braco3']=(k,(w-1,q+h-1,-d+1),'tronco')
        mat(g,(-w-1,Y(13),-d-1),(w+1,Y(15),d-2),'azul',1,0);[g.cap((x,y-3,-d),(x*1.1,y+4,-d-4),2.1,.6,OSSO[1]) for x,y in((-4,Y(11)),(0,Y(13)),(4,Y(11)))]
    o=muda(MORTOS['aberracao'],f=dict(w=12,b=6,lm=7,cv=10),pele='podre',omE=None,faixa=None,x=None,forte=0,cinto=('couro','argola'),sa=('trapo',6),tanga=('azul',9,None),c=dict(w=5,h=11,ye=5,to='nada',sob=0,bochecha=0,boca='nada',nariz=[],queixo=None,pele='zumbi',x=cab));pronto('aberracao',o,1.16,fim)
@tropa
def dracolich_():
    P=dracolich();h=P['cara'][0];f=pix(T('osso'))
    for s in(-1,1):traco(h,[(s*4,7,-2),(s*9,12,-8),(s*11,19,-13),(s*8,26,-15)],2.2,.7,f);traco(h,[(s*5,3,-3),(s*10,4,-9),(s*13,8,-14)],1.7,.6,f);bx(h,s,(2.6,2.4,3),(5.6,5,6),'#8ff4ff',LUZ,var=0)
    g=P['tronco'][0];g.elip((0,19,2),(4,4.4,6),luz2('#48c0f0','#e8ffff'),LUZ,'novo',var=0);[cristal(g,(x,24,z),(x*2.2,33+L,z-7),2.4) for x,z,L in((-3,6,2),(3,6,2),(-3,-3,5),(3,-3,5),(0,1,9),(0,-9,4))]
    for k in P:
        if k[:4]=='pesc' and k[4:].isdigit():P[k][0].caixa((-1.4,-1.4,0),(1.4,1.4,5),luz2('#48c0f0','#d8ffff'),LUZ,'novo',var=0)
    faz_fera('dracolich',dict(P=P),None,E2*1.25,q=DRG)
# ---- elfos
def asas_elmo(h,c=ACOC,y=8,k=1.):[bx(h,s,(5.6+i*.7,y+i*1.7*k,-1-i*1.7),(7+i*.7,y+4*k+i*2.2*k,1-i*1.7),c,METAL) for s in(-1,1) for i in range(4)]
@tropa
def lamina():
    def gl():
        g=G(50,150,20,44);haste(g,-20,26,'madeira',1,(-12,6));ouro(g,(-3,25,-2),(3,28,2));m=lambda X,Y:(abs(X-((Y-28)/30)**2*-9-0)<1.2+np.sin(np.clip((Y-26)/36,0,1)*2.9)*3.4)
        g.livre((-16,27,-1),(8,62,1),lambda X,Y,Z:m(X,Y),lambda X,Y,Z:np.where((X<((Y-28)/30)**2*-9-.6)[...,None],H('#f2f8fa'),H('#a8bcc4')),METAL,var=.02);g.livre((-16,31,-1),(8,52,1),lambda X,Y,Z:abs(X-((Y-28)/30)**2*-9-1)<.8,'#8ff0d0',LUZ,'pinta',var=0);return golpes.vira(g)
    def fim(P,F):capona(P,F,'verde',larg=4,L=24);troca(P,'armaD',gl());[placas(a,s,2,'aco',2,2,ESM) for s,a in lados(P)]
    o=muda(ELFOS['lamina'],f=dict(w=5,q=19),om=None,D='glaive',c=dict(x=asas_elmo));pronto('lamina',o,1.04,fim)
@tropa
def arqueira():
    def cab(h):capuz2(h,'verdeesc',None,8);[h.elip((x,12+abs(x)*.1,5),(1.8,1,1.6),FO[1+i%3]) for i,x in enumerate((-5,-2.5,0,2.5,5))];h.caixa((-1,11,6.4),(1,13,7.6),ESM,LUZ,var=0);[bx(h,s,(6,5+i*.8,1-i),(8+i*1.6,8+i*.9,3-i),PELES['elfov'][2]) for s in(-1,1) for i in range(3)]
    def fim(P,F):g=capona(P,F,'folha',L=22,larg=4,rasga=7,fundo=5);aljava(P,F,'casca',('#4fc05a','#f0ece2'))
    o=muda(ELFOS['arqueira'],f=dict(w=5,q=18),manto=None,c=dict(ch=[],x=cab));pronto('arqueira',o,1.03,fim)
@tropa
def pantera():   # fera da lua: placas de prata e listras acesas
    LN=luz2('#58c8f0','#d8fbff')
    def corpo_(g):
        for s in(-1,1):
            for z in(-12,9):g.livre((-12,12,z-3),(12,26,z+4),lambda X,Y,Z:(X*s>0)&(abs(Z-z-(Y-18)*.5)<.8),LN,LUZ,'pinta',var=0)
        for z in(-9,-3,3):mat(g,(-4,23,z),(4,27-abs(z)*.1,z+4),'aco',1,0);g.cap((0,26,z+1),(0,31,z-3),1.5,.5,ACOC,METAL)
    def cara():
        h=PANT['cara']();I=np.argwhere(h.f);y=I[:,1].max()-h.o[1];mat(h,(-3,3,3.4),(3,6,6.4),'aco',2,0);h.livre((-5,5,3),(5,14,5),lambda X,Y,Z:(np.hypot(X,Y-10)<4)&(np.hypot(X,Y-11.6)>3),ACOC,METAL,var=0);h.caixa((-1,7,4),(1,9,5.6),'#8fe4ff',LUZ,var=0);return h
    p=dict(PANT,x=mais(PANT.get('x'),corpo_),cara=cara);faz_fera('pantera',p,None,E2*1.16)
@tropa
def cervo():   # guardião antigo: galhada em flor acesa e manto de musgo
    LF=luz2('#8ff0c0','#f4ffe0')
    def cara():
        h=CERVO['cara']();
        for s in(-1,1):traco(h,[(s*9,18,-2),(s*16,22,-3),(s*20,30,-1)],1.5,.6,CA[2]);traco(h,[(s*16,22,-3),(s*22,23,2)],1.1,.5,CA[2]);[h.elip((s*x,y,z),(2.2,2.2,2.2),LF,LUZ,var=0) for x,y,z in((20,31,-1),(22.6,24,2))]
        return h
    def manto(g):franja(g,(-8,22,-16),(8,32,12),'folha',6,2);[g.elip((x,31,z),(1.4,1.2,1.4),c) for x,z,c in((-4,-10,'#f4f0ff'),(3,-4,'#ffd0e8'),(-2,3,'#f4f0ff'),(5,7,'#fff0a0'))]
    p=dict(CERVO,x=mais(CERVO.get('x'),manto),cara=cara);faz_fera('cervo',p,None,E2*1.2,q={k:dict(v,pesc=(v['pesc'][0]-14,0,0),cara=(v['cara'][0]+10,0,0)) for k,v in FER.items()})
# ---- anões
@tropa
def guardiao():
    def cab(h):
        for s in(-1,1):traco(h,[(s*6,10,0),(s*11,12,0),(s*13,19,1)],2.3,.8,OSSO[2]);ouro(h,*[tuple(q) for q in((min(s*8,s*10.4),9,-3),(max(s*8,s*10.4),14,3))])
        h.caixa((-1,11,-6),(1,16,5),pix(T('azul')),var=.05)
    def porta():   # escudo-portão de aço com runa
        g=G(50,60,24,30);mat(g,(-9,-12,-1),(9,11,2),'ferro',1);[ouro(g,a,b) for a,b in(((-10,-13,-1),(10,-11.6,3)),((-10,9.6,-1),(10,11,3)),((-10,-13,-1),(-8.6,11,3)),((8.6,-13,-1),(10,11,3)))];mat(g,(-7,-9,1),(7,8,3),'azul',1,0);rosto_anao(g,0,3,1);return g
    def fim(P,F):troca(P,'armaE',porta());[placas(a,s,4,'aco',2,2,None) for s,a in lados(P)];capona(P,F,'azul',larg=2,fundo=4)
    o=muda(ANOES['guardiao'],f=dict(w=9,b=4),om=None,omD=None,omE=None,c=dict(x=cab));pronto('guardiao',o,1.04,fim)
@tropa
def fuzileiro():
    def fim(P,F):
        capona(P,F,'azul',L=15,larg=3,fundo=5,pelo='pelo');g=P['armaD'][0];I=np.argwhere(g.f);y=I[:,1].max()-g.o[1];[g.cap((0,y-22,0),(0,y+1,0),2.2,2.2,pix(T('ferro')),METAL,var=.03),g.torno((0,0),(y-1,y+2.6),(3.4,3.8),OURO,METAL,var=.03),g.torno((0,0),(y,y+2.8),(2.3,2.5),'#14100c',0,'pinta',var=0),g.cap((0,y-24,-3.4),(0,y-12,-3.4),1.6,1.6,OURO,METAL)];g.caixa((-1,y-12,-4.4),(1,y-11,-2.4),'#8fe4ff',LUZ,var=0)
        placas(P['bracoE'][0],1,3,'cobre',2,2,None)
    o=muda(ANOES['fuzileiro'],f=dict(w=8),c=dict(x=mais(ANOES['fuzileiro']['c'].get('x'),lambda h:h.cap((7,12,-2),(13,20,-9),1.8,.6,'#f0ece2'))));pronto('fuzileiro',o,1.03,fim)
@tropa
def runista():   # pedras de runa giram em volta
    LR=luz2('#4ab8f0','#d8f8ff')
    def pedras_(P,o,F):
        for i,(x,y,z,r) in enumerate(((-15,18,-9,'N'),(0,27,-13,'X'),(15,18,-9,'Y'))):
            def f(g):pedras(g,(-5,-7,-2),(5,7,2),T('pedra'),'#3c4650',4,0);arte(g,RUNAS[r],-2.5,3,1.6,3,{'#':('#9fe8ff',LUZ)});ouro(g,(-6,-8,-2),(6,-6,2))
            solto(P,f'runa{i}',(x,F['q']+y,z),f)
    o=muda(ANOES['runista'],xp=mais(ANOES['runista'].get('xp'),pedras_));pronto('runista',o,1.03,lambda P,F:[placas(a,s,2,'marinho',2,2,'#9fe8ff',LUZ) for s,a in lados(P)],q={k:{f'runa{i}':((8 if k!='parado' else 0),(i-1)*-22+(0 if k=='parado' else 14),(i-1)*6) for i in range(3)} for k in('parado','anda','prep','golpe','fim')})
@tropa
def canhao_():   # a boca do canhão é uma cabeça de dragão
    P=canhao();c=P['cano'][0];L='latao'
    mat(c,(-7,4,20),(7,9,33),L,1,0);mat(c,(-5,8,24),(5,10,38),L,2,0);mat(c,(-6,-9,22),(6,-5,36),L,1,0);[bx(c,s,(5,-6,20),(8,6,27),pix(T(L)),METAL,var=.03) for s in(-1,1)]
    for s in(-1,1):traco(c,[(s*5,8,24),(s*9,14,18),(s*9,20,10)],2.3,.7,OUROC,METAL);bx(c,s,(4,9,28),(7.4,12,32),'#ff8a2a',LUZ,var=0);[c.cap((s*x,6,z),(s*x,2,z),1,.4,'#f4ecd8') for x,z in((4.6,36),(5.6,31))];[c.cap((s*x,-6,z),(s*x,-2,z),1,.4,'#f4ecd8') for x,z in((4.4,34),(5.4,29))]
    maquina('canhao',P,dict(parado={'cano':(-8,0,0)},anda={'cano':(-8,0,0),'roda1':(20,0,0),'roda-1':(20,0,0)},golpe={'cano':(-14,0,0,0,0,-4)}),E2*1.02)
# ---- goblins
@tropa
def trombadinha():
    def lenco(P,o,F):
        g=G(40,40,60,20);f=pix(T('vermelho'));[g.livre((x0-2,-24,-30),(x0+3,2,2),lambda X,Y,Z:(abs(X-x0+np.sin(Z*.3))<1.7)&(abs(Y+1-Z*.3-np.sin(Z*.45+x0)*1.2)<1)&(-Z<L),f,var=.03) for x0,L in((-3,20),(2,14))];P['lenco']=(g,(0,F['q']+F['h'],-F['d']),'tronco')
    def fim(P,F):troca(P,'armaD',reta('aco',17,2.4,luz='#8aff7a'));troca(P,'armaE',reta('aco',17,2.4,luz='#8aff7a'));g=P['cabeca'][0];mat(g,(-6,-2,-6),(6,2,7),'vermelho',1,0)
    o=muda(GOBS['trombadinha'],f=dict(w=4,cv=18,cz=5,q=10,la=8,lf=8),xp=lenco,c=dict(w=5,to='brilho',olho='#ffe23a',ch=[('capuz','marinho',COUROC)]));pronto('trombadinha',o,1.03,fim)
@tropa
def estilingue():
    def cab(h):mat(h,(-7,7,-6),(7,10,6),'cobre',1,0);[h.caixa((x,8,6),(x+1.4,9.4,7.2),ACOC,METAL) for x in(-5,-1,3)];h.cap((5,10,0),(8,17,-2),1.1,.5,'#e23a34')
    def fim(P,F):
        a=P['bracoE'][0];mat(a,(-4,-1,-4),(6,3,4),'cobre',1,0);[a.cap((x,3,0),(x+1,7,0),1.3,.4,ACOC,METAL) for x in(0,4)]
        g=G(40,50,30,20);mat(g,(-7,-8,-3),(7,5,3),'couro',1,0);ouro(g,(-8,4,-4),(8,6,4));[g.elip((x,7+y,0),(3,3,3),c,t) for x,y,c,t in((-4,0,'#8b8e94',0),(3,0,'#2c313c',0),(0,3,'#ff8a2a',LUZ))];P['pedras']=(g,(0,F['q']+6,-F['d']-4),'tronco')
    o=muda(GOBS['estilingue'],f=dict(q=10,cv=6),c=dict(x=cab));pronto('estilingue',o,1.05,fim)
@tropa
def jogabomba():
    def fim(P,F):
        g=G(60,70,50,24);mat(g,(-9,-9,-3),(9,3,3),'couro',1,0)
        for x,z,h in((-6,-1,9),(0,-2,13),(6,-1,9)):disco(g,-8,h,3.2,'vermelho',x,z);disco(g,-2,0,3.8,'latao',x,z);g.torno((x,z),(h,h+5),(3.4,.6),'#f0ece2',0);chama(g,(x,-9,z-1),1.5,4)
        P['foguetes']=(g,(0,F['q']+8,-F['d']-5),'tronco');a=P['bracoD'][0];mat(a,(-6,-1,-4),(4,3,4),'latao',1,0)
    o=muda(GOBS['jogabomba'],f=dict(w=6,b=3));pronto('jogabomba',o,1.04,fim)
# ---- trolls
@tropa
def brigao():
    def cab(h):h.caixa((-5,10,-6),(5,12,5),pix(T('osso')),var=.04);[traco(h,[(s*5,11,2),(s*9,13,3),(s*10,18,5)],1.7,.5,OSSO[1]) for s in(-1,1)]
    def fim(P,F):espinhos(P,F,5,6);[(franja(a,(-6,-5,-6),(6,5,6),'pelo',4,s),caveira(a,s*2,4,5,1,1)) for s,a in lados(P)]
    o=muda(TROLLS['brigao'],f=dict(w=8,cv=24,cz=7,la=13,lf=12,lm=6),omE=None,c=dict(pr=1.7,cab=('fogo','moicano',14),x=cab));pronto('brigao',o,1.05,fim)
@tropa
def lanceiro():
    def cab(h):[h.cap((np.sin(a)*4,11,-3),(np.sin(a)*13,12+np.cos(a)*(16-abs(a)*3),-6),1.5,.9,(PNS+('#2b62cf',))[i%4]) for i,a in enumerate(np.linspace(-.9,.9,5))]
    def escudo(P,F):g=G(50,70,20,36);g.livre((-11,-20,-3),(11,20,3),lambda X,Y,Z:((X/10)**2+(Y/19)**2<1)&(abs(Z+1+X*X*.02)<1.2),pix(T('madeira')),var=.03);mascara(g,(0,0,0),6,10,'x');[g.cap((s*3,18,0),(s*6,27,0),1.3,.6,PNS[i]) for i,s in enumerate((-1,1))];P['escudo_c']=(golpes.vira(golpes.vira(g)),(0,F['q']+9,-F['d']-7),'tronco')
    o=muda(TROLLS['lanceiro'],f=dict(w=5,q=20),colar=1,c=dict(x=cab));pronto('lanceiro',o,1.04,lambda P,F:(escudo(P,F),[franja(a,(-4,-4,-4),(4,4,4),'palha',4,s) for s,a in lados(P)]))
@tropa
def vodu():
    def cab(h):
        mascara(h,(0,6,7),8,13,'x');[h.cap((np.sin(a)*6,13+np.cos(a)*3,4),(np.sin(a)*(18-abs(a)*2),13+np.cos(a)*(16-abs(a)*2),1),1.5,.9,(PNS+('#2b62cf',))[i%4]) for i,a in enumerate(np.linspace(-1.2,1.2,9))];[bx(h,s,(2.6,7.2,9),(5.4,8.8,10.6),'#9cffb0',LUZ,var=0) for s in(-1,1)]
    o=muda(TROLLS['vodu'],f=dict(w=5,cv=18),xp=capap,om='folha',c=dict(cab=None,x=cab));pronto('vodu',o,1.05)
@tropa
def hiena():
    def cara():
        h=HIENA['cara']();h.caixa((-4.6,3,2),(4.6,7.4,5.8),pix(T('osso')),var=.04);h.caixa((-2.4,1,5),(2.4,4,10),pix(T('osso')),var=.04);[bx(h,s,(1.4,3.4,5),(4,5.4,6.6),'#ffb52e',LUZ,var=0) for s in(-1,1)];[traco(h,[(s*4,7,3),(s*8,10,2),(s*9,15,4)],1.5,.5,OSSO[2]) for s in(-1,1)];return h
    def x(g):[g.cap((0,24,z),(0,32,z-6),1.8,.6,(PNS+('#2b62cf',))[i%4]) for i,z in enumerate((8,2,-4,-10))];[mx(g,s,(5.4,13,3),(7.6,20,11),'osso',1,0) for s in(-1,1)]
    faz_fera('hiena',dict(HIENA,x=mais(HIENA['x'],x),cara=cara,xpesc=mais(HIENA['xpesc'],lambda n:[bx(n,s,(4.6,2.4,z),(7.4,4,z+1.6),OSSO[2]) for s in(-1,1) for z in(-4,0,4)])),None,E2*1.18)
PV=('#12705f','#1f9c82','#4fd0a8');PQ=('#c42a26','#f04a30');PA=('#e8a01c','#ffd44a');PZ=('#1f4fb8','#3f7cf0')
CV_=dict(fora=(PV[0],PV[1],PQ[1]),meio=(PV[1],'#2fb593',PA[1]),perto=(PZ[0],PZ[1]),osso=SP)   # cores da Serpente Alada
CG=dict(fora=('#7a5430','#8d6238','#4a3220'),meio=('#e2d6bc','#f4ecd8','#b98d54'),perto=('#fbf6e8','#ece2cc'),osso=('#a87a42','#ba8a4e','#c39556','#d3a868'))   # e do Grifo
def asa_ave(s,c=CV_):   # asa aberta, pena por pena: as da ponta viram para fora e as de dentro caem
    w=G(150,120,16,64);B=lambda t:np.array((38*t,15*np.sin(t*2.2)))
    def pena(r,a,L,larg,z,cs):
        d=np.array((np.cos(a),np.sin(a)));X0=s*r[0];lo=(min(X0,X0+s*d[0]*L)-4,min(r[1],r[1]+d[1]*L)-4,z);hi=(max(X0,X0+s*d[0]*L)+4,max(r[1],r[1]+d[1]*L)+4,z+1)
        al=lambda X,Y:((X*s-r[0])*d[0]+(Y-r[1])*d[1])/L;pe=lambda X,Y:abs(-(X*s-r[0])*d[1]+(Y-r[1])*d[0])
        w.livre(lo,hi,lambda X,Y,Z:(al(X,Y)>0)&(pe(X,Y)<larg*np.sqrt(np.clip(1.25-np.clip((al(X,Y)-.6)/.4,0,1)**3,0,1))),lambda X,Y,Z:np.stack([H(c) for c in cs])[np.digitize(al(X,Y),(.62,.86))],var=0)
    for i in range(9):t=i/8;pena(B(t),np.radians(-98+t*100),18+t*13,3.5,-2+i%2,(c['fora'][i%2],)*2+(c['fora'][2],))
    for i in range(7):t=i/6*.92;pena(B(t),np.radians(-92+t*88),11+t*4,3.4,0+i%2,(c['meio'][i%2],)*2+(c['meio'][2],))
    for i in range(6):t=i/5*.85;pena(B(t),np.radians(-85+t*75),6,3.4,2,(c['perto'][i%2],)*3)
    for i in range(14):a,b=B(i/14),B((i+1)/14);w.cap((s*a[0],a[1],.5),(s*b[0],b[1],.5),2.6-i*.08,2.5-i*.08,pix(c['osso']),var=.03)
    w.f,w.c,w.t=[q[:,:,::-1].copy() for q in(w.f,w.c,w.t)];return w   # deitada, as penas coloridas ficam para cima
def cara_serpe():   # cabeça larga de víbora, de boca aberta, com presas compridas e sobrancelha de ouro
    h=G(90,90,90,40);BV=('#e8cc62','#f0d870','#fff0a0');bloco(h,(-7,0,-5),(7,7,6),SP,0,0);bloco(h,(-5.6,0,6),(5.6,5.4,12),SP,0,0,2);bloco(h,(-4,0,12),(4,4,16),SP,0,0,4);h.caixa((-3,7,-5),(3,8.4,5),pix(PV[:3]),var=.03)
    bloco(h,(-5.6,-4,-4),(5.6,-2,3),BV,0,0,1);[bloco(h,(-5+i*.5,-4-i*1.2,2+i*3),(5-i*.5,-2-i*1.2,5+i*3),BV,0,0,i) for i in range(4)];h.caixa((-5,-2,-3),(5,0,3),'#7a1a22');h.caixa((-4,-.9,2),(4,0,14),'#a8303a')
    for s in(-1,1):
        h.cap((s*3.4,0,14),(s*3.4,-6,13),1.2,.5,'#fff8e6');h.cap((s*4.4,0,9),(s*4.4,-3,9),.9,.5,'#fff8e6');h.cap((s*2.6,-6,12),(s*2.6,-3.4,12.6),.8,.4,'#fff8e6');bx(h,s,(5,2.4,4),(7.6,5.2,8),'#ffd23c',LUZ,var=0);bx(h,s,(7,2.4,5.6),(8,5.2,6.6),'#140e0c',var=0);h.cap((s*5,6.4,10),(s*8,8.4,0),1.5,1.2,OURO,METAL);bx(h,s,(1.4,2.6,15),(2.8,3.8,16.4),'#0e1c18',var=0);h.cap((s*7,3,0),(s*9,5,-8),2.2,.8,PQ[1])
    traco(h,[(0,-2.4,12),(0,-4.6,18),(0,-4,22)],.9,.7,'#e23a34');[h.cap((s*.3,-4,22),(s*2,-3,25),.7,.5,'#e23a34') for s in(-1,1)];joia(h,0,6,11,1,'#3fd0ff');return h
def gola_penas(g,R0,R1,N,z0,cai,cs,corta=-.55,sem=0):   # leque de penas largas em volta do pescoço, caído para trás
    def m(X,Y,Z):r=np.hypot(X,Y);a=np.arctan2(X,Y);f=abs((a*N/(2*pi)+.5*sem)%1-.5)*2;return (r>R0)&(r<R1-(1-np.sqrt(np.clip(1-f**2,0,1)))*(R1-R0)*.45)&(abs(Z-z0+(r-R0)*cai)<1.15)&(np.cos(a)>corta)
    def c(X,Y,Z):r=np.hypot(X,Y);a=np.arctan2(X,Y);u=a*N/(2*pi)+.5*sem;i=np.floor(u).astype(int)%len(cs);f=abs(u%1-.5)*2;k=np.stack([H(q) for q in cs])[i];t=(r-R0)/(R1-R0);return np.where((t>.8)[...,None],H(PQ[1] if R1>16 else PA[1]),k*np.where(f>.8,.72,np.where(f<.16,1.18,1))[...,None]).clip(0,1)
    g.livre((-R1,-R1,z0-(R1-R0)*cai-3),(R1,R1,z0+2),m,c,var=0)
def serpe():
    P=dragao(dict(pl=SP,ventre=('#d8b84a','#e8cc62','#f0d870','#fff0a0'),W=6,H=10,L=8,Q=16,r=2,sempata=1,pesc=(6,5.6,6),cauda=(12,5.6,6),esp=PQ[1],cara=cara_serpe,asa=asa_ave,x=lambda g:(mat(g,(-7,15,-3),(7,27,3),'azul',1,0),ouro(g,(-7,15,-3),(7,27,-2)),ouro(g,(-7,15,2),(7,27,3)),joia(g,0,21,3,2,'#3fd0ff'))))
    n,p,q=P['pesc5'];k=G(80,80,60,40);k.cola(n) if hasattr(k,'cola') else None;gola_penas(k,4,21,11,0,.22,(PV[1],PV[0]),corta=-.35);gola_penas(k,4,14,11,2,.22,(PZ[1],PZ[0]),corta=-.35,sem=1);P['gola']=(k,(0,0,1),'pesc5')
    for i in range(1,12):   # crista de penas no dorso e leque na ponta do rabo
        n=P[f'rabo{i}'][0];i<9 and [n.cap((0,5-i*.35,-1-j*3),(0,9.5-i*.5,-5-j*3),1.3,.6,(PQ[1],PA[1])[j]) for j in(0,1)]
    def leque(n):[(n.cap((0,0,-1),(np.sin(a)*13,np.cos(a)*2,-4-np.cos(a)*13),1.9,1.6,(PV[1],PV[0])[abs(i)%2]),n.cap((np.sin(a)*13,np.cos(a)*2,-4-np.cos(a)*13),(np.sin(a)*15,np.cos(a)*2,-4-np.cos(a)*15),1.7,1,PQ[1])) for i,a in zip(range(-3,4),np.linspace(-1,1,7))]
    k=G(50,30,50,14);leque(k);P['leque']=(k,(0,0,-4),'rabo11');return P
RS=lambda f,k=1:{f'rabo{i}':((-14,-6,2,8,10,8,0,-8,-12,-12,-8,0)[i],k*(10,26,32,28,10,-14,-28,-32,-26,-16,0,10)[i]+f*9*np.sin(i*.9),0) for i in range(12)}
SRP=dict(parado={'pesc0':(-34,0,0),'pesc1':(-34,0,0),'pesc2':(-22,0,0),'pesc3':(6,0,0),'pesc4':(26,0,0),'pesc5':(30,0,0),'cara':(24,0,0),**RS(0),**golpes.voo(78,18,4)})
SRP['anda']=dict(SRP['parado'],**RS(1),**golpes.voo(86,14,4));SRP['golpe']=dict(SRP['parado'],**RS(-1),pesc0=(-20,0,0),pesc1=(-14,0,0),pesc2=(-4,0,0),pesc3=(10,0,0),pesc4=(18,0,0),pesc5=(14,0,0),cara=(2,0,0),**golpes.voo(74,30,4))
@tropa
def serpente_():faz_fera('serpente',dict(P=serpe()),None,E2*1.05,q=SRP)
@tropa
def tricorne():   # couraça de osso, chifres de ouro e um trono com totens
    def cara():
        h=cara_tric()
        for s in(-1,1):h.cap((s*6.6,11.6,16),(s*7.2,14.6,23),2.2,.7,OUROC,METAL)
        [h.cap((np.sin(a)*16,2+np.cos(a)*16,-3),(np.sin(a)*22,2+np.cos(a)*22,-5),1.9,.5,OSSO[2]) for a in np.linspace(-1.9,1.9,9)];mat(h,(-4,4,3),(4,7,11),'osso',1,0);joia(h,0,6,11,1,'#2cae9a');return h
    def x(g):
        [mx(g,s,(10.6,14,z),(13,26,z+7),'osso',1,0) for s in(-1,1) for z in(-16,8)];[bx(g,s,(13,18,z),(16,20.4,z+2.4),OSSO[2]) for s in(-1,1) for z in(-14,10)]
        mat(g,(-9,31,-14),(9,34,6),'madeira',1,0);[mat(g,(a,34,b),(a+2,48,b+2),'madeira',2,0) for a in(-9,7) for b in(-14,4)];[g.caixa((-11+i*1.8,48+i*1.5,-16),(11-i*1.8,50+i*1.5,8),pix(T('palha')),var=.05) for i in range(6)];mascara(g,(0,42,7),6,8,'x');[g.cap((s*9,50,6),(s*13,60,6),1.4,.7,PNS[(s+1)//2]) for s in(-1,1)]
    faz_fera('tricorne',dict(TRIC,cara=cara,x=mais(TRIC['x'],x)),None,E2*1.25,q={k:dict(v,pesc=(70 if k!='golpe' else 78,0,0),cara=(-66 if k!='golpe' else -52,6,0),rabo=(62,0,0)) for k,v in FER.items()})
# ---- minotauros
def chif(h,L,r=2.8,c=OSSO[2],an=(),ca=OUROC):[(traco(h,[(s*x,y,z) for x,y,z in L],r,.7,c),[h.elip((s*x,y,z),(q,q*.7,q),ca,METAL) for x,y,z,q in an]) for s in(-1,1)]
@tropa
def machadeiro():
    def cab(h):chif(h,[(5,8,0),(11,9,1),(15,14,2),(14,20,4)],2.8,OSSO[2],((9,8.6,.6,3.2),));h.livre((-6,6,-7),(6,14,5),lambda X,Y,Z:Y<11+acaso(X,Z)*3,fio('ruivo'),modo='novo',var=0);h.caixa((-3,-7,4),(3,-2,9),fio('ruivo'),modo='novo',var=0)
    def fim(P,F):
        for s,a in lados(P):franja(a,(-6,-5,-6),(6,5,6),'couro' if 0 else 'pelom',4,s)
        placas(P['bracoE'][0],1,4,'aco',2,2,None,esp=2)
    o=muda(MINOS['machadeiro'],f=dict(w=9,b=5,cv=10,cz=5),omE=None,x=pinta('#2b62cf'),c=dict(chifre=[],x=cab));pronto('machadeiro',o,1.05,fim)
@tropa
def arremessador():
    def fim(P,F):
        g=G(60,70,30,30);mat(g,(-7,-9,-2),(7,7,2),'couro',1,0)
        for x,t in((-5,-.35),(0,0),(5,.35)):g.cap((x*.4,-8,-2),(x+np.sin(t)*10,16,-3),1.1,1.1,COUROE);xx=x+np.sin(t)*9;g.livre((xx-6,8,-4),(xx+6,20,-2),lambda X,Y,Z:(abs(Y-14)<1.6+abs(X-xx)*.55)&(abs(X-xx)<5.6),pix(T('aco')),METAL,var=.03)
        P['machados']=(g,(0,F['q']+9,-F['d']-4),'tronco');placas(P['bracoD'][0],-1,3,'couro',3,1,None)
    o=muda(MINOS['arremessador'],f=dict(w=7,q=17),omD=None);pronto('arremessador',o,1.03,fim)
@tropa
def touro():   # touro de guerra com testeira de bronze
    def cara():
        h=cara_touro(TO,1.55);mat(h,(-5,1.6,5),(5,6,7.8),'latao',1,0);ouro(h,(-1.4,1,6),(1.4,9,9));joia(h,0,5,9,1,'#67ccff',LUZ);[h.elip((s*12,5.4,3.6),(3.2,2.4,3),OUROC,METAL) for s in(-1,1)];return h
    def x(g):[mx(g,s,(8.4,13,z),(11.4,27-i*2,z+8),'latao',1,0) for s in(-1,1) for i,z in enumerate((6,))];[ouro(g,*[tuple(q) for q in((min(s*8.4,s*12),12,6),(max(s*8.4,s*12),14,15))]) for s in(-1,1)];[g.cap((0,32,z),(0,38-abs(z-8)*.3,z-3),2,.6,OUROC,METAL) for z in(14,8,2)]
    faz_fera('touro',dict(TOURO,cara=cara,x=mais(TOURO['x'],x)),None,E2*1.25,q={k:dict(v,pesc=(66 if k!='golpe' else 84,0,0),cara=(-58 if k!='golpe' else -40,6,0),rabo=(18,0,0)) for k,v in FER.items()})
@tropa
def couracado():
    def cab(h):elmo_m(h);chif(h,[(6,8,0),(11,9,1),(15,15,2),(13,22,4)],2.7,OSSO[2],((9,8.6,.6,3.1),(15,15,2,2.5)));[h.caixa((-1,11,z),(1,16+4*np.sqrt(max(0,1-((z+2)/8)**2)),z+1),pix(T('azul')),var=.05) for z in range(-10,5)]
    def escudo():
        g=G(60,60,24,30);g.livre((-16,-16,-1),(16,16,2),lambda X,Y,Z:np.hypot(X,Y)<15.4,pix(T('azul')),var=.02);g.livre((-16,-16,-1),(16,16,3),lambda X,Y,Z:(np.hypot(X,Y)<15.6)&(np.hypot(X,Y)>13),OURO,METAL,var=.03)
        arte(g,["#########","#.......#","#.#####.#","#.#...#.#","#.#.#.#.#","#.#.###.#","#.#.....#","#.#######"],-9,8,2,3,{'#':(OUROC,METAL)},) if 0 else None
        for a,b in(((-8,7),(8,9)),((-8,-9),(-6,9)),((-8,-9),(8,-7)),((6,-9),(8,5)),((-4,3),(8,5)),((-4,-5),(-2,5)),((-4,-5),(4,-3)),((2,-5),(4,1))):g.caixa((*a,1),(*b,3),OUROC,METAL,var=.03)
        return g
    def fim(P,F):troca(P,'armaE',escudo());capona(P,F,'azul',larg=4,fundo=5);[placas(a,s,4,'aco',3,2,None) for s,a in lados(P)]
    o=muda(MINOS['couracado'],xp=None,f=dict(w=10,b=5),om=None,c=dict(chifre=[],x=cab));pronto('couracado',o,1.05,fim)
@tropa
def talos():   # estátua que acordou: rachaduras acesas, ombros de templo e chifres de ouro
    LB=luz2('#4ac8f0','#d8fbff')
    def racha(g,F,Y):
        z=F['d']+1;[g.livre((-F['w']-1,F['q'],z-4),(F['w']+1,Y(14),z+2),lambda X,Y_,Z:abs(X-x0-np.sin(Y_*.8+x0)*1.6)<.8,LB,LUZ,'pinta',var=0) for x0 in(-8,8)];arte(g,["#############","#...........#","#.#########.#","#.#.......#.#","#.#.#####.#.#","#.#.#...#.#.#","#.#...#.#.#.#","#.#####.#.#.#","#.......#...#"],-6.5,Y(12.4),z,z+2,{'#':('#4ab4dc',CRISTAL)})
    def cab(h):ouro(h,(-7,8,-7),(7,10.4,7));[h.cap((x,10,6),(x*1.1,15+(x==0)*4,6),1.5,.5,OUROC,METAL) for x in(-5,0,5)];chif(h,[(6,7,0),(14,8,1),(21,14,2),(22,23,4),(17,31,6)],3.3,OUROC,((11,7.6,.6,4),(21.4,15,2.2,3.4)),T('latao')[1]) if 0 else [(traco(h,[(s*6,7,0),(s*14,8,1),(s*21,14,2),(s*22,23,4),(s*17,31,6)],3.3,.9,OUROC,METAL)) for s in(-1,1)]
    def fim(P,F):
        for s,a in lados(P):pedras(a,(-7,0,-7),(7,6,7),('#8a7f6c','#a09480','#aea28e','#c8beaa'),'#5e5546',5,0);X=sorted((s*-7,s*9));ouro(a,(X[0],5,-8),(X[1],7,8));[cristal(a,(s*x,6,z),(s*(x+2),13+L,z-1),2.2,LB) for x,z,L in((0,-3,2),(4,1,0),(-2,3,-2))]
    b=MINOS['talos'];c=dict(b['c']);o=muda(b,f=dict(w=12,h=20,q=15,lm=7),x=racha,c=dict(chifre=[],x=mais(lambda h:h.caixa((-5,7,4),(5,8,7),'#8a7f6c'),cab)));pronto('talos',o,1.18,fim)
def roda():
    a=sys.argv[1:]
    if a and a[0]=='zz':s0=leve.salva;leve.salva=lambda n,*x,**k:s0('zz_'+n,*x,**k);a=a[1:]
    import traceback
    for n in a or list(T_):
        try:T_[n]()
        except Exception:print('ERRO',n,traceback.format_exc()[-500:])
# ---- segunda leva: Dragão-Fada, Ent, Espectros, Clérigo, Ancião, Trabuco, Girocóptero e Javali
def asa_borboleta(s):   # asa de borboleta aberta: duas folhas de borda escura com pontos de luz e o meio em degradê
    w=G(140,110,8,54);C=[H(q) for q in('#ffe08a','#ff9ac8','#d04ab8','#7a2c9c')]
    def folha(X,Y,cx,cy,rx,ry,g_):
        a=np.radians(g_);x,y=X*s-cx,Y-cy;u,v=x*np.cos(a)+y*np.sin(a),-x*np.sin(a)+y*np.cos(a);an=np.arctan2(v/ry,u/rx);return np.hypot(u/rx,v/ry)/(1-.07*abs(np.sin(an*4.5))),an
    def d(X,Y):a,i=folha(X,Y,27,13,27,13,24);b,j=folha(X,Y,18,-14,18,13,-38);return np.where(a<b,a,b),np.where(a<b,i,j)
    def cor(X,Y,Z):
        k,an=d(X,Y);r=np.hypot(X*s,Y)/50;raio=np.arctan2(Y+1,X*s+3);c=np.stack(C)[np.clip((r*4.2+acaso(X//2,Y//2)*.8-.4).astype(int),0,3)];c=np.where((abs((raio*5.5)%1-.5)<.06)[...,None],H('#5a1c7c'),c)
        return np.where((k>.84)[...,None],np.where(((np.sin(an*13)>.62)&(k>.87)&(k<.97))[...,None],H('#ffe9a8'),H('#2c1046')),c)
    w.livre((-66,-44,-.6),(66,48,.6),lambda X,Y,Z:(X*s>0)&(d(X,Y)[0]<1),cor,0,var=.03);traco(w,[(0,0,.5),(s*22,13,.5),(s*50,26,.5)],2,1,'#4a1c66');traco(w,[(0,0,.5),(s*14,-9,.5),(s*26,-22,.5)],1.6,.8,'#4a1c66');return w
@tropa
def fada():   # dragãozinho de olhos grandes, antenas e colar de flores
    pl=('#5a2480','#7434a0','#8c48b8','#b87ae0');ve=('#e8b8cc','#f4ccd8','#fbdde4','#fff2f4')
    def cara():
        h=cara_dragao(pl,ve,5,5,'#ffe85a',None)
        for s in(-1,1):
            bx(h,s,(4.2,0,1),(5.8,5,5.6),'#1c0c2c',var=0);bx(h,s,(5,.8,1.8),(6.4,4.2,4.8),'#7cf0ff',LUZ,var=0);bx(h,s,(5.4,2.8,3.6),(6.8,4.2,4.8),'#ffffff',LUZ,var=0);traco(h,[(s*2,5,2),(s*4,11,3),(s*8,15,6)],.9,.6,'#4a1c66');h.elip((s*8,15.5,6),(1.9,1.9,1.9),'#ffe08a',LUZ,var=0);traco(h,[(s*4,4,-2),(s*7,7,-7),(s*7,9,-12)],1.6,.5,'#fbe8c8')
        [h.cap((0,5,z),(0,9-abs(z)*.5,z-3),1.2,.4,'#ff7ac8') for z in(2,-1,-4)];return h
    def x(g):mat(g,(-6,10,-3),(6,18,2),'azul',1,0);ouro(g,(-6,10,-3),(6,11,2))
    def flores(n):
        for a in np.arange(0,2*pi,pi/4):c=(np.sin(a)*5,np.cos(a)*5,1);n.elip(c,(1.9,1.9,1.9),('#ff7ac8','#ffe08a')[int(round(a/(pi/4)))%2],0);n.elip((c[0],c[1],2.6),(.9,.9,.9),'#ffffff',0)
    P=dragao(dict(pl=pl,ventre=ve,W=5,H=10,L=9,Q=8,r=2,pesc=(4,3.6,4),cauda=(7,3.8,4),esp='#ff9ae0',cara=cara,asa=asa_borboleta,x=x,xpesc=flores,ponta=lambda n,z:(n.elip((0,0,z-1),(3,3,3),'#ff9ae0',LUZ),[n.cap((0,0,z),(a,b,z-7),1.3,.5,'#ffd0f0',LUZ) for a,b in((4,3),(-4,3),(0,6))])))
    faz_fera('fada',dict(P=P),None,E2,q={k:dict(v,**golpes.voo(dict(parado=78,anda=84,golpe=72)[k],dict(parado=26,anda=20,golpe=34)[k],0)) for k,v in DRG.items()})
@tropa
def ent():   # gigante de tronco: rosto entalhado, barba de musgo, ombros de raiz e copa em galhos
    CA=T('casca');FO=T('folha');P={};LU='#d8ff7a'
    def f(X,Y,Z):a=np.arctan2(X,Z);v=np.sin(a*9+np.sin(Y*.16)*1.6)*.5+.5;return np.stack([H(q) for q in CA])[np.clip((v*2.3+acaso(np.floor(X),np.floor(Y/4),np.floor(Z))*1.5).astype(int),0,3)]
    mus=pix(('#3e5a1e','#567a2a','#6e9636','#94bc4c'));fo=lambda c,r:lambda X,Y,Z:np.stack([H(q) for q in FO])[np.clip((acaso(X,Y,Z)*2.2+np.clip((Y-c[1])/r[1],-1,1)*.9+.8).astype(int),0,3)];tufo=lambda g,c,r,s=0:g.livre(np.array(c)-r,np.array(c)+r,lambda X,Y,Z:sum(((v-c[i])/r[i])**2 for i,v in enumerate((X,Y,Z)))<.80+.30*acaso(np.floor(X/3),np.floor(Y/3),np.floor(Z/3)+s),fo(c,r),var=0);P0=lambda g,c,r:g.elip(c,r,mus,modo='novo',var=0)
    g=G(110,90,90,10);g.torno((0,0),(20,26,34,44,52,56),(8,8.5,10,14,15,10),f,var=0,zx=.8)
    for s in(-1,1):   # músculos de raiz que sobem do quadril ao ombro, e a raiz grossa do ombro
        traco(g,[(s*6,20,5),(s*4,32,8),(s*9,44,10),(s*16,52,5)],3,3.6,f,var=0);traco(g,[(s*4,22,-6),(s*8,38,-9),(s*16,52,-4)],3,3.4,f,var=0);g.cap((s*8,52,0),(s*19,53,0),7,7.5,f,var=0);P0(g,(s*17,58,0),(9,4,8));[g.cap((s*(14+i*4),58,-3+i*3),(s*(17+i*5),68-i*4,-6+i*4),1.9,.6,CA[1]) for i in range(3)]
    for x,y,z,r in((15,60,7,3.4),(21,59,4,2.5),(-19,59,5,2.8)):g.cap((x,y,z),(x,y+r*1.5,z),r*.36,r*.36,'#f0e2c4');g.elip((x,y+r*1.5,z),(r,r*.85,r),'#c8382a',corta=lambda X,Y,Z,b=y+r*1.3:Y>b);[g.elip((x+a*r,y+r*2,z+c*r),(.9,.9,.9),'#fff4e0',0,'pinta') for a,c in((-.5,.5),(.5,.2),(0,-.5))]   # cogumelos
    g.livre((-20,22,-20),(20,56,20),lambda X,Y,Z:abs(Y-38-X*.55)<2.2,pix(T('azul')),0,'pinta',var=.03);g.livre((-20,22,-20),(20,56,20),lambda X,Y,Z:abs(abs(Y-38-X*.55)-2.4)<.6,OURO,METAL,'pinta',var=.03);mat(g,(-9,19,-8),(9,23,8),'couro',1,0);joia(g,0,21,8,2,'#7cf06a',LUZ);franja(g,(-8,10,6),(8,20,9),'folha',6,1);franja(g,(-8,10,-9),(8,20,-6),'folha',6,2)
    traco(g,[(-4,48,-9),(-12,62,-15),(-20,76,-16),(-30,84,-14)],4,1.6,f,var=0);traco(g,[(4,48,-9),(11,64,-15),(18,80,-17),(28,86,-12)],4,1.6,f,var=0);traco(g,[(0,50,-10),(0,70,-17),(-3,86,-18)],3.6,1.6,f,var=0)   # galhos das costas
    P['tronco']=(g,(0,20,0),None)
    k=G(110,70,70,30)
    [tufo(k,c,r,i) for i,(c,r) in enumerate((((-22,18,0),(11,6.5,10)),((21,20,2),(11,6.5,10)),((-2,26,-2),(14,8,11)),((-12,24,-9),(9,6,8)),((12,25,-9),(9,6,8))))];P['copa']=(k,(0,64,-15),'tronco')
    h=G(50,70,50,24);h.torno((0,0),(-4,4,12,18),(6.5,7.6,7.6,5.6),f,var=0)
    for s in(-1,1):
        h.cap((s*1.6,10.5,8),(s*7.4,13,5.4),2,1.6,CA[3],var=.06);bx(h,s,(1.8,6.6,6),(5.6,9.6,8.2),'#140d08',var=0);bx(h,s,(2.6,7,7),(4.8,9.2,8.8),LU,LUZ,var=0);h.cap((s*5,4,6),(s*6.6,-1,4),1.9,1.2,CA[2]);traco(h,[(s*5,14,0),(s*10,20,-2),(s*10,28,-5)],2.2,.7,CA[1]);traco(h,[(s*9,20,-2),(s*14,23,0)],1.3,.5,CA[2]);tufo(h,(s*11,28,-5),(3.6,3,3.4),s+2);tufo(h,(s*14,24,0),(2.6,2.2,2.6),s+5)
    h.cap((0,10,7),(0,3.6,11),1.9,2.2,CA[3],var=.06);h.caixa((-3.6,-.4,6),(3.6,1.6,8.4),'#140d08',var=0);h.elip((0,18,-2),(7,3.4,6),mus,var=0)
    h.livre((-7,-22,0),(7,1,10),lambda X,Y,Z:(abs(X)<6.2+Y*.16)&(abs(Z-7+Y*.06)<2-.03*abs(Y))&(Y<-.6)&(Y>-20+abs(X)*1.8+acaso(np.floor(X),4)*5),lambda X,Y,Z:mus(X,np.floor(Y/3),Z),var=0);P['cabeca']=(h,(0,54,7),'tronco')
    for s,l in((-1,'D'),(1,'E')):
        a=G(50,60,50,44);a.cap((0,1,0),(s*4,-17,0),5.6,4.4,f,var=0);P0(a,(0,3,0),(6.4,4,6.4));a.cap((s*3,-8,3),(s*9,-5,7),1.5,.5,CA[1])
        b=G(60,70,60,50);b.cap((0,1,0),(0,-16,2),4.6,6.6,f,var=0);b.cap((s*3,-4,-3),(s*6,3,-10),2,.6,CA[1]);P0(b,(s*3.4,-8,-1),(3.6,5,4.6));[traco(b,[(x,-17,2+z),(x*1.5,-23,4+z*1.4),(x*1.2,-29,7+z*1.2)],2.3,.9,CA[2]) for x,z in((-4.4,2),(-1.4,4),(1.8,4),(4.6,1))];traco(b,[(s*-5,-13,2),(s*-9,-18,5),(s*-7,-22,8)],2.1,.9,CA[2])
        P['braco'+l]=(a,(s*21,52,0),'tronco');P['ante'+l]=(b,(s*4,-17,0),'braco'+l)
        c=G(40,40,40,26);c.cap((0,2,0),(0,-9,1),6,5.2,f,var=0);d=G(50,40,50,26);d.cap((0,1,0),(0,-7,0),5,5.8,f,var=0);[traco(d,[(x*.5,-7,z*.5),(x*1.2,-9.6,z*1.2),(x*1.9,-10.4,z*1.9)],2.6,1,CA[1]) for x,z in((-4,4),(0,6.4),(4,4),(-5,-2),(5,-2),(0,-5))];P0(d,(s*3,-3,2),(3,3,4));P['perna'+l]=(c,(s*7,20,0),None);P['canela'+l]=(d,(0,-9,1),'perna'+l)
    Q=dict(parado={'bracoD':(6,0,-12),'anteD':(-26,0,4),'bracoE':(-4,0,12),'anteE':(-34,0,-4),'cabeca':(4,0,0)},
        anda={'tronco':(8,-6,0),'cabeca':(-4,4,0),'bracoD':(30,0,-12),'anteD':(-34,0,0),'bracoE':(-36,0,12),'anteE':(-30,0,0),'pernaD':(-30,0,0),'canelaD':(18,0,0),'pernaE':(24,0,0),'canelaE':(8,0,0)},
        golpe={'tronco':(16,14,0),'cabeca':(-8,-8,0),'bracoD':(-140,0,-16),'anteD':(-22,0,0),'bracoE':(-118,0,16),'anteE':(-30,0,0),'pernaD':(16,0,-3),'canelaD':(4,0,0),'pernaE':(-24,0,3),'canelaE':(12,0,0)})
    grava('ent',{k:[(P,Q[k],E2*1.0,(0,0,0))] for k in QUAIS})
@tropa
def espectro():   # alma penada: capuz vazio com caveira, garras de osso e o manto que se desfaz em luz verde
    VD=('#1f8f52','#4fe08a','#b6ffce');MA=('#14181c','#1e252a','#2a3438','#3c4a4c');pano=pix(MA)
    def cab(h):
        h.caixa((-30,-20,-30),(30,40,30),0,modo='-');caveira(h,0,6,1,2,0);[(bx(h,s,(1,5,2),(4.4,9,5.6),'#06100b',var=0),bx(h,s,(1.8,6,3),(3.6,8,6.2),'#1fe070',LUZ,var=0)) for s in(-1,1)]
        h.livre((-9,-4,-10),(9,18,9),lambda X,Y,Z:((X/8.4)**2+((Y-6)/10.5)**2+((Z+1)/9)**2<1)&~(((X/5.6)**2+((Y-5)/8)**2<1)&(Z>-3)),pano,0,'novo',var=.03)
        h.caixa((-5,-2,-4),(5,13,-2),'#07110c',0,'novo',var=0);pr=(0,14,-4)
        for t in np.linspace(.1,1,9):p=(2*np.sin(t*4),15-t*9,-4-t*15);h.cap(pr,p,4.4*(1-t*.8),4.2*(1-t*.8),pano,modo='novo',var=.03);pr=p
        [bx(h,s,(5.4,-2+i*3,5-abs(i-2)*.6),(7.4,1+i*3,7.4-abs(i-2)*.6),MA[3]) for s in(-1,1) for i in range(5)]
    F=dict(w=5,d=3,q=20,h=14,b=2,la=11,lf=11,lm=3,t=7,p=2,cz=0)
    o=A(f=F,pele='osso',ro='preto',ro2='preto',flutua=1,mg='preto',an='osso',mo='pele',tipo='punho',semxale=1,c=dict(sem=1,w=5,h=10,x=cab),
        q=dict(parado={'bracoD':(-58,0,-24),'anteD':(-34,0,10),'bracoE':(-40,0,30),'anteE':(-52,0,-8)},anda={'tronco':(26,0,0),'cabeca':(-22,0,0),'bracoD':(-88,0,-16),'anteD':(-14,0,0),'bracoE':(-76,0,22),'anteE':(-26,0,0)}))
    P=pessoa(o);g=P['tronco'][0];g.caixa((-30,-14,-30),(30,18,30),0,modo='-')
    c=G(70,90,70,54)
    for i,a in enumerate(np.arange(0,2*pi,pi/9)):   # tiras: escuras em cima, verdes acesas na ponta
        L=24+acaso(i,7)*17;pr=None
        for t in np.linspace(0,1,15):
            r=5.4+5*np.sin(t*2.3);p=(np.sin(a+t*.8)*r,-L*t,np.cos(a+t*.8)*r*.8-7*t*t)
            pr and c.cap(pr,p,2.5*(1-t*.75),2.5*(1-t*.8),(pix(T('azul')) if i%4==0 else pano) if t<.58 else VD[0] if t<.72 else VD[1] if t<.88 else VD[2],LUZ if t>=.58 else 0,modo='novo',var=0);pr=p
    c.elip((0,-7,0),(4,7,3.4),lambda X,Y,Z:mist(VD[0],VD[1],acaso(X,Y,Z)),LUZ,'novo',var=0);P['cauda']=(c,(0,20,0),'tronco')
    z=F['d'];[traco(g,[(s*1,y,z+1),(s*5,y-1,z+1.6),(s*6.4,y-1.6,z-2)],1,.8,OSSO[2]) for s in(-1,1) for y in(21.5,25,28.5)];g.cap((0,20,z+1),(0,31,z+1),1,1,OSSO[1]);g.elip((0,25,z),(2.6,3.2,2),VD[1],LUZ,var=0)
    for s,b in lados(P,'ante'):
        [b.livre((-4,-9-L,q),(4,-1,q+2),lambda X,Y,Z:abs(X)<3.6+Y*.08,pano,var=0) for q,L in((-5,9),(-3,5))];y=np.argwhere(b.f)[:,1].min()-b.o[1] if 0 else -11
        [b.cap((x,y,1),(x*1.8,y-5,3),1,.8,OSSO[2]) for x in(-2,0,2)];[b.cap((x*1.8,y-5,3),(x*1.5,y-11,7),.8,.35,VD[1],LUZ,var=0) for x in(-2,0,2)]
    for s,a in lados(P):franja(a,(-5,-9,-5),(5,3,5),MA,6,s+2)
    capona(P,F,'preto',L=20,larg=6,rasga=12,barra=0);k=G(60,60,40,20)   # corrente quebrada com um cadeado, no peito
    for i in range(7):t=i/6;k.elip((-7+14*t,8-10*np.sin(t*pi)*.5-t*3,5+np.sin(t*pi)*1.5),(1.5,1.2,1.2),T('ferro')[2+i%2],METAL)
    ouro(k,(-2,-3,5),(2,2,8));k.caixa((-.6,-1.6,7.6),(.6,.6,8.6),'#0c140f',var=0);P['corrente']=(k,(0,25,0),'tronco')
    K,ex=golpes.tudo(P,o)
    for n,v in K.items():v['cauda']=(30,0,0) if n=='anda' else (16,0,0) if n in('golpe','fim') else (4,0,0);v['capona']=(24,0,0) if n=='anda' else (10,0,0)
    E=E2*1.0;salva('espectro',{k:[(P,v,E,(0,20*E,0))] for k,v in K.items()},ex)
def livro_sol(fr='azul'):   # livro aberto sobre a mão, com o sol aceso
    g=G(40,30,30,8);mat(g,(-8,-1,-1),(8,1,8),fr,1,0);[g.caixa((s*.6 if s>0 else -7.4,1,0),(7.4 if s>0 else -.6,2.6,7.4),'#f4ead0',var=.03) for s in(-1,1)];[g.caixa((x,2.6,z),(x+4,3.1,z+.9),'#a08a60',0,var=0) for x in(-6.4,2.2) for z in(1,3,5)];ouro(g,(-8,-1,-1),(-7,1,8));ouro(g,(7,-1,-1),(8,1,8))
    g.elip((0,9,3.5),(2.6,2.6,2.6),'#fff3b0',LUZ,var=0);[g.caixa((np.cos(a)*5-.6,9+np.sin(a)*5-.6,3),(np.cos(a)*5+.6,9+np.sin(a)*5+.6,4),'#ffd85a',LUZ,var=0) for a in np.arange(0,2*pi,pi/4)];return g
@tropa
def clerigo():   # mitra alta, estola dourada e livro aberto na mão
    def mitra(h):
        mat(h,(-6,8,-6),(6,11,6),'ouro',2,0)
        for y in range(11,23):l=6-max(0,y-15)*.72;h.caixa((-l,y,-4.6),(l,y+1,-1),pix(T('branco')),var=.03);h.caixa((-l,y,1),(l,y+1,4.6),pix(T('branco')),var=.03)
        h.caixa((-1,11,4),(1,21,5.6),OURO,METAL);h.caixa((-3.4,15,4),(3.4,17,5.6),OURO,METAL);joia(h,0,16,6,1,'#67ccff',LUZ);joia(h,0,9.4,6,1,RUB);[h.caixa((x-1,-6,-7),(x+1,9,-6),pix(T('azul')),var=.03) for x in(-3,3)]
    def peito(g,F,Y):
        z=F['d']+1
        for s in(-1,1):mx(g,s,(1.6,3,z),(4.6,Y(12),z+1.6),'azul',1,0);[bx(g,s,(1.6,y,z+1),(4.6,y+1,z+2),OURO,METAL) for y in(4,9,14)];bx(g,s,(1.6,2,z),(4.6,3.4,z+2),OURO,METAL)
        joia(g,0,int(Y(9)),z+1,2,'#ffe27a',LUZ)
    o=A(pele='palida',f=dict(FIS['humano'],w=6,q=17),ro='creme',ro2='azul',manto='azul',cinto=('ouro','rubi'),mg='creme',an='creme',boca_manga=1,mo='pele',D='cajado_sol',E='estrela_mao',tipo='magia',semxale=1,x=peito,c=HF_(cab=('branco','curto'),barba=('branco','longa',8),olho='#6b8fb0',sobc='#ffffff',rugas=1,x=mitra))
    def fim(P,F):troca(P,'armaE',livro_sol());[placas(a,s,3,'creme',2,2,'#ffe27a',LUZ) for s,a in lados(P)];capona(P,F,'azul',larg=4)
    pronto('clerigo',o,1.02,fim)
@tropa
def anciao():   # minotauro velho: chifres com argolas e pele de carneiro nos ombros
    def cab(h):
        for s in(-1,1):traco(h,[(s*6,9,0),(s*12,11,-2),(s*16,17,-1),(s*15,25,1)],3,.8,OSSO[2]);[h.cap((s*a,b,c),(s*(a+1.2),b+.6,c),r,r,OUROC,METAL) for a,b,c,r in((9.4,10,-1.4,3.1),(14.4,14,-1.6,2.6))];traco(h,[(s*16,17,-1),(s*17,11,0)],.6,.5,OUROC,METAL);joia(h,s*17,9.6,1,1,'#67ccff',LUZ)
        mat(h,(-6,8,-5),(6,10,6),'ouro',2,0);joia(h,0,9,6,1,'#ffe27a',LUZ)
    def peito(g,F,Y):
        z=F['d'];[g.cap((np.sin(a)*(F['w']-1),Y(12)-np.cos(a)*5,z+1.5),(np.sin(a)*(F['w']-1)+.1,Y(12)-np.cos(a)*5-2.4,z+2),1.3,.7,(OSSO[2],'#2c7fe0',OUROC)[i%3]) for i,a in enumerate(np.linspace(-1.3,1.3,7))]
    c=dict(MINOS['anciao']['c']);b=c.get('x');o=muda(MINOS['anciao'],chifre=None,x=peito,c=dict(chifre=[],x=mais(b,cab)))
    def fim(P,F):[franja(a,(-6,-4,-6),(6,5,6),'creme',5,s+2) for s,a in lados(P)];capona(P,F,'azul',larg=5,pelo='creme')
    pronto('anciao',o,MINOS['anciao'].get('grande',1),fim)
@tropa
def trabuco():   # máquina de cerco com proa de leão, chapas de aço e pedra em chamas
    def t():
        B=gente2.trabuco2();g=B['tronco'][0]
        mat(g,(-9,8,24),(9,20,27),'aco',1,0);ouro(g,(-9,19,24),(9,20.6,28));leao3(g,0,14,27,1.5);[g.cap((s*9,10,25),(s*12,8,35),1.8,.5,ACOC,METAL) for s in(-1,1)]
        for s in(-1,1):
            mx(g,s,(12,8,-14),(14,20,14),'azul',1,0);[bx(g,s,(12,y,-14),(14.6,y+1.6,14),OURO,METAL) for y in(7.4,19)];[bx(g,s,(12,8,z),(14.6,20,z+1.6),OURO,METAL) for z in(-14,12.4)];[bx(g,s,(14,12-abs(a)*.5,a*2-1),(15.2,16-abs(a)*.7,a*2+1),OUROC,METAL) for a in range(-2,3)]
            bandeira(g,s*10,34,-4,18);[bx(g,s,(7.6,y,-2.4),(12.6,y+2,2.4),T('aco')[2],METAL) for y in(18,26)]
        b=B['alav'][0];b.elip((0,7,-42),(5.4,5.4,5.4),lambda X,Y,Z:mist('#4a3a34','#7a6658',acaso(X//2,Y//2,Z//2)),0);chama(b,(0,8,-42),5,11);[ouro(b,(-2.6,-2.6,z),(2.6,2.6,z+1.4)) for z in(-22,-10,0)]
        for k in range(4):r=B['roda%d'%k][0];[r.caixa((-3,np.sin(a)*6.6-1,np.cos(a)*6.6-1),(3,np.sin(a)*6.6+1,np.cos(a)*6.6+1),T('aco')[2],METAL) for a in np.arange(0,2*pi,pi/4)]
        return B
    gente2.faz('trabuco',trb=t)
@tropa
def giro():   # focinho de tubarão de latão, canhões e rotor mais curto, para a máquina ficar maior
    import r_anoes as an
    P=an.giro();g=P['tronco'][0];DT='#f6f0e0'
    g.livre((-9,-9,14),(9,9,27),lambda X,Y,Z:(Y<-1.4)&(Y>-4.6),'#3a1014',0,'pinta',var=0);[g.caixa((x,(-3 if k%2 else -4.6),z0),(x+1,(-1.4 if k%2 else -3),z0+1),DT,0,'pinta',var=0) for k,x in enumerate(range(-7,7)) for z0 in range(14,26)]
    for s in(-1,1):
        bx(g,s,(6.4,1,15),(8,5,19),'#fff6d0',LUZ,var=0);bx(g,s,(7,1.6,16.6),(8.4,4,18),'#140e0c',var=0);mx(g,s,(7,-3,-9),(18,-1,1),'azul',1,0);bx(g,s,(7,-3,1),(18,-1,2.6),OURO,METAL);[tubo(g,-8,8,1.8,-4.6,'latao',x=s*a) for a in(12,16)];[g.cap((s*a,-4.6,8),(s*a,-4.6,11),1.5,.5,'#e03a24') for a in(12,16)]
    ouro(g,(-1,8,8),(1,10,20));g.cap((0,8,18),(0,13,13),1.5,.5,OUROC,METAL)
    h=G(110,12,110,6);[h.livre((-36,-1,-36),(36,1,36),lambda X,Y,Z,a=a:(abs(X*np.cos(a)+Z*np.sin(a))<3.4)&(np.hypot(X,Z)<35)&(Y<1),lambda X,Y,Z:np.where((np.hypot(X,Z)>28)[...,None],pix(T('azul'))(X,Y,Z),np.where((abs(np.hypot(X,Z)-26)<1.6)[...,None],H(OURO),pix(T('ferro'))(X,Y,Z))),var=.03) for a in(.4,.4+pi/2)];ouro(h,(-4,-1,-4),(4,4,4));P['helice']=(h,*P['helice'][1:])
    S={'pernaD':(-80,0,-8),'pernaE':(-80,0,8),'bracoD':(-50,0,-4),'bracoE':(-50,0,4),'anteD':(-20,0,0),'anteE':(-20,0,0)};an.maquina('giro',P,dict(parado={},anda={'tronco':(10,0,0),'helice':(0,40,0)},golpe={'tronco':(16,0,0),'helice':(0,70,0)}),E2*1.06,pessoa(an.PILOTO),-4,S,E2*1.0,-2)
@tropa
def javali():   # javali blindado, com chapa na testa, e o goblin de elmo de chifres
    import r_goblins as go
    def cara():
        h=go.JAV['cara']();mat(h,(-5.6,4,-2),(5.6,8.6,5),'ferro',1,0);h.caixa((-2.4,0,4),(2.4,5,11.4),pix(T('ferro')),METAL,var=.04);[g_ for g_ in(h.cap((0,7,4),(0,13,9),1.8,.5,OSSO[2]),)];[traco(h,[(s*4,-2,8),(s*9,-1,11),(s*11,6,14)],2.2,.7,OSSO[3]) for s in(-1,1)];[bx(h,s,(4.6,1.6,2.4),(5.8,3.6,4.6),'#ff5a24',LUZ,var=0) for s in(-1,1)];rebites(h,[(x,6,5) for x in(-4,3)]);return h
    def x(g):
        for s in(-1,1):mx(g,s,(6,9,4),(9,19,12),'ferro',1,0);mx(g,s,(6,9,-13),(9,18,-7),'ferro',2,0);[g.cap((s*9,16,z),(s*13,18,z),1.6,.5,OSSO[2]) for z in(6,10,-10)];[bx(g,s,(8.4,10,z),(9.6,11.4,z+1.4),OUROC,METAL) for z in(5,9,-12)]
        [g.cap((0,23,z),(0,29,z-3),1.6,.5,OSSO[2]) for z in(8,12)]
    def elmo(h):[traco(h,[(s*5,9,0),(s*10,11,0),(s*12,17,1)],2,.6,OSSO[2]) for s in(-1,1)];ouro(h,(-1,8,5),(1,13,7))
    cv=go.GPIL;cv=dict(cv,c=dict(cv['c'],x=mais(cv['c'].get('x'),elmo)));J=dict(go.JAV,x=mais(go.JAV['x'],x),cara=cara);faz_fera('javali',J,cv,E2*1.14,E2*1.02,23)
if __name__=='__main__':roda()
