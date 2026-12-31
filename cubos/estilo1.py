# Estilo 1: cubinhos bem pequenos (uns 75 de altura por pessoa)
from nucleo import *
import sys
AZUL,AZULE,AZULC,NAVY,NAVYC='#2a63d8','#1c469f','#4d86f0','#26304f','#36436a'
ACO,ACOE,ACOC,OURO,OUROE='#a3afba','#66727f','#d4dee6','#e0a83a','#9c6a1c'
COURO,COUROE,PELE,PELEE,PELEC='#8a5530','#573318','#e2a67c','#c07e58','#f2c09a'
def malhinha(X,Y,Z):return mist('#5e6873','#99a5b0',((np.floor(X+Z)+np.floor(Y))%2)*.9)
def vert(a,b,y0,y1):return lambda X,Y,Z:mist(a,b,np.clip((Y-y0)/(y1-y0),0,1))
def polido(X,Y,Z):return mist(ACOE,ACOC,np.clip(.55+.30*np.sin(X*.55+1.2)+(Y%9)*.02,0,1))
def pregas(a,b,n=.9):return lambda X,Y,Z:mist(a,b,np.clip(.5+.5*np.sin(np.arctan2(Z,X)*13)*n,0,1))
def rosto(g,y,iris,fem=0):   # olhos com branco, íris e pálpebra; nariz, boca e queixo
    def px(x0,x1,y0,y1,c,var=.02,lados=(1,-1)):   # pinta só a pele da frente
        for s in lados:
            a,b=(x0,x1) if s>0 else(-x1,-x0);sl,P=g.lim((a,y0,0),(b,y1,14));f=g.f[sl];m=(P[0]>a)&(P[0]<b)&(P[1]>y0)&(P[1]<y1)&f;k=np.arange(f.shape[2]);ult=(m*k).max(2,keepdims=True);g.poe(sl,P,m&(k==ult),c,0,'pinta',var)
    cil='#4a2a1c' if fem else '#5a3826';px(1,7,y-3,y-2,mist(PELE,PELEE,.45));px(2,5,y-2,y+1,'#f3efe8',0);px(2,4,y-2,y+1,iris,0);px(2,3,y-1,y,'#14141c',0);px(3,4,y,y+1,'#ffffff',0)
    px(2,6 if fem else 5,y+1,y+2,cil,0);px(1,7,y+2,y+3,mist(PELE,PELEE,.6));px(2,7,y+(4 if fem else 3),y+(5 if fem else 4),'#a8752c' if fem else '#6a3f24',0);px(3,7,y-6,y-3,mist(PELE,'#e0705c',.28 if fem else .16))
    if not fem:px(0,6,y-9,y-7,mist(PELE,'#8a5a40',.35))   # sombra da barba feita
    g.caixa((-1,y-3,6),(1,y+(0 if fem else 1),8 if fem else 9),PELEC);g.caixa((-(1 if fem else 2),y-4,6),((1 if fem else 2),y-2,8 if fem else 10),PELE)
    px(0,2 if fem else 3,y-7,y-6,'#b8473f' if fem else '#8a4632',0);px(0,1 if fem else 2,y-8,y-7,'#d9685c' if fem else PELEC,0)
def cabeca(y=0,fem=0):
    g=G(48,56,48,20);k=1. if not fem else .94
    g.torno((0,-1),[-8,2],[4.2*k,4.4*k],PELEE)
    g.elip((0,9,0),(8.2*k,11,8.6),PELE,p=2.7);g.elip((0,3.2,2.4),(5.4*k,4.2,5.8),PELE,p=2.4);g.elip((7.6*k,8,-.5),(1.6,2.8,1.8),PELEE,sim=1)
    if fem:g.caixa((-4,-1,0),(4,3,6),PELE);g.caixa((-6,2,0),(6,6,6),PELE)
    g.caixa((-14,-2,6 if fem else 7),(14,20,16),PELE,modo='-');g.caixa((-14,-2,6 if fem else 7),(14,1,16),PELE,modo='-')
    return g
def recruta():
    P={}
    # tronco
    g=G(60,64,48,8);g.torno((0,0),[14,24,29],[14.5,12.2,10.6],pregas(AZULE,AZUL),zx=.8,p=2.4);g.torno((0,0),[12.9,15],[15,14.6],OURO,METAL,zx=.8,p=2.4)
    g.torno((0,0),[29,36,46,50],[10.6,12.4,13.8,9],malhinha,METAL,zx=.66,p=2.6);g.elip((0,49.5,-.5),(7.5,3.6,6),malhinha,METAL)
    f=lambda X,Y,Z:(abs(X)<7.2-.05*(48-Y))&(Z>0)   # tabardo azul com leão
    g.torno((0,0),[14,24,29,36,46.5],[15.8,13.4,11.9,13.6,14.6],lambda X,Y,Z:mist(AZUL,AZULC,np.clip((Y-14)/40,0,1)),zx=.7,p=2.6,oco=2.2,corta=f)
    g.torno((0,0),[14,24,29,36,46.5],[16.1,13.7,12.2,13.9,14.9],OURO,METAL,zx=.7,p=2.6,oco=2.4,corta=lambda X,Y,Z:(abs(X)<7.8)&(abs(X)>6.4)&(Z>0))
    LEAO=[l[::-1]+l for l in("#.#..","####.","#.###","#####","##.##","#.##.","###..","##.#.","#....")]
    for j,l in enumerate(LEAO):
        for i,q in enumerate(l):
            if q=='#':g.caixa((i-5,45-j,6),(i-4,46-j,12),OURO,METAL,modo='pinta')
    g.torno((0,0),[27,31.5],[12.9,12.9],COURO,zx=.76,p=2.6);g.torno((0,0),[28,28.9],[13.1,13.1],COUROE,zx=.77,p=2.6);g.caixa((-3.4,26,6),(3.4,32.4,11.6),OURO,METAL,quina=1);g.caixa((-1.6,27.6,8),(1.6,30.8,12.4),'#d8322e',CRISTAL)
    g.caixa((8.6,23,4),(13,28.4,9.6),COURO,quina=1);g.caixa((8.6,26.5,4),(13,28,10),COUROE)
    for s in(1,-1):g.livre((-14,31,-12),(14,52,12),lambda X,Y,Z,s=s:(abs(X*s-(6.5+(Y-30)*.09))<1.5)&False,COURO)
    P['tronco']=(g,(0,28,0),None)
    # cabeça com elmo
    h=cabeca();h.elip((0,11.5,-.4),(9.9,12.2,10.6),polido,METAL,p=2.4,corta=lambda X,Y,Z:(Y>14)|((Z<1.5+.0*Y)&(Y>9)))
    h.elip((0,9,-1),(10,13.5,10.2),malhinha,METAL,p=2.6,corta=lambda X,Y,Z:(Y<14.5)&(Y>-3.5)&((Z<1.2)|((abs(X)>6.6)&(Z<6.5))))
    h.elip((0,11.5,-.4),(10.7,12.2,11.4),OURO,METAL,p=2.4,corta=lambda X,Y,Z:(Y>13.2)&(Y<15.6));h.caixa((-1.1,13.5,-11.5),(1.1,25,12),OURO,METAL,modo='pinta');h.livre((-2,12,-12),(2,26,12),lambda X,Y,Z:(abs(X)<1.1)&((Y-11.5)**2/12.9**2+(Z+.4)**2/11.3**2<1)&(Y>14),OURO,METAL)
    h.caixa((-1.1,8,9),(1.1,15,11.4),ACO,METAL);h.caixa((-2.1,7,9),(2.1,9,11),ACO,METAL)
    for i in range(9):h.livre((-3,22,-17),(3,36,10),lambda X,Y,Z,i=i:(abs(X)<1.6)&(((Y-23-(9-abs(i-4))*.75)**2+(Z-6+i*2.4)**2)<9.5),lambda X,Y,Z:mist(AZULE,AZULC,np.clip((Y-22)/10,0,1)),var=.1)
    rosto(h,9,'#3f78c0');P['cabeca']=((h),(0,2,0),'pescoco');P['pescoco']=(G(2,2,2),(0,50,0),'tronco')
    # braços: ombro, manga azul, braçadeira e luva
    for s,l in((-1,'D'),(1,'E')):
        a=G(40,40,40,30);a.cap((0,-1,0),(s*1.5,-10.5,0),4.4,3.9,pregas(AZULE,AZUL,.6));a.elip((s*1,1.6,0),(6.6,5.6,6.8),polido,METAL,p=2.3,corta=lambda X,Y,Z:Y>-2.4);a.elip((s*1,1.6,0),(7.2,6.2,7.4),OURO,METAL,p=2.3,corta=lambda X,Y,Z:(Y>-3.4)&(Y<-1.6));a.elip((s*2,6.2,0),(2.2,2.2,2.2),'#d8322e',CRISTAL)
        b=G(40,48,40,34);b.cap((0,0,0),(0,-9.5,0),3.7,3.3,AZUL);b.torno((0,0),[-10.6,-2.6],[4.1,5.0],polido,METAL);b.torno((0,0),[-11.4,-10.2],[4.8,4.8],OURO,METAL);b.torno((0,0),[-3.4,-2],[5.6,5.6],OURO,METAL);b.elip((0,-14,.6),(3.6,3.9,3.9),COURO,p=2.6);b.caixa((-s*4.6-1,-14,1),(-s*4.6+1,-11,3.4),COURO)
        for i in range(3):b.caixa((-3.6,-17+i*0-.2,-1.8+i*2.1),(3.6,-15.8,-.9+i*2.1),COUROE,modo='pinta')
        P['braco'+l]=(a,(s*17,45,0),'tronco');P['ante'+l]=(b,(s*1.5,-11,0),'braco'+l);a.o=a.o;
    # espada
    e=G(20,64,20,8);e.caixa((-1.1,-6,-1.1),(1.1,3,1.1),COUROE);e.elip((0,-6.6,0),(2,2,2),OURO,METAL);e.caixa((-6,3,-1.2),(6,5,1.2),OURO,METAL,quina=1);e.caixa((-1.1,3,-2.2),(1.1,5,2.2),'#d8322e',CRISTAL)
    e.livre((-4,5,-2),(4,40,2),lambda X,Y,Z:(abs(X)<np.minimum(2.7,(33.5-Y)*.62))&(abs(Z)<1.1),lambda X,Y,Z:mist('#7d8a96','#b9c6d0',np.where(abs(X)<1.1,0,.85)),METAL);P['espada']=(e,(0,-14,.6),'anteD')
    # escudo de ponta
    q=G(40,56,16,28);fo=lambda k:lambda X,Y,Z:(abs(X)<np.where(Y>-2,10.4-k,(10.4-k)*np.sqrt(np.clip((Y+18-k)/16,0,1))))&(Y<15-k)&(Y>-18+k)&(abs(Z-3+X*X*.028)<1.6-.0*k)
    q.livre((-13,-20,-4),(13,17,8),fo(0),OURO,METAL);q.livre((-13,-20,-4),(13,17,8),lambda X,Y,Z:fo(2)(X,Y,Z+0)&True,lambda X,Y,Z:mist(AZULE,AZUL,np.clip((Y+16)/30,0,1)));q.livre((-13,-20,-4),(13,17,8),lambda X,Y,Z:fo(2)(X,Y,Z-1)&(Z>0)&False,AZUL)
    for j,l in enumerate(LEAO):
        for i,w in enumerate(l):
            if w=='#':q.caixa((i-5,6-j,2),(i-4,7-j,6),OURO,METAL)
    P['escudo']=(q,(0,-12,3.4),'anteE')
    for s,l in((-1,'D'),(1,'E')):
        c=G(32,44,40,34);c.cap((0,0,0),(0,-11,0),5.4,4.6,'#39404c');k=G(32,40,40,30);k.cap((0,0,0),(0,-8,0),4.5,4.2,'#39404c');k.torno((0,0),[-15,-1],[4.6,5.4],polido,METAL);k.torno((0,0),[-2.2,-.6],[6,6],OURO,METAL);k.elip((0,.6,1.4),(5.2,4,5.2),ACOC,METAL,p=2.4,corta=lambda X,Y,Z:Z>0);k.torno((0,0),[-8.6,-7],[5.5,5.6],COURO);k.elip((0,-14.4,3),(5.2,4.4,8.4),polido,METAL,p=2.6,corta=lambda X,Y,Z:Y>-17);k.elip((0,-14.4,3),(5.7,4.8,8.9),OURO,METAL,p=2.6,corta=lambda X,Y,Z:(abs(Z-7)<.8)&(Y>-17));k.elip((0,-16.6,3),(5.8,2,9),COUROE,p=3,corta=lambda X,Y,Z:Y<-15.4)
        P['perna'+l]=(c,(s*6.4,24,0),None);P['canela'+l]=(k,(0,-11,0),'perna'+l)
    return P
def maga():
    P={};g=G(72,72,60,8);rob=lambda y0:None
    g.torno((0,0),[2,8,18,28,34],[16.5,15.2,12.8,9.6,8.8],pregas(AZULE,AZUL),zx=.86,p=2.2);g.torno((0,0),[2,4],[16.9,16.6],OURO,METAL,zx=.86,p=2.2);g.torno((0,0),[28,34,42,47,50],[9.6,9.4,11,10.4,6],AZUL,zx=.7,p=2.4)
    ab=lambda X,Y,Z:(Z<0)|(abs(X)>2.5+(30-Y)*.24)
    g.torno((0,0),[8,18,28,33,42,47,50],[17,14.2,10.8,10,11.8,11.2,6.6],lambda X,Y,Z:mist(NAVY,NAVYC,np.clip(.4+.4*np.sin(np.arctan2(Z,X)*9),0,1)),zx=.8,p=2.3,corta=lambda X,Y,Z:ab(X,Y,Z)|(Y>30))
    g.torno((0,0),[7,9],[17.7,17.4],OURO,METAL,zx=.8,p=2.3,corta=ab);g.torno((0,0),[8,18,28,31],[17.3,14.6,11.2,10.6],OURO,METAL,zx=.8,p=2.3,corta=lambda X,Y,Z:(Z>0)&(abs(abs(X)-(3.2+(30-Y)*.24))<.8)&(Y>7.5))
    fr=lambda X,Y,Z:(abs(X)<4.4)&(Z>0)&(Y>5+abs(X)*.7);g.torno((0,0),[4,18,28,30],[17.6,14.8,11.6,11],'#efe4c8',zx=.86,p=2.3,oco=2.6,corta=fr);g.torno((0,0),[4,18,28,30],[17.9,15.1,11.9,11.2],OURO,METAL,zx=.86,p=2.3,oco=2.8,corta=lambda X,Y,Z:(Z>0)&(((abs(X)>3.6)&(abs(X)<4.6)&(Y>4.4+abs(X)*.7))|((abs(X)<4.6)&(abs(Y-5-abs(X)*.7)<.9))))
    g.torno((0,0),[9,24],[17.9,13.9],AZUL,zx=.86,p=2.3,oco=2.7,corta=lambda X,Y,Z:(Z>0)&(((abs(X)<.6)&(Y<20)&(Y>11))|(abs(Y-(19.5-abs(X)*1.1))<.8)&(abs(X)<3)))
    g.torno((0,0),[29,33],[11.7,11.4],COURO,zx=.8,p=2.4);g.torno((0,0),[30.4,31.4],[11.9,11.8],COUROE,zx=.8,p=2.4);g.caixa((-3.4,28,6),(3.4,34,10.6),OURO,METAL,quina=1);g.caixa((-1.6,29.6,8),(1.6,32.6,11.4),'#d8322e',CRISTAL)
    g.torno((0,0),[46,50],[11.2,8],OURO,METAL,zx=.76,p=2.4,corta=lambda X,Y,Z:abs(Y-(46.6+abs(X)*.38))<1);g.elip((0,45,8),(1.7,2,1.7),'#59c4ff',CRISTAL)
    g.livre((-24,2,-26),(24,50,0),lambda X,Y,Z:(abs(X)<10+(48-Y)*.17)&(abs(Z+9+(48-Y)*.17-np.cos(X*.7)*.9-X*X*-.012)<1.2),lambda X,Y,Z:mist('#171e36',NAVYC,np.clip(.45+.4*np.cos(X*.7),0,1)));g.livre((-24,1,-26),(24,50,0),lambda X,Y,Z:(abs(X)<11+(48-Y)*.17)&((Y<4)|(abs(X)>9.4+(48-Y)*.17))&(abs(Z+9+(48-Y)*.17-np.cos(X*.7)*.9-X*X*-.012)<1.4),OURO,METAL)
    for s in(1,-1):g.elip((s*6,1,11),(4,3,8.5),COURO,p=2.5,corta=lambda X,Y,Z:Y>0,modo='novo')
    P['tronco']=(g,(0,28,0),None);P['pescoco']=(G(2,2,2),(0,50,0),'tronco')
    h=cabeca(fem=1);fio=lambda X,Y,Z:mist('#a9742a','#f3cf76',np.clip(.5+.42*np.sin(np.floor(np.arctan2(Z+1,X)*11)*2.1)+.12*np.sin(Y*.5),0,1))
    h.elip((0,10.5,-1),(9.8,12.2,10.6),fio,p=2.3,corta=lambda X,Y,Z:(Z<2.5)|(Y>15.5+abs(X)*-.25+(Z-6)*.2));
    def ponta(X,Y,Z):a=np.floor(np.arctan2(Z+1,X)*7);return -13+6*acaso(a,3)
    h.torno((0,-1),[-16,-8,2,14],[11.6,11.4,10.6,9.8],fio,zx=1.02,p=2.2,oco=3.4,corta=lambda X,Y,Z:(Y>ponta(X,Y,Z))&((Z<1)|((abs(X)>6.4)&(Z<6.5+0*X))))
    h.elip((0,10.5,-1),(10.5,12.2,11.3),OURO,METAL,p=2.3,corta=lambda X,Y,Z:abs(Y-16.2-np.clip(Z,0,20)*.05)<.9);h.elip((0,16.6,10.2),(1.7,2.2,1.5),'#59c4ff',CRISTAL)
    rosto(h,8,'#3c9ae0',1);P['cabeca']=(h,(0,2,0),'pescoco')
    for s,l in((-1,'D'),(1,'E')):
        a=G(40,40,40,30);a.cap((0,0,0),(s*1.,-10,0),4.6,4.,pregas(AZULE,AZUL,.6));a.elip((0,2,0),(5.8,4.4,5.8),NAVYC,p=2.3,corta=lambda X,Y,Z:Y>-1.4);a.elip((0,2,0),(6.3,4.9,6.3),OURO,METAL,p=2.3,corta=lambda X,Y,Z:(Y>-2)&(Y<-.4))
        b=G(40,48,40,34);b.cap((0,1,0),(0,-9,0),3.9,5.6,pregas(AZULE,AZUL,.6));b.torno((0,0),[-11.6,-9.6],[6.6,6.3],OURO,METAL);b.torno((0,0),[-12.4,-9],[5,5],'#142a63');b.cap((0,-10,0),(0,-13,.4),2.7,2.6,PELE);b.elip((0,-15.4,.8),(2.8,3.3,3.1),PELE,p=2.6);b.caixa((-s*3.6-.8,-15.4,1),(-s*3.6+.8,-12.8,3),PELE)
        P['braco'+l]=(a,(s*13.4,44,0),'tronco');P['ante'+l]=(b,(s*1.,-10.6,0),'braco'+l)
    c=G(30,120,30,56);c.torno((0,0),[-30,42],[1.7,1.7],lambda X,Y,Z:mist('#5a3216','#9a6232',np.clip(.5+.5*np.sin(Y*.8+np.arctan2(Z,X)),0,1)));c.torno((0,0),[-31,-27],[1.8,2.4],ACO,METAL)
    for y in(-8,-4,20,24):c.torno((0,0),[y,y+1.6],[2.5,2.5],OURO,METAL)
    c.torno((0,0),[36,40,44],[2.4,4.4,3],OURO,METAL)
    for a in range(4):
        x,z=np.cos(a*pi/2+.78),np.sin(a*pi/2+.78);W=[(2.6,41),(6.4,46),(6.6,52),(4.,57),(2.2,60)]
        for (r0,y0),(r1,y1) in zip(W,W[1:]):c.cap((x*r0,y0,z*r0),(x*r1,y1,z*r1),1.2,1.,OURO,METAL)
    c.livre((-5,42,-5),(5,60,5),lambda X,Y,Z:abs(X)+abs(Z)<np.minimum((Y-42)*.7,(59-Y)*.55),lambda X,Y,Z:mist('#3aa6f5','#d8f4ff',np.clip(.4+.5*np.sign(X)*.5+.3*np.sign(Z)*.5+(Y-50)*.03,0,1)),CRISTAL)
    P['cajado']=(c,(0,-15.4,.8),'anteD');return P
PARADO_R={'bracoD':(4,0,-7),'anteD':(-14,0,3),'espada':(128,16,0),'bracoE':(-6,0,9),'anteE':(-38,0,-6),'escudo':(36,22,0),'pernaD':(-3,-10,-3),'canelaD':(4,0,2),'pernaE':(4,10,3),'canelaE':(1,0,-2),'cabeca':(2,8,0)}
ANDA_R={'tronco':(6,-6,0),'bracoD':(-28,0,-10),'anteD':(-60,0,0),'espada':(38,0,0),'bracoE':(-22,0,12),'anteE':(-70,-25,0),'escudo':(80,20,0),'pernaD':(-32,0,-2),'canelaD':(22,0,0),'pernaE':(26,0,2),'canelaE':(30,0,0),'cabeca':(-2,6,0)}
GOLPE_R={'tronco':(10,22,0),'bracoD':(-140,0,-14),'anteD':(-34,0,0),'espada':(38,0,0),'bracoE':(-40,0,14),'anteE':(-52,-30,0),'escudo':(84,20,0),'pernaD':(20,0,-4),'canelaD':(16,0,0),'pernaE':(-34,0,4),'canelaE':(26,0,0),'cabeca':(-4,-14,0)}
PARADO_M={'bracoD':(-26,0,-15),'anteD':(-40,0,10),'cajado':(66,0,0),'bracoE':(4,0,12),'anteE':(-14,0,-6),'cabeca':(2,8,0)}
MAGIA_M={'tronco':(4,-12,0),'bracoD':(-24,0,-24),'anteD':(-52,0,10),'cajado':(72,0,4),'bracoE':(-80,0,14),'anteE':(-16,0,0),'cabeca':(-2,8,0)}
if __name__=='__main__':
    E=1.8/70;R=recruta();M_=maga()
    for n,P,q in(('1_recruta_parado',R,PARADO_R),('1_recruta_anda',R,ANDA_R),('1_recruta_golpe',R,GOLPE_R),('1_maga_parado',M_,PARADO_M),('1_maga_golpe',M_,MAGIA_M)):
        m=monta(P,q,E);y=min(a[:,1].min() for a in m.p)
        for a in m.p:a[:,1]-=y
        m.grava(n)
