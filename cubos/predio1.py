# Estilo 1: quartel, árvores, pedras e chão em cubinhos pequenos
from estilo1 import *
def pedra(c1='#8f9196',c2='#b4b6b8',junta='#5f6268',lx=9,ly=5):
    def f(X,Y,Z):
        U=X+Z;r=np.floor(Y/ly);u=U+(r%2)*lx/2;b=np.floor(u/lx);C=mist(c1,c2,np.round(acaso(b,r,3)*4)/4);C=C*(1+.10*((Y%ly)>ly-1.2))[...,None]
        j=((Y%ly)<1)|((u%lx)<1);return np.where(j[...,None],H(junta),np.where((acaso(b,r,9)>.93)[...,None],C*H('#d9b98f')*1.05,C))
    return f
def tabuas(c1='#6b4225',c2='#8f5c33',l=5,vert=1):
    def f(X,Y,Z):
        q=(X+Z if vert else Y);o=(Y if vert else X+Z);b=np.floor(q/l);C=mist(c1,c2,np.clip(acaso(b,1)*.8+.2*np.sin(o*.35+b*4),0,1));return np.where(((q%l)<1)[...,None],C*.62,C)
    return f
def reboco(X,Y,Z):return mist('#d9c79f','#f0e3c2',np.clip(ruido(X,Y,Z,7)*.9+.05,0,1))
def telha(c1='#1d4a9e',c2='#3f7fe0',claro='#6aa2f2'):
    def f(X,Y,Z,U=None):
        U=X if U is None else U;r=np.floor(Y/4);u=U+(r%2)*3;b=np.floor(u/6);C=mist(c1,c2,np.round(acaso(b,r,5)*4)/4);C=np.where(((Y%4)<1)[...,None],C*.70,C);C=np.where(((u%6)<1)[...,None],C*.78,C);return np.where(((Y%4)>3)[...,None],C*.6+H(claro)*.4,C)
    return f
VIGA,VIGAC='#4a2c18','#6e4526'
def viga(X,Y,Z):return mist(VIGA,VIGAC,np.clip(.5+.5*np.sin((X+Z)*.9+Y*1.3)*acaso(X+Z,Y,2),0,1))
def quartel():
    g=G(190,196,170,6);C=g.caixa
    C((-70,-4,-50),(70,8,50),pedra(ly=4,lx=12));C((-68,8,-48),(68,9,48),'#888b8f')
    C((-62,9,-42),(62,46,42),pedra())
    for x in(-62,56):
        for z in(-42,36):C((x-1,9,z-1),(x+7,46,z+7),pedra('#9c9fa2','#b9bbbb','#6c6f75',14,7))
    C((-66,46,-46),(66,50,46),viga);C((-64,50,-44),(64,84,44),reboco)
    # enxaimel na frente, atrás e dos lados
    for zf in(-45,44):
        for x in(-64,-40,-22,-3,18,36,58):C((x,50,zf),(x+6,84,zf+1.5),viga)
        C((-64,66,zf),(64,70,zf+1.5),viga);C((-66,80,zf-.5),(66,85,zf+2),viga)
        for x0,x1 in((-58,-41),(42,58),(-16,-3),(4,18)):
            for sg in(0,1):g.livre((x0,50,zf),(x1,66,zf+1.5),lambda X,Y,Z:abs((X-x0)/(x1-x0)-((Y-50)/16 if sg else 1-(Y-50)/16))<.12,viga)
    for xf in(-65,64):
        for z in(-44,-16,10,38):C((xf,50,z),(xf+1.5,84,z+6),viga)
        C((xf,66,-44),(xf+1.5,70,44),viga);C((xf-.5,80,-46),(xf+2,85,46),viga)
    def janela(x,y,z,l=12,a=14,flor=1):
        C((x-l/2-2,y-2,z),(x+l/2+2,y+a+2,z+3),viga);C((x-l/2,y,z+1),(x+l/2,y+a,z+3.5),lambda X,Y,Z:mist('#ff9a2e','#ffe08a',np.clip(1-abs(X-x)/l*1.6-abs(Y-y-a*.45)/a*.9,0,1)),LUZ);C((x-1,y,z+1),(x+1,y+a,z+4),VIGA);C((x-l/2,y+a/2-1,z+1),(x+l/2,y+a/2+1,z+4),VIGA)
        for s in(-1,1):C((min(x+s*(l/2+2),x+s*(l/2+8)),y-1,z),(max(x+s*(l/2+2),x+s*(l/2+8)),y+a+1,z+3),tabuas('#1c469f','#3f78d8',2,0))
        if flor:
            C((x-l/2-2,y-5,z),(x+l/2+2,y-2,z+6),tabuas(l=3));
            for i in range(int(l)+3):q=x-l/2-1+i;C((q,y-2,z+1),(q+1,y-1+int(acaso(i,x)*3),z+6),'#3f8a34');C((q,y-1+int(acaso(i,x)*3),z+2+i%3),(q+1,y+int(acaso(i,x)*3),z+4+i%3),('#e8473a','#ffd34a','#f2f0ea')[i%3])
    janela(-30.0,54,44,8,8,0);janela(30.0,54,44,8,8,0);janela(-50,53,44,8,10,0) if 0 else None
    janela(-42,20,42,12,15);janela(42,20,42,12,15)
    # telhado
    f=lambda k:lambda X,Y,Z:(abs(Z)<(136-k-Y)*1.02+.5*((Y%4)<2))&(abs(Z)>(136-k-Y)*1.02-6)&(Y>80)
    g.livre((-62,84,-46),(62,132,46),lambda X,Y,Z:abs(Z)<(132-Y)*1.0,reboco)
    g.livre((-74,78,-60),(74,137,60),f(0),lambda X,Y,Z:telha()(X,Y,Z))
    for xf in(-74,70):g.livre((xf,77,-62),(xf+4,139,62),lambda X,Y,Z:(abs(Z)<(138-Y)*1.02)&(abs(Z)>(138-Y)*1.02-7)&(Y>78),viga)
    C((-75,133,-3),(75,139,3),viga);[C((x,134,-3.6),(x+4,139.6,3.6),OURO,METAL) for x in(-75,-36,-2,32,71)]
    for xf in(-63.5,62):   # empena lateral
        for z in(-2,):C((xf,84,z),(xf+2,130,z+5),viga)
        C((xf,100,-30),(xf+2,104,30),viga);g.elip((xf+1,112,0.5),(2,6,6),'#ffc45a',LUZ);
    # mansarda no telhado
    C((-14,88,20),(14,112,48),reboco);[C((x,88,46),(x+4,112,49.5),viga) for x in(-14,10)];C((-14,88,46),(14,92,49.5),viga);janela(0,94,46.5,10,12,0)
    g.livre((-20,104,8),(20,130,54),lambda X,Y,Z:(abs(X)<(130-Y)*.92+.5*((Y%4)<2))&(abs(X)>(130-Y)*.92-5)&(Z<53),lambda X,Y,Z:telha()(X,Y,Z,Z));g.livre((-20,102,50),(20,132,54.5),lambda X,Y,Z:(abs(X)<(131-Y)*.92)&(abs(X)>(131-Y)*.92-5),viga);g.livre((-12,104,20),(12,128,49),lambda X,Y,Z:abs(X)<(126-Y)*.9,reboco)
    # porta em arco com degraus
    arco=lambda r,h:lambda X,Y,Z:((abs(X)<r)&(Y<h))|((X**2+(Y-h)**2)<r*r)
    g.livre((-18,9,40),(18,52,46),arco(16,30),pedra('#9c9fa2','#b9bbbb','#6c6f75',6,5));g.livre((-13,9,40),(13,46,47),arco(12,30),'#1a120c',modo='-');g.livre((-13,9,40),(13,46,44),arco(12,30),tabuas(l=4))
    for y in(16,30):C((-11,y,42),(11,y+2,45),ACOE,METAL);[C((x,y,42),(x+1,y+2,46),ACOC,METAL) for x in(-9,-5,4,8)]
    C((-1,9,42),(1,41,44.6),'#1a120c');[C((x,22,42),(x+2,26,46.4),OURO,METAL) for x in(-4,2)]
    for i in range(3):C((-20-i*2,-4,50),(20+i*2,8-i*3,54+i*5),pedra('#8c8f92','#a6a9ab','#5f6268',11,3))
    for s in(-1,1):   # tochas e estandartes
        C((s*22-1,28,42),(s*22+1,36,46),VIGA);C((s*22-2,34,43),(s*22+2,37,47),ACOE,METAL);g.elip((s*22,40,45),(2.6,5,2.6),'#ff8a1e',LUZ);g.elip((s*22,39,46),(1.4,3,1.8),'#ffe27a',LUZ)
    for x in(-12,):
        for s in(-1,1):
            c=s*18;C((c-7,44,47.5),(c+7,80,49),lambda X,Y,Z:mist(AZULE,AZUL,np.clip(.5+.5*np.sin(X*.8),0,1)));g.livre((c-7,38,47.5),(c+7,45,49),lambda X,Y,Z:Y>38+abs(abs(X-c)-0)*.0+(7-abs(X-c))*-.9+6.3-.3 if 0 else Y>44.5-(7-abs(X-c)),AZUL)
            C((c-8,79,46),(c+8,82,50),OURO,METAL);[C((q,44,47.5),(q+1,80,49.6),OURO,METAL) for q in(c-7,c+6)]
            for a in(-1,1):g.livre((c-6,52,47),(c+6,72,50.4),lambda X,Y,Z:(abs((X-c)*a-(Y-62)*.55)<1)&(abs(Y-62)<9),ACOC,METAL);g.livre((c-6,52,47),(c+6,72,50.4),lambda X,Y,Z:(abs((X-c)*a-(Y-62)*.55)<1)&(Y<57),OURO,METAL)
    # torre redonda
    T=(66,-22);g.torno(T,[-4,8,14],[29,27,24],pedra(ly=4,lx=12));g.torno(T,[14,96],[23,22],lambda X,Y,Z:pedra(lx=8)(np.arctan2(Z-T[1],X-T[0])*22,Y,0*Z));g.torno(T,[92,100,104],[22,28,28],pedra('#9c9fa2','#b9bbbb','#6c6f75',9,4))
    g.torno(T,[104,112],[28,28],pedra('#9c9fa2','#b9bbbb','#6c6f75',9,4),corta=lambda X,Y,Z:(np.floor((np.arctan2(Z-T[1],X-T[0])+pi)*22/2/pi)%2==0)&(np.hypot(X-T[0],Z-T[1])>23));g.torno(T,[104,124],[17,17],reboco)
    for a in range(8):x,z=T[0]+17*np.cos(a*pi/4),T[1]+17*np.sin(a*pi/4);C((x-2,104,z-2),(x+2,124,z+2),viga)
    for a in(0,1,2,3):x,z=T[0]+17*np.cos(a*pi/2+pi/8),T[1]+17*np.sin(a*pi/2+pi/8);g.elip((x,114,z),(4,5,4),'#ffc45a',LUZ,modo='pinta')
    g.torno(T,[120,124,140,168,180],[27,24,14,4,.5],lambda X,Y,Z:telha()(np.arctan2(Z-T[1],X-T[0])*np.maximum(np.hypot(X-T[0],Z-T[1]),3),Y,Z,np.arctan2(Z-T[1],X-T[0])*14));g.torno(T,[119,121.4],[28,27.6],viga);g.elip((T[0],180,T[1]),(2.4,2.4,2.4),OURO,METAL)
    for y in(30,58):
        for a in(.9,2.4,-.2):x,z=T[0]+22.6*np.cos(a),T[1]+22.6*np.sin(a);g.elip((x,y,z),(2.6,7,2.6),'#1b1c22',modo='pinta')
    # chaminé
    C((-50,96,-30),(-36,140,-16),pedra('#8a5a48','#a8705a','#5a3a30',7,4));C((-52,138,-32),(-34,143,-14),pedra('#9c9fa2','#b9bbbb','#6c6f75',9,4));C((-47,140,-27),(-39,145,-19),'#141414',modo='-')
    # pátio: barris, caixote, boneco de treino e suporte de lanças
    for x,z in((-60,60),(-49,62)):g.torno((x,z),[-4,4,12],[5,6.4,5],tabuas(l=3));[g.torno((x,z),[y,y+1.5],[6.2,6.2],ACOE,METAL) for y in(-2,8)]
    C((-60,-4,68),(-48,7,80),tabuas(l=4,vert=0));[C((a,-4,68.0),(a+2,7.6,80.6),VIGA) for a in(-60.5,-49)]
    C((42,14,60),(66,16,62),viga);[C((x,-4,60),(x+2,18,62),viga) for x in(42,64)]
    for i,x in enumerate((47,53,59)):C((x,-4,62),(x+1.4,34,63.4),VIGAC);g.livre((x-2,32,61),(x+4,44,65),lambda X,Y,Z,x=x:(abs(X-x-.7)<np.minimum((44-Y)*.4,2.6))&(abs(Z-62.7)<1),ACOC,METAL)
    return g
def arvore(s,tipo=0):
    g=G(70,120,70,3);rng=np.random.default_rng(s)
    if tipo==0:
        g.livre((-9,-3,-9),(9,44,9),lambda X,Y,Z:np.hypot(X-1.5*np.sin(Y*.09+s),Z)<4.4+5*np.exp(-(Y+3)*.16)+.5*np.sin(np.arctan2(Z,X)*5),tabuas('#4c3220','#7a5434',3))
        B=[(0,60,0,22,17)]+[(rng.uniform(-14,14),rng.uniform(44,72),rng.uniform(-14,14),rng.uniform(11,16),rng.uniform(9,12)) for _ in range(6)]
        for x,y,z,r,h in B:g.livre((x-r-3,y-h-3,z-r-3),(x+r+3,y+h+3,z+r+3),lambda X,Y,Z:((X-x)/r)**2+((Y-y)/h)**2+((Z-z)/r)**2<.72+.6*ruido(X+s*9,Y,Z,4),lambda X,Y,Z:mist(mist('#235a26','#3f8f34',np.clip((Y-40)/38,0,1)),'#9acb4a',np.clip((acaso(X/2,Y/2,Z/2)-.72)*2.4,0,1)*np.clip((Y-44)/24,0,1)),var=.06)
    else:
        g.torno((0,0),[-3,2,24],[6,4,3.4],tabuas('#43291a','#6a4528',3))
        for i in range(6):
            y=16+i*13;r=25-i*3.9;g.livre((-r-2,y,-r-2),(r+2,y+19,r+2),lambda X,Y,Z:np.hypot(X,Z)<(1-(Y-y)/19)*r*(.86+.16*np.sin(np.arctan2(Z,X)*9+i*2))+.8,lambda X,Y,Z:mist('#174534','#3c8a55',np.clip((Y-y)/19*.6+acaso(X,Y,Z)*.35,0,1)),var=.05)
    return g
def rocha(s):
    g=G(44,34,44,3);rng=np.random.default_rng(s)
    for i in range(4):
        x,z=rng.uniform(-9,9,2);r=rng.uniform(6,11);g.livre((x-r-2,-3,z-r-2),(x+r+2,r*1.5,z+r+2),lambda X,Y,Z:abs((X-x)/r)**2.4+abs((Y-1)/(r*1.1))**2.4+abs((Z-z)/r)**2.4<.8+.4*ruido(X,Y,Z+s*7,4),lambda X,Y,Z:np.where(((Y>r*.55)&(ruido(X,Y,Z,5)>.45))[...,None],H('#5f8f3c'),mist('#74777d','#a9acb0',np.clip(ruido(X,Y,Z,3)*.8+Y*.02,0,1))))
    return g
def ouro_():
    g=rocha(3);rng=np.random.default_rng(5)
    for i in range(9):x,z=rng.uniform(-11,11,2);h=rng.uniform(9,19);g.livre((x-5,-2,z-5),(x+5,h+2,z+5),lambda X,Y,Z:abs(X-x-(Y*.12*np.sign(x)))+abs(Z-z)<np.minimum(3.4,(h-Y)*.8),lambda X,Y,Z:mist('#b9741a','#f0b93a',np.clip(.4+.5*np.sign(X-x)*.6+Y*.02,0,1)),METAL)
    return g
if __name__=='__main__':
    q=quartel();q.malha(Malha(),.045).grava('1_quartel')
    for n,g,e in(('arvore0',arvore(1),.05),('arvore1',arvore(2),.05),('pinheiro',arvore(3,1),.05),('rocha',rocha(1),.045),('ouro',ouro_(),.05)):g.malha(Malha(),e).grava('1_'+n)
