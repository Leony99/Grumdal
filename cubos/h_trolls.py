# Heróis dos Trolls
from herois import *
FUR=luz2('#ff3a1a','#ffb060');PNA=PNS+('#2b62cf',)
def pena(g,a,b,r,c,ponta='#f4ecd8'):traco(g,[a,tuple((np.array(a)+np.array(b))/2),b],r,r*.6,c,var=.06);d=(np.array(b)-np.array(a))/np.linalg.norm(np.array(b)-np.array(a));g.cap(b,tuple(np.array(b)+d*2.4),r*.7,.4,ponta)
def machado_osso():
    g=G(80,110,30,26);haste(g,-16,26,'madeira',1,(-12,-4,4));mat(g,(-2,14,-2),(3,25,2),'couro',1,0);f=pix(T('pedra'))
    g.livre((-20,4,-1.4),(0,36,1.4),lambda X,Y,Z:(-X<17-((Y-20)/15)**2*4)&(abs(Y-20)<2.4+np.clip(-X,0,20)**1.25*.33),f,var=.03);g.livre((-20,4,-1.4),(0,36,1.4),lambda X,Y,Z:-X>14.4-((Y-20)/15)**2*4,'#eef2f4',0,'pinta',var=.04);[g.cap((3,y,0),(10,y+2,0),1.8,.5,OSSO[2]) for y in(17,22)];g.livre((-12,19,-1.6),(-3,21,1.6),lambda X,Y,Z:True|(X>0),RUB,0,'pinta',var=.05);[g.caixa((x,1+i*2,-.5),(x+1,12,.5),c) for i,(x,c) in enumerate(((2,'#ffc21a'),(3,RUB)))];return golpes.vira(g)
@heroi
def rubro():   # fúria magra e corcunda: braços que quase tocam o chão, moicano até as costas e pintura acesa
    def cab(h):
        f=fio('vermelho');h.livre((-2,9,-26),(2,34,6),lambda X,Y,Z:(abs(X)<1.9)&(Y<12+18*np.sin(np.clip((Z+26)/32,0,1)*2.5)**.7+acaso(np.floor(Z/2),2)*4)&((Z>-6)|(Y>10+(Z+6)*.9*-.2-(-Z-6)*.5)),f,var=0);h.livre((-2,9,-26),(2,40,6),lambda X,Y,Z:Y>9+18*np.sin(np.clip((Z+26)/32,0,1)*2.5)**.7+acaso(np.floor(Z/2),2)*4,'#ff9a4a',0,'pinta',var=.05)
        for s in(-1,1):bx(h,s,(1,1,4),(2,5,5.2),'#e8e0c8',modo='pinta',var=0);bx(h,s,(3,0,4),(4,4,5.2),'#e8e0c8',modo='pinta',var=0)
    def corpo_(g,F,Y):
        d=F['d']+1;y1=F['q']+F['h'];[bx(g,s,(a,Y(b),d-2),(c,Y(e),d+1.4),FUR,LUZ,modo='pinta',var=0) for s in(-1,1) for a,b,c,e in((2,11,6,12),(5,8,6,11),(2,7,5,8),(1,4,4,4.9))];[g.cap((0,y,-d+1),(0,y+3,-d-5),2,.5,OSSO[2]) for y in range(F['q']+3,y1,4)]
    F=dict(w=7,d=5,q=17,h=17,b=3,la=14,lf=13,lm=5,t=8,p=3,cz=7,cv=26)
    o=A(f=F,pele='trollr',forte=1,x=corpo_,colar=1,cinto=('couro','caveira'),sa=('trapo',7),tanga=('azul',11,None),tw=4,munheca='couro',garra=OSSO[1],om='pelo',D='machado_t',E='machado_t',tipo='duas',semxale=1,**SAP,c=tf(w=5,to='brilho',olho='#ff5a2a',pr=1.5,pra=.7,cic=1,sob=4,sobc='#8a1c10',orelha=(13,.25,4),boca='dentes',brinco=-1,x=cab))
    P=pessoa(o);P['armaD']=(machado_osso(),*P['armaD'][1:]);P['armaE']=(machado_osso(),*P['armaE'][1:])
    for s,l in((-1,'D'),(1,'E')):[traco(P['braco'+l][0],[(s*x,3,z),(s*(x+2),10-i*2,z-2)],1.7,.5,OSSO[2]) for i,(x,z) in enumerate(((0,-1),(4,1)))];b=P['ante'+l][0];[b.caixa((-4,y,-4),(4,y+1,4),FUR,LUZ,'pinta',var=0) for y in(-11,-12.9)]
    fecha('rubro',P,o,1.2,rest=dict(D=dict(m=(-2.0,-.55,.45),a=(28,-50,42),fora=34),E=dict(m=(2.0,-.55,.45),a=(28,50,-42),fora=34)))
NAJA=('#241a34','#33264a','#43345e','#5a4878');VEN=luz2('#4ae070','#e0ffd0')
def cabeca_naja(g,x,y,z,k=1.,capuz=1):   # naja de frente: capuz aberto, olhos acesos, presas e língua
    f=pix(NAJA)
    if capuz:
        zc=lambda X:z-3+((X-x)/(11*k))**2*4;m=lambda X,Y,e=0:((X-x)/(11*k-e))**2+((Y-y+7*k)/(14*k-e))**2<1
        g.livre((x-12*k,y-22*k,z-6),(x+12*k,y+8*k,z+4),lambda X,Y,Z:m(X,Y)&(abs(Z-zc(X))<1.5),f,var=.03);g.livre((x-12*k,y-22*k,z-6),(x+12*k,y+8*k,z+4),lambda X,Y,Z:m(X,Y)&~m(X,Y,1.7),OURO,METAL,'pinta',var=.03)
        g.livre((x-3.4*k,y-22*k,z-4),(x+3.4*k,y,z+4),lambda X,Y,Z:Z>zc(X),lambda X,Y,Z:np.where((np.floor(Y/2)%2<1)[...,None],H('#f0dca0'),H('#d8b868')),0,'pinta',var=.03)
        for s in(-1,1):g.livre((x-11*k,y-14*k,z-5),(x+11*k,y,z+4),lambda X,Y,Z:(np.hypot(X-x-s*6.4*k,Y-y+6*k)<2.9*k)&(Z>zc(X)),OUROC,METAL,'pinta',var=.03);g.livre((x-11*k,y-14*k,z-5),(x+11*k,y,z+4),lambda X,Y,Z:(np.hypot(X-x-s*6.4*k,Y-y+6*k)<1.5*k)&(Z>zc(X)),VEN,LUZ,'pinta',var=0)
    g.caixa((x-4*k,y-2*k,z-3),(x+4*k,y+4*k,z+8*k),f,var=.03);g.caixa((x-3*k,y+3*k,z-3),(x+3*k,y+5.4*k,z+5*k),f,var=.03);g.caixa((x-3.4*k,y-4*k,z-2),(x+3.4*k,y-2*k,z+6*k),'#e8cc88',var=.04);g.caixa((x-3*k,y-2.4*k,z+1),(x+3*k,y-1.4*k,z+8.4*k),'#a82438',var=0)
    for s in(-1,1):X=sorted((x+s*2*k,x+s*4.6*k));g.caixa((X[0],y+1*k,z+4*k),(X[1],y+3*k,z+7*k),VEN,LUZ,var=0);g.cap((x+s*2.2*k,y-1.6*k,z+7.4*k),(x+s*2.2*k,y-5*k,z+7.4*k),.9*k,.4,'#f8f4e8')
def cajado_naja():
    g=G(60,160,40,54);haste(g,-26,34,'madeira',1);pr=None
    for t in np.arange(0,1.001,.02):a=t*15;p=(np.sin(a)*3.2,-10+44*t,np.cos(a)*3.2);pr and g.cap(pr,p,1.5,1.5,OURO,METAL,var=.05);pr=p
    for s in(-1,1):traco(g,[(s*2,34,0),(s*8,39,0),(s*9,47,0),(s*4,53,0)],1.9,1.1,OURO,METAL)
    g.elip((0,44,0),(4.6,4.6,4.6),VEN,LUZ,var=0);ouro(g,(-3,32,-3),(3,35,3));ouro(g,(-2,-26,-2),(2,-24,2));return g
@heroi
def mascarado():   # Zeh'lani, encantadora de serpentes: alta e fina, com uma naja gigante que se ergue atrás dela
    def cab(h):
        f=fio('branco')
        for s in(-1,1):
            for x,z,L in((5,3,17),(6,-1,22),(5,-5,24)):
                traco(h,[(s*(x-2),11,z),(s*(x+1),6,z),(s*(x+2),-L*.5,z),(s*(x+2.6),-L,z+1)],1.7,1.2,f);h.elip((s*(x+2),-L*.5,z),(2.2,1.2,2.2),OUROC,METAL);h.elip((s*(x+2.5),-L+2,z+1),(1.9,1.2,1.9),OUROC,METAL)
        h.caixa((-5,10,-6),(5,13,5),f,var=0);h.caixa((-4,13,-5),(4,14,3),f,var=0);ouro(h,(-5.4,9.4,-6),(5.4,11,6));[h.cap((x,11,5.4),(x*1.2,15-abs(x)*.5,5.4),1,.5,OUROC,METAL) for x in(-4,-2,0,2,4)];joia(h,0,11,6,1,VEN,LUZ)
        for s in(-1,1):bx(h,s,(1.4,2,4.6),(2.6,5,6),VEN,LUZ,modo='pinta',var=0)
    def corpo_(g,F,Y):
        d=F['d'];w=F['w'];mat(g,(-w-1,Y(7),-d-1),(w+1,Y(12),d+1),'couro',1,0);[ouro(g,(-w-1,Y(a),-d-1),(w+1,Y(a)+1.4,d+1.6)) for a in(6.6,11.6)];[g.cap((s*(w+1),Y(14),d),(0,Y(10.4),d+2),1,1,OUROC,METAL) for s in(-1,1)];joia(g,0,int(Y(9.4)),d+2,1,VEN,LUZ)
    def naja(P,o,F):
        g=G(90,150,90,50);q=F['q'];f=pix(NAJA);pr=None;L=[]
        for t in np.linspace(0,1,90):   # cauda no chão, uma volta na cintura e sobe pelas costas
            if t<.3:u=t/.3;p=(26-10*u,-q+2+(1-u)*.5+u*u*6,-20+6*u);r=1+2.2*u
            elif t<.7:u=(t-.3)/.4;a=2.2+u*5.6;p=(np.sin(a)*(13.5),-q+8+u*(q-3),np.cos(a)*11-3);r=3.3
            else:
                u=(t-.7)/.3;p0=L[0] if L else pr;L=L or [pr];p=(p0[0]*(1-u),p0[1]+u*(F['h']+24),p0[2]*(1-u)+(-13+3*u*u)*u);r=3.5
            pr and g.cap(pr,p,r,r,lambda X,Y,Z,k=int(t*90)//4%3:f(X,Y,Z) if k else np.broadcast_to(H('#c89a30'),X.shape+(3,)),var=.04);pr=p
        cabeca_naja(g,0,pr[1]+2,pr[2]+3,1.35);P['naja']=(g,(0,q,0),'tronco')
    F=dict(w=5,d=3,q=23,h=15,b=2,la=11,lf=10,lm=4,t=9,p=2,cz=1,cv=2)
    o=A(f=F,pele='troll',x=corpo_,colar=1,cinto=('ouro','esm'),sa=('roxo',13,2),tanga=('azul',15,'O'),munheca='ouro',garra=OSSO[2],D='cajado_estrela',E='raio_v',tipo='magia',xp=naja,semxale=1,**SAP,c=tf(pr=.35,pra=.3,nariz=[(1,4,7,2),(2,3,5,2)],olho='#8affa0',sob=1,boca='larga',orelha=(11,.3,3),brinco=1,x=cab))
    P=pessoa(o);P['armaD']=(cajado_naja(),*P['armaD'][1:])
    for s,l in((-1,'D'),(1,'E')):placas(P['braco'+l][0],s,2,'latao',2,1,None);[ouro(P['ante'+l][0],(-5,y,-5),(5,y+1.4,5)) for y in(-9,-5)]
    fecha('mascarado',P,o,1.16,rest=dict(D=dict(m=(-1.8,-.44,.6),a=(0,0,0),fora=28),E=dict(m=(1.7,-.1,.66),fora=28)),q=dict(anda=dict(naja=(-4,0,0)),prep=dict(naja=(-8,0,0)),golpe=dict(naja=(12,0,0)),fim=dict(naja=(6,0,0))))
def cetro_troll():
    g=G(80,160,50,48);haste(g,-22,36,'madeira',1,(-16,-6,6,18));[ouro(g,(-2.4,y,-2.4),(2.4,y+2,2.4)) for y in(-22,0,30)];caveira(g,0,42,0,2,1);g.elip((0,43,3.6),(1,1,1),RUB,CRISTAL)
    [pena(g,(np.sin(a)*3,48+np.cos(a)*1,-1),(np.sin(a)*17,48+np.cos(a)*17,-3),1.6,PNA[i%4]) for i,a in enumerate(np.linspace(-1.1,1.1,7))];[g.caixa((x,22-L,-.5),(x+1,32,.5),c) for x,L,c in((-4,6,'#ffc21a'),(-3,9,RUB),(3,9,'#2cae9a'),(4,6,'#ffc21a'))];return g
@heroi
def reitroll():   # rei enorme de gordo: papada, barriga pintada, presas de ouro e cocar de penas até o chão
    def cab(h):
        pele(h,(-8,-5,-4),(8,3,7),PELES['troll'],3)
        for s in(-1,1):traco(h,[(s*6.5,0,7),(s*11,-3,9),(s*15,3,11),(s*14,12,10)],2.1,.8,OSSO[2]);[h.elip((s*x,y,z),(2.9,1.7,2.9),OUROC,METAL) for x,y,z in((14.6,5,10.6),)]
        ouro(h,(-7,9,-7),(7,12,7));[h.cap((x,12,6),(x*1.1,15+(x==0)*4,6),1.3,.6,OUROC,METAL) for x in(-5,0,5)];joia(h,0,10,7,2)
        for i,a in enumerate(np.linspace(-1.75,1.75,15)):L=25-abs(a)*3+(i%2)*3;pena(h,(np.sin(a)*6,10+np.cos(a)*4,-5),(np.sin(a)*(6+L),10+np.cos(a)*(4+L),-9),1.9,PNA[i%4])
    def corpo_(g,F,Y):
        d=F['d'];z=d+7;yc=int(Y(4));C='#ffc21a'
        g.livre((-9,yc-8,d),(9,yc+9,z+3),lambda X,Y_,Z:(abs(np.hypot(X,Y_-yc)-6)<.9)|(np.hypot(X,Y_-yc)<1.9)|(abs(np.hypot(X,Y_-yc)-8.4)<.7)&(np.floor(np.arctan2(X,Y_-yc)*5)%2<1),C,0,'pinta',var=.04)
        for i in range(-6,7):y=Y(12.5)+abs(i)*.45;g.caixa((i*1.5-1,y-3-(i%2==0)*2,d+1),(i*1.5+.6,y,d+4),OUROC if i%2 else '#e23a34',METAL if i%2 else 0,var=.03)
    F=dict(w=12,d=8,q=13,h=20,b=5,la=12,lf=10,lm=6,t=5,p=5,cz=6,cv=4)
    o=A(f=F,pele='troll',forte=1,barriga=5,x=corpo_,cinto=('ouro','rubi'),sa=('palha',7,1),tanga=('azul',9,'S'),tw=5,munheca='ouro',garra=OSSO[1],D='cetro_rei',tipo='haste',semxale=1,**SAP,c=dict(tf(w=6,h=10,d=5,to='amarelo',barba=('branco','cavanhaque',9),sob=4,sobc='#e8e9e8',rugas=1,pr=.1,pra=.1,orelha=(10,-.25,5),brinco=1),x=cab))
    P=pessoa(o);P['armaD']=(cetro_troll(),*P['armaD'][1:]);capona(P,F,'azul',larg=6,pelo='pelom')
    for s,l in((-1,'D'),(1,'E')):a=P['braco'+l][0];placas(a,s,5,'couro',2,1,None);caveira(a,s*1,6,1,2,1);[ouro(P['ante'+l][0],(-6,y,-6),(6,y+1.6,6)) for y in(-9,-6.4)]
    fecha('reitroll',P,o,1.18,rest=dict(D=dict(m=(-1.36,-.44,.6),a=(0,0,0),fora=22)))
if __name__=='__main__':roda_()
