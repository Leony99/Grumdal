# Estilo 3: cubos grandes de canto arredondado, como brinquedo (uns 22 cubos de altura por pessoa)
from nucleo import *
AZUL,AZULE,AZULC,NAVY,NAVYC='#2b68e0','#1d49a8','#5a95ff','#28325a','#36427a';OURO,OUROE='#f0ae2e','#b87a1a';ACO,ACOE,ACOC='#a4b0bc','#6c7885','#d6e0e8';COURO,COUROE='#96592f','#5a3419';PELE,PELEE,PELEC='#f0b088','#cf8a62','#ffc8a2';RUBI='#f03a3a';CRI='#5cc8ff'
RD=.17;V=.025
def recruta():
    P={};g=G(20,24,16,3);c=lambda a,b,q,t=0,m='+',v=V:g.caixa(a,b,q,t,m,v)
    c((-4,8,-2),(4,14,3),ACOE,METAL);c((-2,8,3),(2,13,4),AZUL);c((-2,13,3),(2,14,4),OURO,METAL);c((-3,8,3),(-2,13,4),ACO,METAL);c((2,8,3),(3,13,4),ACO,METAL);c((-1,10,4),(1,12,4.9),OURO,METAL) if 0 else c((-1,10,3),(1,12,4),OURO,METAL)
    c((-5,7,-3),(5,8,4),COURO);c((-1,7,4),(1,8,5),OURO,METAL);c((-5,5,-3),(5,7,4),AZUL);c((-5,5,-3),(5,6,4),AZULE);c((-2,4,3),(2,7,4),AZULC);c((-2,4,3),(2,5,4),OURO,METAL);c((-4,5,-2),(4,7,3),AZULE,0,'-')
    P['tronco']=(g,(0,8,0),None);P['pescoco']=(G(2,2,2),(0,14,0),'tronco')
    h=G(20,24,20,3);c=lambda a,b,q,t=0,m='+',v=V:h.caixa(a,b,q,t,m,v)
    c((-4,0,-3),(4,7,4),PELE);c((-5,-1,-4),(5,8,3),ACOE,METAL,'novo');c((-5,5,-4),(5,8,5),ACO,METAL);c((-4,8,-3),(4,9,4),ACO,METAL);c((-5,5,-4),(5,6,5),OURO,METAL);c((-4,5,4),(4,6,4.01),PELE) if 0 else None
    for s in(-1,1):
        a=lambda x0,x1:sorted((s*x0,s*x1));x=a(2,3);c((x[0],3,3),(x[1],5,4),'#ffffff',0,'pinta',0);x=a(1,2);c((x[0],3,3),(x[1],5,4),'#1f4f9e',0,'pinta',0);x=a(3,4);c((x[0],2,3),(x[1],3,4),'#f39a78',0,'pinta',0)
    c((-1,1,3),(1,2,4),'#a85640',0,'pinta',0);c((-1,4,4),(1,6,5),ACOC,METAL) if 0 else None;c((-1,8,-4),(1,9,5),OURO,METAL);c((-1,6,4),(1,8,5),OURO,METAL)
    c((-1,9,-1),(1,12,2),AZUL);c((-1,10,-4),(1,13,-1),AZULC);c((-1,8,-6),(1,12,-4),AZUL);c((-1,9,-3),(1,10,-1),AZULE)
    P['cabeca']=(h,(0,0,0),'pescoco')
    for s,l in((-1,'D'),(1,'E')):
        a=G(12,16,12,10);a.caixa((-1.5,-4,-1.5),(1.5,1,1.5),AZUL,var=V) if 0 else a.caixa((-1,-3,-1),(2,1,2),AZUL,var=V);a.caixa((-2,-1,-2),(3,2,3),ACO,METAL,var=V);a.caixa((-2,-1,-2),(3,0,3),OURO,METAL,var=V);a.caixa((0,2,0),(1,3,1),RUBI,CRISTAL,var=0);a.f[tuple(np.array([[-2,1,-2],[2,1,-2],[-2,1,2],[2,1,2]]).T+a.o.astype(int)[:,None])]=False
        b=G(12,16,12,10);b.caixa((-1,-3,-1),(2,0,2),ACO,METAL,var=V);b.caixa((-1,-3,-1),(2,-2,2),OURO,METAL,var=V);b.caixa((-1,-5,-1),(2,-3,2),COURO,var=V)
        P['braco'+l]=(a,(s*5.9-.5,12.2,0),'tronco');P['ante'+l]=(b,(0,-3,0),'braco'+l)
        k=G(12,16,14,10);k.caixa((-2,-4,-1),(1,1,2),ACOE,METAL,var=V);k.caixa((-2,-4,-1),(1,-1,2),ACO,METAL,var=V);k.caixa((-2,-2,-1),(1,-1,2),OURO,METAL,var=V);k.caixa((-2,-5,-1),(1,-3,4),ACOC,METAL,var=V);k.caixa((-2,-5,-1),(1,-4,4),COURO,var=V)
        if s>0:k.f=k.f[::-1];k.c=k.c[::-1];k.t=k.t[::-1]
        P['perna'+l]=(k,(s*2.6,5,0),None)
    e=G(10,24,6,4);e.caixa((0,-2,0),(1,1,1),COUROE);e.caixa((0,-3,0),(1,-2,1),OURO,METAL);e.caixa((-2,1,0),(3,2,1),OURO,METAL);e.caixa((0,1,0),(1,2,1),RUBI,CRISTAL);e.caixa((-1,2,0),(2,9,1),ACO,METAL);e.caixa((0,2,0),(1,10,1),ACOC,METAL);P['espada']=(e,(0,-4,0),'anteD')
    q=G(14,16,6,8);q.caixa((-4,-3,0),(4,5,1),OURO,METAL);q.caixa((-3,-2,0),(3,4,1),AZUL,var=V);q.caixa((-3,-4,0),(3,-3,1),OURO,METAL);q.caixa((-2,-3,0),(2,-2,1),AZUL);q.caixa((-2,-5,0),(2,-4,1),OURO,METAL);q.caixa((-1,-4,0),(1,-3,1),AZUL)
    q.caixa((-2,-1,1),(2,3,2),OURO,METAL);q.caixa((-1,-2,1),(1,-1,2),OURO,METAL);q.caixa((-1,1,1),(1,2,2),AZULE,modo='-');P['escudo']=(q,(1,-2.6,2.6),'anteE');return P
def maga():
    P={};g=G(24,24,20,3);c=lambda a,b,q,t=0,m='+',v=V:g.caixa(a,b,q,t,m,v)
    c((-5,1,-3),(5,4,4),AZUL);c((-5,1,-3),(5,2,4),OURO,METAL);c((-4,4,-2),(4,14,3),NAVY);c((-5,3,-4),(-2,7,4.5 if 0 else 5),NAVYC);c((2,3,-4),(5,7,5),NAVYC);c((-5,3,-4),(5,7,-3),NAVYC);c((-5,3,-4),(-2,4,5),OURO,METAL);c((2,3,-4),(5,4,5),OURO,METAL);c((-2,2,3),(2,7,4),'#f6ecd2');c((-2,2,3),(2,3,4),OURO,METAL);c((-1,4,3),(1,6,4),AZUL)
    for x,z in((-5,-4),(4,-4),(-5,4),(4,4)):c((x,3,z),(x+1,7,z+1),NAVY,0,'-')
    c((-5,7,-3),(5,8,4),COURO);c((-1,7,4),(1,8,5),OURO,METAL);c((-4,13,-2),(4,14,3),OURO,METAL);c((-1,11,3),(1,13,4),CRI,CRISTAL);c((-4,0,1),(-1,1,5),COURO);c((1,0,1),(4,1,5),COURO)
    c((-5,2,-5),(5,12,-4),'#1d2548');c((-5,2,-5),(5,3,-4),OURO,METAL);c((-4,12,-4),(4,14,-2),'#1d2548')
    P['tronco']=(g,(0,8,0),None);P['pescoco']=(G(2,2,2),(0,14,0),'tronco')
    h=G(20,30,20,9);c=lambda a,b,q,t=0,m='+',v=V:h.caixa(a,b,q,t,m,v);fio=lambda X,Y,Z:np.stack([H(q) for q in('#d79a34','#f0be4c','#ffd86e')])[(acaso(X,Z,2)*3).astype(int)]
    c((-4,0,-3),(4,7,4),PELE);c((-5,-1,-4),(5,8,2),fio,0,'novo');c((-4,7,-3),(4,9,4),fio);c((-5,6,-4),(5,8,5),fio);c((-5,1,2),(-4,7,4),fio);c((4,1,2),(5,7,4),fio);c((-5,-5,-4),(5,0,-2),fio);c((-5,-4,-2),(-3,0,2),fio);c((3,-4,-2),(5,0,2),fio);c((-3,-6,-4),(3,-5,-3),fio);c((-1,6,4),(1,7,5),fio)
    c((-5,7,-4),(5,8,5),OURO,METAL);c((-1,7,4),(1,9,5),CRI,CRISTAL)
    for s in(-1,1):
        a=lambda x0,x1:sorted((s*x0,s*x1));x=a(2,3);c((x[0],3,3),(x[1],5,4),'#ffffff',0,'pinta',0);x=a(1,2);c((x[0],3,3),(x[1],5,4),'#1e86d8',0,'pinta',0);x=a(3,4);c((x[0],2,3),(x[1],3,4),'#ff9d86',0,'pinta',0);x=a(1,4);c((x[0],5,3),(x[1],6,4),'#b98232',0,'pinta',0)
    c((-1,1,3),(1,2,4),'#d9544e',0,'pinta',0);P['cabeca']=(h,(0,0,0),'pescoco')
    for s,l in((-1,'D'),(1,'E')):
        a=G(12,16,12,10);a.caixa((-1,-3,-1),(2,1,2),AZUL,var=V);a.caixa((-2,-1,-2),(3,1,3),NAVYC,var=V);a.caixa((-1,1,-1),(2,2,2),NAVYC,var=V);a.caixa((-2,-1,-2),(3,0,3),OURO,METAL,var=V)
        b=G(12,16,12,10);b.caixa((-1,-3,-1),(2,0,2),AZUL,var=V);b.caixa((-2,-4,-2),(3,-2,3),AZUL,var=V);b.caixa((-2,-4,-2),(3,-3,3),OURO,METAL,var=V);b.caixa((-1,-6,-1),(2,-4,2),PELE,var=V)
        P['braco'+l]=(a,(s*5.9-.5,12.2,0),'tronco');P['ante'+l]=(b,(0,-3,0),'braco'+l)
    k=G(12,40,12,14);k.caixa((0,-8,0),(1,13,1),COURO,var=.06);k.caixa((0,-9,0),(1,-8,1),ACO,METAL);k.caixa((-1,11,-1),(2,13,2),OURO,METAL);k.caixa((0,13,0),(1,18,1),CRI,CRISTAL,var=0);k.caixa((-1,14,0),(2,17,1),CRI,CRISTAL,var=0);k.caixa((0,14,-1),(1,17,2),CRI,CRISTAL,var=0)
    for x,z in((-2,0),(2,0),(0,-2),(0,2)):k.caixa((x,13,z),(x+1,17,z+1),OURO,METAL)
    P['cajado']=(k,(0,-5,0),'anteD');return P
PARADO_R={'bracoD':(6,0,-6),'anteD':(-20,0,0),'espada':(130,16,0),'bracoE':(4,0,10),'anteE':(-34,0,0),'escudo':(30,20,0),'pernaD':(0,-10,-2),'pernaE':(-4,10,2),'cabeca':(2,8,0)}
ANDA_R={'tronco':(6,-6,0),'bracoD':(-28,0,-8),'anteD':(-60,0,0),'espada':(40,0,0),'bracoE':(-22,0,10),'anteE':(-66,-20,0),'escudo':(66,14,0),'pernaD':(-32,0,0),'pernaE':(30,0,0),'cabeca':(-2,6,0)}
GOLPE_R={'tronco':(10,20,0),'bracoD':(-140,0,-12),'anteD':(-34,0,0),'espada':(40,0,0),'bracoE':(-40,0,12),'anteE':(-52,-26,0),'escudo':(80,16,0),'pernaD':(26,0,-3),'pernaE':(-34,0,3),'cabeca':(-4,-12,0)}
PARADO_M={'bracoD':(-24,0,-12),'anteD':(-40,0,6),'cajado':(64,0,4),'bracoE':(4,0,10),'anteE':(-16,0,-6),'cabeca':(2,8,0)}
MAGIA_M={'tronco':(4,-12,0),'bracoD':(-24,0,-24),'anteD':(-52,0,10),'cajado':(72,0,6),'bracoE':(-80,0,12),'anteE':(-16,0,0),'cabeca':(-2,8,0)}
def pedra(X,Y,Z,c=('#7a7e87','#8a8e97','#9a9ea6')):r=np.floor(Y);u=np.floor(X+Z)+(r%2);return np.stack([H(q) for q in c])[(acaso(np.floor(u/2),r,1)*3).astype(int)]
def clara(X,Y,Z):return pedra(X,Y,Z,('#a9adb2','#b7babe','#c4c7c9'))
def telha(ch=0):
    def f(X,Y,Z):r=np.floor(Y);u=np.floor(Z if ch==1 else X+Z if ch==2 else X)+(r%2);return np.stack([H(q) for q in('#2558bd','#2f69d4','#3e7ce6')])[(acaso(np.floor(u/2),r,4)*3).astype(int)]
    return f
def madeira(c=('#6e4022','#7d4a29','#8c5631')):return lambda X,Y,Z:np.stack([H(q) for q in c])[(acaso(X+Z,Y,5)*3).astype(int)]
def quartel():
    g=G(64,66,56,2);W=madeira();c=lambda a,b,q,t=0,m='+',v=.02:g.caixa(a,b,q,t,m,v);R='#f3e2b8';L='#ffc24a'
    c((-19,-1,-14),(19,2,14),pedra);c((-17,2,-12),(17,11,12),pedra)
    for x in(-17,15):
        for z in(-12,10):c((x,2,z),(x+2,11,z+2),clara)
    c((-18,11,-13),(18,12,13),W);c((-17,12,-12),(17,21,12),R)
    for x in(-17,-7,6,16):c((x,12,11),(x+1,21,12),W);c((x,12,-12),(x+1,21,-11),W)
    for z in(-12,0,11):c((-17,12,z),(-16,21,z+1),W);c((16,12,z),(17,21,z+1),W)
    c((-18,20,-13),(18,21,13),W)
    def jan(x,y,z,w=4,h=4):c((x-1,y-1,z-1),(x+w+1,y+h+1,z),W);c((x,y,z-1),(x+w,y+h,z),L,LUZ,v=.04)
    jan(-14,14,12);jan(10,14,12);jan(-14,5,12);jan(10,5,12)
    for x in(-14,10):c((x-1,3,12),(x+5,4,14),W);c((x-1,4,12),(x+5,5,14),'#4ea03c');[c((x-1+i,5,13),(x+i,6,14),(RUBI,'#ffd34a','#ffffff')[i%3]) for i in(0,2,4)];[c((x+a,5,12),(x+a+1,10,13),AZUL) for a in(-2,5)]
    c((-5,2,11),(5,11,13),clara);c((-3,2,12),(3,9,13),'#22150c',0,'-');c((-3,2,11),(3,9,12),W);c((-3,8,12),(-2,9,13),clara);c((2,8,12),(3,9,13),clara);c((-3,6,11),(3,7,12),ACOE,METAL);c((-3,3,11),(3,4,12),ACOE,METAL);c((-1,5,12),(0,6,12.6),OURO,METAL);c((0,5,11),(1,6,12),OURO,METAL);c((-1,5,11),(0,6,12),OURO,METAL)
    c((-5,-1,14),(5,1,16),clara);c((-6,-1,16),(6,0,18),clara)
    for i in range(13):
        y=21+i;d=16-i*1.25;d=int(round(d))
        for s in(-1,1):a,b=sorted((s*(d-3),s*d));c((-21,y,a),(21,y+1,b),telha())
        if d>3:c((-17,y,-d+2),(17,y+1,d-2),R)
        for x in(-21,20):
            for s in(-1,1):a,b=sorted((s*(d-3),s*d));c((x,y,a),(x+1,y+1,b),W)
    c((-22,33,-1),(22,35,1),W);[c((x,33,-1.0),(x+2,36,1),OURO,METAL) for x in(-22,-1,20)]
    c((-5,22,4),(5,29,14),R);[c((x,22,13),(x+1,29,14),W) for x in(-5,4)];jan(-2,24,14)
    for i in range(6):
        y=27+i;w=7-i
        for s in(-1,1):a,b=sorted((s*max(w-2,0),s*w));c((a,y,2),(b,y+1,16),telha(1))
        if w>2:c((-w+1,y,4),(w-1,y+1,14),R)
    T=(19,-7);c((T[0]-7,-1,T[1]-7),(T[0]+7,3,T[1]+7),pedra);f=lambda r:lambda X,Y,Z:np.hypot(X-T[0],Z-T[1])<r
    g.livre((T[0]-7,3,T[1]-7),(T[0]+7,30,T[1]+7),f(6.4),lambda X,Y,Z:pedra(X,Y,Z),var=.02);g.livre((T[0]-9,29,T[1]-9),(T[0]+9,31,T[1]+9),f(8),clara);g.livre((T[0]-9,31,T[1]-9),(T[0]+9,33,T[1]+9),lambda X,Y,Z:f(8)(X,Y,Z)&~f(6.6)(X,Y,Z)&((np.floor((np.arctan2(Z-T[1],X-T[0])+pi)*10/2/pi)%2)==0),clara)
    g.livre((T[0]-7,31,T[1]-7),(T[0]+7,37,T[1]+7),f(5),R);[c((T[0]+a,31,T[1]+b),(T[0]+a+1,37,T[1]+b+1),W) for a,b in((-4,2),(3,2),(3,-4),(-4,-4))];c((T[0]-1,32,T[1]+4),(T[0]+2,35,T[1]+5),L,LUZ);c((T[0]+4,32,T[1]-2),(T[0]+5,35,T[1]+1),L,LUZ)
    for i in range(15):g.livre((T[0]-9,37+i,T[1]-9),(T[0]+9,38+i,T[1]+9),f(8.6-i*.6),telha(2),var=.02)
    c((T[0]-.0-1,52,T[1]-1),(T[0]+1,54,T[1]+1),OURO,METAL)
    c((-13,26,-8),(-9,39,-4),lambda X,Y,Z:pedra(X,Y,Z,('#96543f','#a8604a','#b86e56')));c((-14,38,-9),(-8,40,-3),clara);c((-12,39,-7),(-10,41,-5),'#1a1a1a',0,'-')
    for x in(-7,4):c((x,10,13),(x+3,20,14),AZUL);c((x+1,9,13),(x+2,10,14),AZUL);c((x,19,13),(x+3,20,14.0),OURO,METAL);[c((x+a,13+b,13),(x+a+1,14+b,14),OURO,METAL) for a,b in((1,0),(1,1),(1,2),(1,3),(0,2),(2,2))]
    for x in(-7,6):c((x,7,13),(x+1,8,14),ACOE,METAL);c((x,8,13),(x+1,10,14),'#ff9a2a',LUZ,v=.06)
    for x,z in((-18,17),(-14,19)):c((x,-1,z),(x+3,3,z+3),W);c((x,0,z),(x+3,1,z+3),ACOE,METAL);c((x,2,z),(x+3,3,z+3),ACOE,METAL)
    c((12,-1,18),(13,5,19),W);c((19,-1,18),(20,5,19),W);c((12,4,18),(20,5,19),W)
    for x in(14,16,18):c((x,-1,19),(x+1,9,20),W);c((x,9,19),(x+1,11,20),ACOC,METAL)
    return g
def arvore(s,tipo=0):
    g=G(30,40,30,2);W=madeira(('#5a3820','#6a4428','#7a5030'));c=lambda a,b,q,t=0,m='+',v=.03:g.caixa(a,b,q,t,m,v);V=lambda c0,c1:lambda X,Y,Z:np.stack([H(q) for q in(c0,mist(c0,c1,.5),c1)])[(acaso(X,Y,Z)*2.99).astype(int)]
    if tipo==0:
        c((-1,-1,-1),(2,12,2),W);c((-2,-1,-1),(3,0,2),W);c((-1,-1,-2),(2,0,3),W)
        for x,y,z,r,h in((0,17,0,7,6),(4+s,14,2,5,4),(-5,15,-2,5,4),(0,21,0-s,5,4)):g.elip((x+.5,y,z+.5),(r,h,r),V('#3f9134','#62b844'),p=2.6,var=.03)
    else:
        c((0,-1,0),(1,6,1),W);c((-1,-1,-1),(2,5,2),W)
        for i,(y,r) in enumerate(((4,7),(8,5.6),(12,4.4),(16,3))):
            for j in range(4):g.livre((-9,y+j,-9),(10,y+j+1,10),lambda X,Y,Z:np.hypot(X-.5,Z-.5)<r-j*1.05+.3,V(('#23684a','#2c7a57')[i%2],'#46a072'),var=.03)
        c((0,20,0),(1,23,1),'#46a072')
    return g
def rocha(o=0):
    g=G(16,14,16,2);P=lambda X,Y,Z:np.stack([H(q) for q in('#7d818a','#8d9199','#9da1a8')])[(acaso(X,Y,Z)*3).astype(int)];g.elip((-1,1,0),(5,4.4,4),P,p=3);g.elip((3,0,2),(3.4,3,3),P,p=3)
    if o:
        for x,z,h in((-3,3,5),(0,3,7),(3,1,6),(1,-2,8),(-3,-1,7)):g.caixa((x,0,z),(x+2,h,z+2),OURO,METAL,var=.08);g.caixa((x,h,z),(x+1,h+1,z+1),'#ffd460',METAL)
    else:g.livre((-7,3,-7),(8,7,8),lambda X,Y,Z:acaso(X,Y,Z)>.5,'#62a844',modo='pinta')
    return g
if __name__=='__main__':
    E=1.8/22;R=recruta();M_=maga()
    for n,P,q in(('3_recruta_parado',R,PARADO_R),('3_recruta_anda',R,ANDA_R),('3_recruta_golpe',R,GOLPE_R),('3_maga_parado',M_,PARADO_M),('3_maga_golpe',M_,MAGIA_M)):
        m=monta(P,q,E,redondo=RD);y=min(a[:,1].min() for a in m.p)
        for a in m.p:a[:,1]-=y
        m.grava(n)
    quartel().malha(Malha(),.165,redondo=.13).grava('3_quartel')
    for n,g,e in(('arvore0',arvore(0),.19),('arvore1',arvore(1),.17),('pinheiro',arvore(3,1),.21),('rocha',rocha(),.17),('ouro',rocha(1),.17)):g.malha(Malha(),e,redondo=.15).grava('3_'+n)
