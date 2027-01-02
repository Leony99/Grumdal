# Heróis dos Humanos
from herois import *
HF=lambda **k:dict(dict(w=5,h=10,d=5,ye=5,nariz=[(2,3,6,2)],sob=2,orelha=(1,0,3)),**k)
def montante():   # espada de duas mãos: lâmina larga com veio aceso e guarda de leão alado
    g=G(60,150,30,24);f=lambda X,Y,Z:np.where((X>0)[...,None],H('#eaf0f6'),H('#a9b7c6'))
    L=lambda Y:np.where(Y<20,5.,np.where(Y<46,4.2,4.2-(Y-46)*.5))
    g.livre((-8,10,-1),(8,55,1),lambda X,Y,Z:abs(X)<L(Y),f,0,var=.02);g.livre((-8,10,-2),(8,44,2),lambda X,Y,Z:abs(X)<2,T('aco')[1],0,var=.03)
    g.livre((-8,13,-2),(8,42,2),lambda X,Y,Z:(abs(X)<1),luz2('#3aa0f0','#c8f0ff'),LUZ,'pinta',var=0);[ouro(g,(-3,y,-2),(3,y+2,2)) for y in(21,42)]
    for s in(-1,1):[bx(g,s,(2+i*2,7+i*1.1,-1.6),(4.2+i*2,10.6+i*1.9,1.6),(OURO,OUROC)[i%2],0) for i in range(4)]
    ouro(g,(-4,5,-3),(4,11,3));[joia(g,0,8,z,1,'#7cd4ff',LUZ) for z in(3,-4)]
    g.caixa((-1,-12,-1),(1,5,1),lambda X,Y,Z:np.where((np.floor(Y/2)%2<1)[...,None],H('#2a4a9a'),H('#1c2f66')),var=.04);ouro(g,(-2,-14,-2),(2,-11,2));g.elip((0,-14.5,0),(2.5,2.5,2.5),OUROC,0);return golpes.vira(g)
@heroi
def marechal():   # guerreiro de espada de duas mãos: cabeça descoberta, sem barba, cabelo branco até o ombro
    def peito(g,F,Y):
        z=F['d'];leao3(g,0,int(Y(9)),z+2,1.0);[g.cap((s*(F['w']-1),Y(13),z+1),(s*2.5,Y(7),z+2),1.1,1.1,OUROC,METAL) for s in(-1,1)]
    F=dict(w=7,d=5,q=21,h=17,b=3,la=10,lf=9,lm=4,t=9,p=3,cz=0)
    o=A(f=F,pele='corada',tr='malha',pe='aco',pe2='acoesc',cinto=('couro','rubi'),sa=('azul',6,1),tanga=('azul',9,None),mg='marinho',an='aco',mo='couro',ca='calca',bo='aco',x=peito,D='espada_g',tipo='lamina',golpe='machado',semxale=1,c=HF(cab=('branco','longo',9),olho='#4a90d8',cic=-1,nariz=[(4,3,5,1),(2,3,6,2)]))
    P=pessoa(o);P['armaD']=(montante(),*P['armaD'][1:]);capona(P,F,'azul',larg=6,pelo='pelob')
    for s,l in((-1,'D'),(1,'E')):placas(P['braco'+l][0],s,3,'aco',3,2,None);leao3(P['braco'+l][0],s*2,2,5,.9)
    fecha('marechal',P,o,1.16,rest=dict(D=dict(m=(-.72,-.5,.66),a=(4,-66,42),fora=26),E=dict(v=-8,fora=16)))
def chapeu_maga(h):   # aba larga e cone alto, quebrado para trás
    f=pix(T('marinho'));h.livre((-16,8,-16),(16,13,16),lambda X,Y,Z:(np.hypot(X,Z*1.05)<14)&(abs(Y-9.6-np.hypot(X,Z)**2*.008+(abs(Z)>9)*.6)<1),f,var=.03);h.livre((-16,8,-16),(16,13,16),lambda X,Y,Z:np.hypot(X,Z*1.05)>12.7,OURO,METAL,'pinta',var=.03)
    pr=None
    for t in np.linspace(0,1,26):
        y=10+24*t-9*max(0,t-.6)**1.2*2.2;z=-1-13*t**2.1;r=7.4*(1-t)**.85+.5;pr and h.cap(pr[0],(0,y,z),pr[1],r,f,var=.03,corta=lambda X,Y,Z:Y>10);pr=((0,y,z),r)
    h.elip(pr[0],(2,2,2),OUROC,METAL);h.livre((-9,10,-10),(9,13.4,10),lambda X,Y,Z:np.hypot(X,Z+1)>5.5,pix(T('azul')),0,'pinta',var=0);ouro(h,(-2,10,6),(2,14,8));joia(h,0,12,7.5,1,'#67ccff')
    for x,y,z in((-4,17,4),(3,20,3)):h.livre((x-1.2,y-1,z-4),(x+1.2,y+1,z+5),lambda X,Y,Z:True|(X>0),'#ffe89a',LUZ,'pinta',var=0)
def cajado_astral():
    g=G(60,150,40,44);haste(g,-18,34,'madeira',1);[ouro(g,(-2,y,-2),(2,y+1,2)) for y in(-17,-6,6,20,32)];g.livre((-13,32,-1),(13,58,1),lambda X,Y,Z:(np.hypot(X,Y-44)<11)&(np.hypot(X,Y-47)>8.6),OUROC,METAL);[traco(g,[(s*3,33,0),(s*8,30,0),(s*9,26,0)],1.2,.5,OURO,METAL) for s in(-1,1)]
    g.livre((-6,36,-6),(6,60,6),lambda X,Y,Z:abs(X)+abs(Z)+abs(Y-47)*.45<4.4,luz2('#3a9ae0','#c0f0ff'),CRISTAL,var=0);g.caixa((-1,42,-5),(1,52,5),'#c8f4ff',LUZ,'pinta',var=0);return g
def livro():   # grimório aberto que flutua sobre a mão
    g=G(40,40,40,10)
    for s in(-1,1):
        for i in range(9):x=i+.0;y=3+x*.42;X=sorted((s*x,s*(x+1)));g.caixa((X[0],y-1,-5),(X[1],y,6),pix(T('azul')),var=0);g.caixa((X[0],y,-4),(X[1],y+1.6,5),'#f4ecd4' if i<8 else '#d8c8a0',var=.03);i in(2,3,4,5,6) and [g.caixa((X[0],y+1,z),(X[1],y+1.7,z+1),'#7cd4ff',LUZ,'pinta',var=0) for z in(-2,0,2)]
        X=sorted((s*8,s*9.4));ouro(g,(X[0],5.6,-5),(X[1],7,-3.4));ouro(g,(X[0],5.6,4.4),(X[1],7,6))
    [g.caixa((x,y,z),(x+1.4,y+1.4,z+1.4),'#bff0ff',LUZ,var=0) for x,y,z in((-3,10,0),(2,13,1),(-1,16,-1))];return g
@heroi
def arquimaga():
    def enfeite(g,F,Y):
        z=F['d'];joia(g,0,int(Y(10.5)),z+1,2,'#67ccff',LUZ);[g.cap((s*F['w'],Y(13.5),z+.5),(0,Y(10),z+.8),.9,.9,OUROC,METAL) for s in(-1,1)]
        for x,y in((-6,3),(5,5),(-5,9),(6,11),(-7,7)):g.caixa((x,y,z+2),(x+1,y+1,z+5),'#ffe89a',LUZ,'pinta',var=0)
    F=dict(w=5,d=3,q=19,h=14,b=2,la=9,lf=8,lm=3,t=8,p=2,cz=0)
    o=A(f=F,pele='clara',ro='marinho',ro2='azul',x=enfeite,cinto=('ouro','esm'),tanga=('creme',10,None),tw=2,mg='azul',an='marinho',boca_manga=1,mo='pele',D='cajado_runa',E='runas_mao',tipo='magia',semxale=1,c=HF(cab=('louro','longo',17),olho='#38a0e8',nariz=[(2,3,5,1)],sob=1,boca='labio',bochecha='#e58a74',orelha=None,x=chapeu_maga))
    P=pessoa(o);P['armaD']=(cajado_astral(),*P['armaD'][1:]);P['armaE']=(livro(),*P['armaE'][1:]);h=F['q']+F['h'];capona(P,F,'azul',L=h-6,larg=4,w0=6)
    for s,l in((-1,'D'),(1,'E')):placas(P['braco'+l][0],s,2,'marinho',2,2,'#67ccff',LUZ);b=P['ante'+l][0];ouro(b,(-4,-10,-4),(4,-9,5));mat(b,(-4,-9,-4),(4,-4,5),'azul',1,0);mat(b,(-3,-10.5,-3),(3,-9.5,4),'marinho',1,0)
    g=aureola(P,h+4,-F['d']-7,20,AZL,0,L=0,aro=OURO);[(g.elip((np.sin(a)*20,np.cos(a)*20,0),(3.6,3.6,1.6),OURO,METAL),runa(g,'TYXSNVOT'[i],round(np.sin(a)*20),round(np.cos(a)*20)+2,2.4,'#bff0ff',LUZ)) for i,a in enumerate(np.arange(8)*pi/4)]
    fecha('arquimaga',P,o,1.14)
def martelo_sol():
    g=G(60,120,60,40);haste(g,-16,22,'ferro',1);[ouro(g,(-2,y,-2),(2,y+2,2)) for y in(-16,-4,8,20)];mat(g,(-13,22,-7),(13,36,7),'branco',1,0);[ouro(g,(x,21,-8),(x+3,37,8)) for x in(-14,-1.5,11)];[g.cap((s*14,29,0),(s*20,29,0),5,2,OURO,METAL) for s in(-1,1)];[g.livre((-8,20,z),(8,38,z+1.5),lambda X,Y,Z:np.hypot(X,Y-29)<4.6,SOLL,LUZ,var=0) for z in(-9,7.5)]
    g.cap((0,37,0),(0,43,0),2.4,.5,OUROC,METAL);return g
def escudo_sol():
    g=G(50,70,24,34);f=pix(T('branco'));m=lambda X,Y,e=0:(abs(X)<9-e)&(Y<11-e+.0)&(Y>-18+e+np.clip(abs(X)*1.3-3,0,20));g.livre((-12,-20,-1),(12,18,2),lambda X,Y,Z:m(X,Y)&(Z<1.5-abs(X)*.06),f,var=.04);g.livre((-12,-20,-1),(12,18,2.9),lambda X,Y,Z:m(X,Y)&~m(X,Y,1.8),OURO,METAL,var=.03)
    for a in np.arange(12)*pi/6:g.cap((np.sin(a)*4,np.cos(a)*4+1,1.6),(np.sin(a)*(9 if int(round(a/(pi/6)))%2==0 else 7),np.cos(a)*(11 if int(round(a/(pi/6)))%2==0 else 7)+1,1.6),1.2,.5,OUROC,METAL)
    g.elip((0,1,2),(4.2,4.2,2.2),OUROC,METAL);g.elip((0,1,3),(2.2,2.2,2),SOLL,LUZ,var=0);return g
@heroi
def paladino():
    def elmo(h):
        mat(h,(-6,0,-6),(6,13,6),'ouro',1,0);mat(h,(-5,13,-5),(5,15,5),'ouro',2,0);h.caixa((-7,7,-7),(7,8.9,7),'#fafaf6',0);h.caixa((-4,4.6,5),(4,6.4,6.4),SOLL,LUZ,var=0);h.caixa((-.9,.5,5),(.9,6,6.4),SOLL,LUZ,var=0);h.caixa((-1,7,6),(1,16,8),OUROC,METAL)
        for a in np.linspace(-1.25,1.25,7):h.cap((np.sin(a)*6,10+np.cos(a)*4,-1),(np.sin(a)*15,10+np.cos(a)*15,-3),1.5,.5,OUROC,METAL)
        f=fio('louro');[h.caixa((-r,y0,1),(r,y1,8-.3*(r<4)),f,modo='novo',var=0) for r,y0,y1 in((5,-5,1),(4,-10,-5),(2,-14,-10))];ouro(h,(-3,-9,6),(3,-7.6,8.6))
    def peito(g,F,Y):
        z=F['d'];y=int(Y(9.5))
        for a in np.arange(12)*pi/6:g.cap((np.sin(a)*3,y+np.cos(a)*3,z+1.5),(np.sin(a)*7.4,y+np.cos(a)*7.4,z+1.5),1.1,.5,'#fafaf6')
        g.elip((0,y,z+1.6),(3.6,3.6,2),OUROC,METAL);g.elip((0,y,z+2.6),(1.7,1.7,1.9),SOLL,LUZ,var=0)
    F=dict(w=9,d=6,q=18,h=19,b=4,la=11,lf=9,lm=5,t=7,p=4,cz=0)
    o=A(f=F,pele='clara',tr='malha',pe='ouro',pe2='branco',cinto=('couro','rubi'),sa=('branco',6,1),tanga=('azul',9,None),tw=4,mg='malha',an='ouro',mo='couro',ca='branco',bo='aco',x=peito,D='martelo',E='escudo_o',tipo='lamina',semxale=1,c=dict(sem=1,x=elmo))
    P=pessoa(o);P['armaD']=(golpes.vira(martelo_sol()),*P['armaD'][1:]);P['armaE']=(escudo_sol(),*P['armaE'][1:]);capona(P,F,'azul',larg=4)
    for s,l in((-1,'D'),(1,'E')):placas(P['braco'+l][0],s,4,'ouro',3,3,SOLL,LUZ,friso='branco',alt=1)
    aureola(P,F['q']+F['h']+7,-F['d']-4,16,SOLL,16,L=10)
    fecha('paladino',P,o,1.14)
if __name__=='__main__':roda_()
