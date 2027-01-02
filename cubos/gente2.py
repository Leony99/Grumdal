# Estilo 2 (blocos com textura pixelada): monta qualquer ficha
from estilo2 import *
from fichas import *
import sys,golpes
def T(n):return PAL[n]
def mt(n):return METAL if n in METAIS else 0
def fio(cor):
    L=[H(c) for c in PELO[cor]];return lambda X,Y,Z:np.stack(L)[np.clip((acaso(X,Z,3)*3.0+acaso(X,np.floor(Y/3),Z)*1.2).astype(int),0,3)]
def mat(g,a,b,n,s=0,borda=1,modo='+'):
    if n=='malha':g.caixa(a,b,malhinha,METAL,modo,var=0)
    else:bloco(g,a,b,T(n),mt(n),borda,s,modo)
def ouro(g,a,b):g.caixa(a,b,OURO,METAL,var=.03)
LEAO=[".#.","###","#.#","###","##.",".#."];CRUZ=["..#","..#","###","###","..#","..#","..#","..#"];SOL=["#.#",".##","###","###",".##","#.#"]
LEAOG=['#..#.','#####','.####','##e##','.####','.##e#','..###','..###','...##','....#']
def emblema(g,l,y,z0,z1,cor=OUROC):arte(g,l,-len(l[0]),y,z0,z1,{'#':(cor,METAL),'e':(OUROE,METAL)},espelho=1)
def capa2(g,n):
    for y0,y1,z,w in((4,10,-9,8),(10,18,-8,8),(18,28,-6,7)):mat(g,(-w,y0,z),(w,y1,z+2),n,y0,0);[ouro(g,(x,y0,z),(x+1,y1,z+2)) for x in(-w,w-1)]
    ouro(g,(-8,4,-9),(8,5,-7))
anda_manto=lambda o:o.get('ro') and not o.get('flutua')
def afina(P,r=1.6):   # perna debaixo do manto: só o pé tem a largura normal; o resto é fino, para não furar o pano
    for l in 'DE':
        for n,pe in(('perna',0),('canela',4)):
            g=P[n+l][0];i=np.argwhere(g.f)-g.o+.5;base=i[:,1].min()+pe if pe else -99;fora=(i[:,1]>base)&((abs(i[:,0])>r)|(abs(i[:,2])>r));g.f[tuple(np.round(i[fora]+g.o-.5).astype(int).T)]=False
def panos(g,w,d,q):   # manto que anda: a parte de baixo vira quatro panos presos na cintura (F frente, T trás; D e E), e cada um segue a sua perna
    barra=4 if q>11 else 3;sl,(X,Y_,Z)=g.lim((-54,-1,-44),(54,q,44));r={};f=g.f[sl];c=g.c[sl].copy();ti=g.t[sl].copy();baixo=f&(Y_<q-1)
    for n,lado in(('F',Z>0),('T',Z<0)):
        for l,m in(('D',X<0),('E',X>0)):
            a=G(110,60,90,40);pz=d if n=='F' else -d;pv=(0,q-1,pz);e=baixo&lado&m&(Y_>barra);sb,Pb=a.lim((-54,-1-pv[1],-44-pz),(54,q-pv[1],44-pz));i=np.argwhere(e);o_=np.round(np.array([X[e],Y_[e]-pv[1],Z[e]-pz]).T+a.o-.5).astype(int)
            a.f[tuple(o_.T)]=True;a.c[tuple(o_.T)]=c[e];a.t[tuple(o_.T)]=ti[e]
            k=e&(Y_<barra+1);k_=np.round(np.array([X[k],Y_[k]-pv[1],Z[k]-pz]).T+a.o-.5).astype(int);a.c[tuple(k_.T)]=H(OURO) if isinstance(OURO,str) else c[k];r['manto'+n+l]=(a,pv,'tronco')
    meio=baixo&(Y_>barra)&(abs(Z)<d+2);meio[1:]&=baixo[:-1];meio[:-1]&=baixo[1:];k=meio&(Y_<barra+1);g.c[sl][k]=H(OURO) if isinstance(OURO,str) else c[k];g.f[sl]=(f&~baixo)|meio;return r   # o miolo, um cubo mais estreito, fica parado e fecha a lateral como uma prega
def corpo2(o):
    P={};g=G(50,46,40,6);tr=o.get('tr')
    if o.get('ro'):
        n=o['ro']
        for i,(y0,y1,w,d) in enumerate(((1,6,9,7),(6,11,8,6),(11,16,7,5))):mat(g,(-w,y0,-d),(w,y1,d),n,i,0)
        ouro(g,(-9,1,-7),(9,2,7));mat(g,(-6,15,-4),(6,28,4),n,3,0)
        if o.get('es'):
            for y0,y1,d in((3,6,8),(6,11,7),(11,16,6)):mat(g,(-3,y0,d-2),(3,y1,d),o['es'][0],1,0);[ouro(g,(x,y0,d-1),(x+1,y1,d)) for x in(-3,2)]
            ouro(g,(-3,3,7),(3,4,8));emblema(g,[l[1:] for l in CRUZ],13,6,7,'#ffd873');emblema(g,[l[1:] for l in CRUZ[3:]],9,7,7.5)
    else:mat(g,(-6,14,-4),(6,28,4),tr)
    g.caixa((-4,28,-3),(4,30,3),malhinha if tr=='malha' else T(tr or o['ro'])[1],0,var=.04)
    if o.get('co'):
        n=o['co'];mat(g,(-7,15,-5),(7,28,-3),n)
        for s in(-1,1):a,b=sorted((s*2,s*7));mat(g,(a,15,-5),(b,28,5),n,s);a,b=sorted((s*2,s*3));mat(g,(a,15,4),(b,28,5),'couroclaro',3,0)
    if o.get('cor'):mat(g,(-6,16,-5),(6,25,5),o['cor']);[g.caixa((x,y,4),(x+1,y+1,5.9),'#e2cfa4') for y in(18,20,22) for x in(-2,1)];[g.caixa((x,y,4),(x+1,y+1,5.9),'#e2cfa4') for y in(19,21,23) for x in(-1,0)]
    if o.get('ta'):
        n=o['ta'][0];mat(g,(-4,14,4),(4,27,5),n);mat(g,(-4,14,-5),(4,27,-4),n);[ouro(g,(x,14,4),(x+1,27,5)) for x in(-4,3)];emblema(g,LEAO,26,4,5)
    if o.get('pe'):
        n=o['pe'];mat(g,(-6,21,-5),(6,28,5),n,2);mat(g,(-5,22,4),(5,27,6),n,4);mat(g,(-6,17,-5),(6,21,5),'acoesc' if n!='ouro' else 'aco',5);[ouro(g,(-6,y,-5),(6,y+1,5)) for y in(20,)];ouro(g,(-5,21,5),(5,22,6));ouro(g,(-1,22,5),(1,27,6.0));ouro(g,(-4,27,4),(4,28,6))
        if o.get('nucleo'):g.caixa((-2,22,5),(2,26,7),'#9fe6ff',CRISTAL);ouro(g,(-3,21,5),(3,22,7));ouro(g,(-3,26,5),(3,27,7))
    ci,fv=o['cinto'];mat(g,(-7,13,-5) if not o.get('ro') else (-8,15,-6),(7,16,5) if not o.get('ro') else (8,18,6),ci)
    if fv=='rubi':ouro(g,(-2,13,5),(2,16,6));g.caixa((-1,14,5),(1,15,6),'#e23a34',CRISTAL)
    if fv=='argola':g.caixa((-2,12,5),(2,16,6),ACO,METAL);g.caixa((-1,13,5),(1,15,6),COUROE)
    if not o.get('ro'):
        n,L=o['sa'];y0=13-L
        for x0,x1,z0,z1 in((-6,6,3,5),(-6,6,-5,-3),(-7,-5,-4,4),(5,7,-4,4)):mat(g,(x0,y0,z0),(x1,13,z1),n,3);(ouro if n!='creme' or o.get('pe') else lambda g,a,b:mat(g,a,b,'couroclaro',0,0))(g,(x0,y0,z0),(x1,y0+1,z1))
        mat(g,(3,10,4),(7,14,7),'couro',2)
        if o.get('av'):mat(g,(-3,y0-1,4),(3,14,6),o['av'],2)
        if o.get('ta2'):mat(g,(-3,y0-3,4),(3,13,6),o['ta2'],2);ouro(g,(-3,y0-3,4),(3,y0-2,6));emblema(g,SOL[1:5],y0+3,5,6)
    if o.get('ma'):
        n=o['ma'];mat(g,(-7,24,-6),(7,29,6),n);mat(g,(-6,29,-5),(6,30,5),n,2);ouro(g,(-7,23,-6),(7,24,6))
    if o.get('gola'):
        g.livre((-8,26,-7),(8,32,6),lambda X,Y,Z:(((abs(X)>4)|(Z<-3)|(Y<28))&(Y+acaso(X,Z)*2<31)&(Y-acaso(X,Z,4)*2>26)),lambda X,Y,Z:pix(T('pelo'))(X,Y,Z),var=0)
    if o.get('cp'):capa2(g,o['cp'])
    if o.get('aljava'):
        q=G(16,34,16,14);mat(q,(-3,-10,-2),(3,6,2),'couro');q.caixa((-3,4,-2),(3,6,2),COUROC);q.caixa((-3,-10,-2),(3,-8,2),COUROE)
        for x,z in((-2,-1),(0,0),(1,-1),(-1,1)):q.caixa((x,6,z),(x+1,9,z+1),'#c9a878');q.caixa((x,8,z),(x+1,11,z+1),('#f2efe6','#d8463a')[x%2])
        P['aljava']=(q,(1,21,-8),'tronco')
    if anda_manto(o):P.update(panos(g,6,4,14))
    P['tronco']=(g,(0,14,0),None);P['pescoco']=(G(2,2,2),(0,29.5,0),'tronco');return P
def cabeca2(o):
    h=G(40,56,40,18);pl=PELES[o['pele']];ch=o.get('chapeu');esc_,mei,cla=pl[0],pl[1],pl[3];f=lambda c:fio(c)
    if ch=='titan':
        mat(h,(-5,-1,-5),(5,11,5),'aco');mat(h,(-6,0,-6),(6,6,6),'acoesc',3);h.caixa((-4,6,4),(4,8,6),'#0c0f14',0,var=0);h.caixa((-3,6,4),(-1,7.9,5.5),'#aeeaff',LUZ,var=0);h.caixa((1,6,4),(3,7.9,5.5),'#aeeaff',LUZ,var=0);ouro(h,(-6,8,-6),(6,9,6));h.caixa((-5,8,-5),(5,9,5),OURO,METAL);ouro(h,(-1,0,5),(1,13,7));h.caixa((-1,6,5),(1,8,7),OURO,METAL);[h.caixa((x,y,5),(x+1,y+1,6),'#101318') for x in(-4,-2.0,1,3) for y in(2,4)]
        for s in(-1,1):
            for i,(x,y,l) in enumerate(((6,8,5),(7,10,5),(8,12,5),(9,14,4))):a,b=sorted((s*x,s*(x+1)));h.caixa((a,y,-3+i*-.0),(b,y+l,1),PELO['louro'][3-i%3] if 0 else ('#f0c050','#e0a63a','#f7dc8c','#d4962c')[i])
        return h
    bloco(h,(-5,0,-5),(5,10,5),pl,borda=0);h.caixa((-3,-2,-3),(3,0,3),esc_)
    if ch=='fechado':
        mat(h,(-6,-1,-6),(6,11,6),'aco');mat(h,(-5,11,-5),(5,12,5),'aco',2);h.caixa((-5,5,5),(5,7,6),'#0c0f14',var=0);ouro(h,(-6,7,-6),(6,8,6));h.caixa((-5,7,-5),(5,8,5),ACO,METAL);ouro(h,(-1,-1,5),(1,5,7));mat(h,(-4,0,5),(4,4,7),'aco',4);[h.caixa((x,y,6),(x+1,y+1,7),'#14171c',var=0) for x in(-3,-1,0,2) for y in(1,3)]
        for z0,z1,y in((2,5,14),(-2,2,16),(-6,-2,15),(-9,-6,12)):bloco(h,(-1,11 if z0>-6 else 6,z0),(1,y,z1),TA,s=5)
        return h
    def px(x0,x1,y0,y1,c,v=0.,l=(1,-1)):
        for s in l:a,b=sorted((s*x0,s*x1));h.caixa((a,y0,4),(b,y1,5),c,0,'pinta',var=v)
    cc=PELO[(o.get('cab') or('castanho',))[0]];sb=cc[1] if o.get('cab') else '#5a3420';ol=o['olho']
    px(2,4,5,7,'#f4f0ea');px(1,3,5,7,ol);px(1,2,5,6,'#16161c');px(1,4+(o.get('sob',1)>1),7,8,sb);px(3,5,3,5,mist(mei,'#d86a50',.28));px(1,4,4,5,mist(mei,esc_,.5))
    if o.get('sob',1)>1:px(4,5,6,7,sb)
    if o.get('rugas'):px(0,4,8,9,mist(mei,esc_,.8));px(3,4,4,5,esc_)
    b=o.get('boca');px(0,2,2,3,'#8f4c3a');
    if b=='sorriso':px(2,3,3,4,'#8f4c3a',l=(1,));px(0,1,2,3,'#f0e6dc')
    if b=='seria':px(2,3,1,2,'#a8634a')
    if o.get('cic'):s=o['cic'];px(3,4,3,9,'#e8b8a0',l=(s,));px(3,4,5,6,'#f4f0ea',l=(s,))
    w,al,pr=o['nariz'];h.caixa((-w/2,3,5),(w/2,3+al,5+pr),cla)
    ca,ba=o.get('cab'),o.get('barba')
    if ca and ch!='capuz':
        F=f(ca[0]);h.caixa((-6,8,-6),(6,12,6),F,var=0);h.caixa((-5,12,-5),(5,13,5),F,var=0);h.caixa((-6,2,-6),(6,9,-1),F,modo='novo',var=0);h.caixa((-6,5,-1),(6,9,2),F,modo='novo',var=0);h.livre((-6,6,4),(6,9,6),lambda X,Y,Z:(Z>5)&(Y>7+acaso(X,2)*1.6),F,var=0)
    if ch=='capuz':
        F=f(ca[0]);h.livre((-5,6,4),(5,10,6),lambda X,Y,Z:(Y>7.6-acaso(X,5)*2),F,var=0);h.livre((-7,-2,-7),(7,12,6),lambda X,Y,Z:((abs(X)>5)|(Y>10)|(Z<-5)),pix(TA),var=0);bloco(h,(-5,12,-6),(5,13,4),TA);bloco(h,(-4,8,-9),(4,12,-7),TA);h.livre((-7,-2,5),(7,12,7),lambda X,Y,Z:((abs(X)>5)|(Y>10))&((abs(X)<6)&(Y<11)|(Z<6)),OURO,METAL,var=.03);h.caixa((-7,-2,-7),(7,0,6),AZULE,modo='novo',var=.05)
    if ba:
        F=f(ba[0]);h.caixa((-6,0,-2),(6,5,3),F,modo='novo',var=0);h.livre((-6,-2,3),(6,5,7),lambda X,Y,Z:((Y<2)|(abs(X)>4)&(Y<5)|((Y>3)&(Y<4)&(abs(X)<4)))&((Z<6)|(abs(X)<4)),F,var=0);h.caixa((-4,3,5),(-1,4,7),F,var=0);h.caixa((1,3,5),(4,4,7),F,var=0);h.caixa((-2,2,4),(2,3,6),'#8f4c3a',modo='pinta',var=0)
        if ba[1]!='curta':h.caixa((-4,-4,1),(4,0,6),F,var=0)
        if ba[1]=='longa':h.caixa((-3,-9,2),(3,-4,6),F,var=0);h.caixa((-2,-12,3),(2,-9,6),F,var=0);h.caixa((-1,-14,3),(1,-12,5),F,var=0)
    if ch=='palha':
        F=lambda X,Y,Z:np.stack([H(c) for c in T('palha')])[np.clip((acaso(np.maximum(abs(X),abs(Z)),np.floor((X+Z)/2),Y)*4).astype(int),0,3)];h.livre((-11,10,-11),(11,12,11),lambda X,Y,Z:(abs(X)+abs(Z)<18)&(Y<11),F,var=0);h.caixa((-6,11,-6),(6,15,6),F,var=0);h.caixa((-5,15,-5),(5,16,5),F,var=0);h.caixa((-6,11,-6),(6,12.9,6),T('vermelho')[2],modo='pinta',var=.06)
    if ch=='elmo':
        h.caixa((-6,-1,-6),(6,8,4),malhinha,METAL,modo='novo',var=0);mat(h,(-6,8,-6),(6,13,6),'aco');mat(h,(-5,13,-5),(5,14,5),'aco');ouro(h,(-7,7.99,-7),(7,9,7));h.caixa((-1,9,-7),(1,15,7),OURO,METAL);h.caixa((-1,4,6),(1,9,7),ACOC,METAL);h.caixa((-1,5,5),(1,8,6),ACOC,METAL)
        for z0,z1,y in((-1,3,20),(-4,-1,21),(-7,-4,20),(-9,-7,18)):bloco(h,(-1,15 if z0>-7 else 13,z0),(1,y,z1),TA,s=5)
    return h
def membros2(o,P):
    for s,l in((-1,'D'),(1,'E')):
        a=G(24,34,24,20);mat(a,(-3,-8,-3),(3,1,3),o['mg']);om=o.get('om') or (o.get('ma') and 'ma')
        if om=='ma':mat(a,(-4,-3,-4),(4,3,4),o['ma'],2);ouro(a,(-4,-4,-4),(4,-3,4))
        elif om:mat(a,(-4,-2,-4),(4,3,4),om,2);ouro(a,(-4,-3,-4),(4,-2,4));mat(a,(-3,3,-3),(3,4,3),om);a.caixa((-1,4,-1),(1,5,1),'#e23a34',CRISTAL)
        b=G(24,34,24,24);n=o['an'];pe=PELES[o['pele']]
        if n=='pele':bloco(b,(-3,-8,-3),(3,0,3),pe,borda=0);mat(b,(-3,-1,-3),(3,0,3),o['mg'])
        else:
            mat(b,(-3,-8,-3),(3,0,3),n,4)
            if mt(n):ouro(b,(-3,-1,-3),(3,0,3));ouro(b,(-3,-8,-3),(3,-7,3));b.caixa((-3,-5,-3),(3,-4,3),ACOE,METAL)
            elif n=='couro':b.caixa((-3,-2,-3),(3,-1,3),COUROC);b.caixa((-3,-7,-3),(3,-6,3),COUROC)
        if o.get('boca_manga'):mat(b,(-4,-8,-4),(4,-4,4),n,1,0);ouro(b,(-4,-9,-4),(4,-8,4))
        (bloco(b,(-3,-12,-3),(3,-8,3),pe,borda=0) if o['mo']=='pele' else mat(b,(-3,-12,-3),(3,-8,3),o['mo'],1));P['braco'+l]=(a,(s*9,26.4,0),'tronco');P['ante'+l]=(b,(0,-7.6,0),'braco'+l)
    if not o.get('flutua'):pernas2(o,P)
    if anda_manto(o):afina(P)
def pernas2(o,P):
    for s,l in((-1,'D'),(1,'E')):
        ca=o.get('ca') or o['ro'];c=G(20,30,20,20);mat(c,(-3,-6,-3),(3,1,3),ca,0,0);k=G(20,30,26,20);bt=o.get('bo','couro')
        if mt(bt):mat(k,(-3,-8,-3),(3,0,3),bt,3);k.caixa((-3,-2,3),(3,1,4),ACOC,METAL);ouro(k,(-3,0,-3),(3,1,3));k.caixa((-3,-5,-3),(3,-4,3),COUROE);mat(k,(-3,-8,-3),(3,-5,6),bt,6);ouro(k,(-3,-6,4),(3,-5,5))
        else:mat(k,(-3,-3,-3),(3,1,3),ca,0,0);mat(k,(-3,-8,-3),(3,-1,3),bt,3);mat(k,(-4,-2,-4),(4,0,4),bt,2);k.caixa((-3,-4,-3),(3,-3,4),COUROC);ouro(k,(-1,-4.0,3),(1,-3,4));mat(k,(-3,-8,-3),(3,-5,6),bt,6)
        k.caixa((-4,-9,-4),(4,-8,7),'#2e1c10' if not mt(bt) else COUROE);P['perna'+l]=(c,(s*3.3,14,0),None);P['canela'+l]=(k,(0,-5,0),'perna'+l)
def cabo(g,y0,y1,r=1):bloco(g,(-r,y0,-r),(r,y1,r),T('madeira'),borda=0)
def arma2(n,o):
    g=G(44,110,24,40)
    if n=='espada':arte(g,["....ab....","...aabb...","...aabb..."]+["...aabb..."]*12+["o..aabb..o","oooorroooo","....cc....","....dd....","....cc....","....oo...."],-5,19,-1,1,{'a':('#c4d0d8',METAL),'b':('#7f8c98',METAL),'o':(OURO,METAL),'r':('#e23a34',CRISTAL),'c':COURO,'d':COUROE})
    elif n=='forcado':
        cabo(g,-15,24);g.caixa((-5,24,-1),(5,26,1),ACOE,METAL);[g.caixa((x,25,-1),(x+1,35,0),ACO,METAL) for x in(-5,-2,1,4)];ouro(g,(-1.0,22,-1),(1,24,1.0))
    elif n=='cajado_sol':
        cabo(g,-15,24);[ouro(g,(-2,y,-2),(2,y+1,2)) for y in(-4,3,20,23)];g.livre((-7,24,-1),(7,38,1),lambda X,Y,Z:(np.hypot(X,Y-31)<6.2)&(np.hypot(X,Y-31)>3.6),OURO,METAL);g.livre((-4,27,-1),(4,35,1),lambda X,Y,Z:np.hypot(X,Y-31)<3.7,'#fff0b8',LUZ,var=0)
        for i in range(8):a=i*pi/4;x,y=np.round(7.2*np.cos(a)),31+np.round(7.2*np.sin(a));ouro(g,(x-1,y-1,-1),(x+1,y+1,1))
    elif n in('martelo','martelo_g'):
        k=1 if n=='martelo' else 1.25;w,hh,d=int(8*k),int(4*k),int(4*k);y=14-hh;cabo(g,-12,y);[ouro(g,(-2,q,-2),(2,q+1,2)) for q in(-13,-4,3,y-hh-1)];mat(g,(-w,y-hh,-d),(w,y+hh,d),'acoesc');[ouro(g,(x,y-hh,-d),(x+2,y+hh,d)) for x in(-w,w-2)];ouro(g,(-2,y-hh,-d-0),(2,y+hh,d));[g.caixa((-1,y-1,z),(1,y+1,z+1),'#ffe9a0' if k==1 else '#8fdcff',CRISTAL) for z in(-d,d-1)]
    elif n=='lanca':
        cabo(g,-13,20);g.livre((-1,20,-1),(1,46,1),lambda X,Y,Z:True|(X>0),lambda X,Y,Z:mist('#eceae2',AZUL,((np.floor(Y+X*2)%8)<4)*1.),var=.04);ouro(g,(-3,4,-3),(3,6,3));ouro(g,(-2,6,-2),(2,8,2));g.caixa((-1,46,-1),(1,52,1),ACOC,METAL);ouro(g,(-2,44,-2),(2,46,2));arte(g,["bbbbbbbb..","bbbbbbbbb.","bbbbbbbbbb","bbbbbbbbb.","bbbbbbbb..","bbbbbb...."],1,43,0,1,{'b':AZUL})
    elif n=='estandarte':
        cabo(g,-16,56);ouro(g,(-2,55,-2),(2,57,2));g.caixa((-1,57,-1),(1,61,1),OUROC,METAL);cabo_=ouro(g,(-9,52,-1),(9,54,1));mat(g,(-8,28,1),(8,52,2),'azul',2,0);[ouro(g,(x,28,1),(x+1,52,2.0)) for x in(-8,7)];g.livre((-8,24,1),(8,28,2),lambda X,Y,Z:Y>28-(8-abs(X))*.5,OURO,METAL);emblema(g,LEAOG,49,2,3)
    elif n=='flecha':cabo(g,-3,13,.99) if 0 else g.caixa((0,-4,0),(1,13,1),'#c9a878');g.caixa((0,13,0),(1,15,1),ACOC,METAL);g.caixa((-1,-4,0),(2,-1,1),'#d8463a')
    elif n=='arco':
        for y in range(-15,16):
            z=int(round(4-abs(y)**1.7*.085));g.caixa((-1,y,z-1),(1,y+1,z+1),PAL['madeira'][(y//3)%3+1] if abs(y)>2 else COUROE)
        [ouro(g,(-1,y,int(round(4-abs(y)**1.7*.085))-1),(1,y+1,int(round(4-abs(y)**1.7*.085))+1)) for y in(-15,-3,3,15)];g.caixa((0,-14,-5),(1,15,-4),'#efe8d8')
    elif n in('escudo','escudo_o'):
        L=["oooooooo","obbbbbbb","obccbbbb","obcbbobo","obbbbooo","obbbooeo","obbbbooo","obbbbeoo","obbbbboo","obbbbbbo","obbbbbbb",".obbbbbb","..obbbbb","...oobbb",".....obb","......oo"];b=(AZUL,AZULC) if n=='escudo' else('#e8dfc8','#fff8e6');g=G(24,30,12,14);arte(g,L,-8,8,-1,1,{'o':(OURO,METAL),'b':b[0],'c':b[1],'e':OUROE},espelho=1)
    elif n=='escudo_t':
        g=G(24,40,12,18);mat(g,(-8,-14,-1),(8,14,1),'azul',2,0);[ouro(g,a,b) for a,b in(((-8,-14,-1),(-7,14,1)),((7,-14,-1),(8,14,1)),((-8,13,-1),(8,14,1)),((-8,-14,-1),(8,-13,1)))];emblema(g,LEAOG,5,1,2);[g.caixa((x,y,0),(x+1,y+1,2),OUROC,METAL) for x in(-7,6) for y in(-13,12)]
    return g
def pessoa2(o):
    P=corpo2(o);P['cabeca']=(cabeca2(o),(0,0,0),'pescoco');membros2(o,P)
    if o.get('D'):P['armaD']=(golpes.vira_arma(o['D'],arma2(o['D'],o)),(0,-10,0),'anteD')
    if o.get('E'):P['armaE']=(golpes.vira_arma(o['E'],arma2(o['E'],o)),(1.5,-8,7.4) if 'escudo' in o['E'] else (0,-10,0),'anteE')
    golpes.prepara(P,o);return P
def cavalo2(pelo=('#5f3a20','#74492a','#7f5230','#93633e')):
    P={};g=G(40,50,60,6);bloco(g,(-6,14,-14),(6,26,13),pelo,borda=0);mat(g,(-7,10,-15),(7,27,-3),'azul',1,0);mat(g,(-7,10,3),(7,27,13),'azul',2,0);mat(g,(-7,14,-3),(7,27,3),'azul',3,0)
    for a,b in(((-7,10,-15),(7,11,-3)),((-7,10,3),(7,11,13)),((-7,13,-3),(7,14,3))):ouro(g,a,b)
    for x in(-8,7):
        for z in(-9,8):
            for i,l in enumerate(LEAO):
                for j,q in enumerate(l+l[::-1]):
                    if q=='#':g.caixa((x,22-i,z-3+j),(x+1,23-i,z-2+j),OUROC,METAL)
    mat(g,(-5,27,-6),(5,29,4),'couro');mat(g,(-4,29,-7),(4,32,-5),'couro');ouro(g,(-5,27,-6),(5,27.99,-5))
    P['tronco']=(g,(0,20,0),None);n=G(24,40,30,8);bloco(n,(-3,-4,-5),(3,16,5),pelo,borda=0);n.caixa((-1,0,-7),(1,18,-4),fio('crina'),var=0);mat(n,(-4,-4,-5),(4,6,6),'azul',4,0);ouro(n,(-4,6,-5),(4,7,6));P['pesc']=(n,(0,24,11),'tronco')
    h=G(24,30,40,10);bloco(h,(-3,-4,-4),(3,4,5),pelo,borda=0);bloco(h,(-2,-4,5),(2,2,12),pelo,borda=0);h.caixa((-2,-4,10),(2,0,13),'#3a2418');mat(h,(-3,2,-3),(3,5,6),'aco');mat(h,(-2,2,6),(2,3,11),'aco');ouro(h,(-1,4,-3),(1,5.99,7));h.caixa((-1,5,3),(1,10,5),OUROC,METAL);[h.caixa((x,4,-4),(x+1,7,-2),pelo[1]) for x in(-3,2)];[h.caixa((x,0,2),(x+1,2,4),'#17120e') for x in(-4,3)];[h.caixa((x,-3,7),(x+1,-1,9),COURO) for x in(-3,2)];h.caixa((-1,4,-5),(1,7,-2),fio('crina'),var=0);P['cara']=(h,(0,16,1),'pesc')
    r=G(16,30,16,24);r.caixa((-2,-16,-3),(2,2,0),fio('crina'),var=0);P['rabo']=(r,(0,25,-14),'tronco')
    for i,(x,z) in enumerate(((-4,9),(4,9),(-4,-10),(4,-10))):
        k=G(16,30,16,22);bloco(k,(-2,-16,-2),(2,2,2),pelo,borda=0);k.caixa((-3,-17,-3),(3,-13,3),fio('crina'),var=0);k.caixa((-2,-18,-2),(2,-16,3),'#1d1714');P['pata%d'%i]=(k,(x,18,z),None)
    return P
CAV=dict(parado={'pesc':(26,0,0),'cara':(14,0,0),'rabo':(14,0,0),'pata0':(-4,0,0),'pata3':(4,0,0)},anda={'tronco':(-4,0,0),'pesc':(36,0,0),'cara':(8,0,0),'rabo':(42,0,0),'pata0':(-46,0,0),'pata1':(-20,0,0),'pata2':(40,0,0),'pata3':(24,0,0)},golpe={'tronco':(-12,0,0),'pesc':(30,0,0),'cara':(12,0,0),'rabo':(40,0,0),'pata0':(-60,0,0),'pata1':(-40,0,0),'pata2':(18,0,0),'pata3':(26,0,0)})
MONT=dict(parado={'bracoD':(-26,0,-16),'anteD':(-46,0,0),'armaD':(4,0,-4,W),'bracoE':(-30,0,4),'anteE':(-40,-10,0),'pernaD':(-62,0,-24),'canelaD':(62,0,18),'pernaE':(-62,0,24),'canelaE':(62,0,-18),'cabeca':(2,8,0)},anda={'tronco':(8,0,0),'bracoD':(-26,0,-16),'anteD':(-50,0,0),'armaD':(34,0,-4,W),'bracoE':(-30,0,4),'anteE':(-40,-10,0),'pernaD':(-62,0,-24),'canelaD':(62,0,18),'pernaE':(-62,0,24),'canelaE':(62,0,-18)},golpe={'tronco':(12,8,0),'bracoD':(-30,0,-16),'anteD':(-56,0,0),'armaD':(84,-4,0,W),'bracoE':(-30,0,4),'anteE':(-40,-10,0),'pernaD':(-62,0,-24),'canelaD':(62,0,18),'pernaE':(-62,0,24),'canelaE':(62,0,-18)})
def pena(c0,c1):return lambda X,Y,Z:mist(c0,c1,np.round(acaso(np.floor(X/2),np.floor((Y+(np.floor(X/2)%2)*1.5)/3),Z)*3)/3)
def grifo2():
    P={};PT=('#a87a42','#ba8a4e','#c39556','#d3a868');PB=('#d9d3c4','#e8e3d6','#f0ece2','#fdfbf4');g=G(44,50,60,6);bloco(g,(-6,14,-15),(6,25,2),PT,borda=0);g.caixa((-6,13,0),(6,27,13),pena(PB[0],PB[3]),var=0);g.caixa((-5,11,4),(5,14,12),pena(PB[0],PB[3]),var=0);mat(g,(-7,17,-9),(7,26,1),'azul',2,0);ouro(g,(-7,17,-9),(7,18,1));mat(g,(-4,26,-8),(4,28,0),'couro');P['tronco']=(g,(0,20,0),None)
    n=G(30,40,40,10);n.caixa((-4,-4,-4),(4,8,5),pena(PB[0],PB[3]),var=0);n.caixa((-4,6,-4),(4,14,6),pena(PB[1],PB[3]),var=0);n.caixa((-3,7,6),(3,12,9),'#e8a72e');n.caixa((-2,6,8),(2,11,12),'#f0b93c');n.caixa((-2,3,10),(2,8,12),'#c98618');n.caixa((-2,6,6),(2,7,10),'#9a5f14')
    for s in(-1,1):a,b=sorted((s*4,s*5));n.caixa((a,9,3),(b,12,5.99),'#ffc93c');a2,b2=sorted((s*4.0,s*5.0));n.caixa((a2,9,4),(b2,11,5.99),'#15120f',var=0);n.caixa((a,12,2),(b,13,6),PB[0]);a,b=sorted((s*2,s*4));n.caixa((a,14,-3),(b,19,-1),PB[1]);n.caixa((a,14,-1),(b,17,0),'#caa070')
    P['pesc']=(n,(0,24,11),'tronco')
    for s,l in((-1,'D'),(1,'E')):
        w=G(110,60,16,30);L=lambda X,Y,Z,s=s:(X*s>0)&(X*s<46)&(Y<6+np.sin(np.clip(X*s/46,0,1)*2.4)*9)&(Y>-6-14*np.sin(np.clip(X*s/46,0,1)*2.7)+((np.floor(X*s/5)%2)*2)+np.where(X*s>38,(X*s-38)*1.8,0));w.livre((-48,-26,-1),(48,20,1),L,lambda X,Y,Z,s=s:np.where((Y>1+np.sin(np.clip(X*s/46,0,1)*2.4)*7)[...,None],pix(PT)(X,Y,Z),np.where((Y>-7)[...,None],mist('#e0dacb','#ffffff',np.round(acaso(np.floor(X/3),np.floor(Y/3))*3)/3),mist('#8f7a5c','#b5a07e',np.round(acaso(np.floor(X/5),1)*3)/3)*np.where((X*s%5<1)[...,None],.75,1.))),var=.04);P['asa'+l]=(w,(s*5,24,3),'tronco')
    for i,(x,z,t) in enumerate(((-4,9,0),(4,9,0),(-4,-11,1),(4,-11,1))):
        k=G(16,30,20,22);bloco(k,(-2,-9,-3),(2,3,3),PT if t else PB,borda=0);bloco(k,(-2,-15,-1),(2,-9,2),PT if t else('#d99a2c','#e8ab38','#f0b93c'),borda=0);[k.caixa((q,-16,1),(q+1,-14,5),'#e8a72e' if not t else PT[2]) for q in((-2,0,1) if not t else(-2,-1,0,1))];[k.caixa((q,-16,5),(q+1,-15,6),'#2a211a') for q in(-2,1)];P['pata%d'%i]=(k,(x,16,z),None)
    r=G(16,40,16,30);bloco(r,(-1,-16,-1),(1,1,1),PT,borda=0);r.caixa((-2,-22,-2),(2,-16,2),'#6d4a28');P['rabo']=(r,(0,24,-15),'tronco');return P
GRF=dict(parado={'asaD':(-22,0,-34),'asaE':(-22,0,34),'pesc':(10,0,0),'rabo':(50,0,0)},anda={'tronco':(-4,0,0),'asaD':(-60,12,-26),'asaE':(-60,-12,26),'pesc':(18,0,0),'rabo':(70,0,0),'pata0':(-40,0,0),'pata1':(-30,0,0),'pata2':(50,0,0),'pata3':(60,0,0)},golpe={'tronco':(-14,0,0),'asaD':(-50,20,12),'asaE':(-50,-20,-12),'pesc':(24,0,0),'rabo':(60,0,0),'pata0':(-70,0,0),'pata1':(-56,0,0),'pata2':(40,0,0),'pata3':(50,0,0)})
def trabuco2():
    M=lambda g,a,b,s=0:g.caixa(a,b,__import__('predio2').f_tabua,var=0);P={};g=G(60,70,70,6);t='madeira'
    for s in(-1,1):
        a,b=sorted((s*8,s*12));mat(g,(a,6,-24),(b,10,24),t,1,0);a,b=sorted((s*8,s*11))
        for i in range(24):
            for q in(-1,1):z=q*(14-i*.55);g.caixa((a,10+i,z-2),(b,11+i,z+2),PAL[t][(i//3)%4])
        mat(g,(a-1,32,-4),(b+1,38,4),t,2,0);ouro(g,(a-1,34,-2) if s>0 else (a-1,34,-2),(b+1,36,2))
    for z in(-22,-2,18):mat(g,(-10,6,z),(10,9,z+4),t,z,0)
    g.caixa((-9,34,-1),(9,36,1),ACOE,METAL);mat(g,(-6,9,18),(6,14,24),'couro');[g.elip((x,16,21),(3,3,3),'#8b8e94') for x in(-3,3)];mat(g,(-13,20,-2),(-12,30,8),'azul',1,0);ouro(g,(-13,20,-2),(-12,21,8));mat(g,(12,20,-2),(13,30,8),'azul',1,0);ouro(g,(12,20,-2),(13,21,8));P['tronco']=(g,(0,8,0),None)
    b=G(30,40,120,20);mat(b,(-2,-2,-44),(2,2,16),t,0,0);[g_.caixa((-3,-3,z),(3,3,z+2),ACOE,METAL) for g_ in(b,) for z in(-30,-12,8)];mat(b,(-6,-14,10),(6,-3,20),'acoesc');[ouro(b,(-6,y,10),(6,y+1,20)) for y in(-14,-4)];b.caixa((-1,-3,12),(1,3,18),ACOE,METAL);mat(b,(-4,2,-46),(4,4,-38),'couro');b.elip((0,6,-42),(4,4,4),'#ff9a3a',LUZ,var=.2);P['alav']=(b,(0,35,0),'tronco')
    for i,(x,z) in enumerate(((-14,-16),(14,-16),(-14,16),(14,16))):
        r=G(12,24,24,12);r.livre((-2,-8,-8),(2,8,8),lambda X,Y,Z:np.hypot(Y,Z)<8,lambda X,Y,Z:np.where((np.hypot(Y,Z)>6)[...,None],H(PAL[t][0]),np.where(((abs(Y)<1)|(abs(Z)<1)|(np.hypot(Y,Z)<2.2))[...,None],H(PAL[t][3]),H(PAL[t][1]))),var=.06);r.caixa((-3,-1,-1),(3,1,1),ACOE,METAL);P['roda%d'%i]=(r,(x,8,z),None)
    return P
TRB=dict(parado={'alav':(-38,0,0)},anda={'alav':(-38,0,0),'roda0':(30,0,0),'roda1':(10,0,0)},golpe={'alav':(62,0,0)})
E2=1.8/42
def faz(nome,E=E2,p=pessoa2,cav=cavalo2,gri=grifo2,trb=trabuco2,red=0,pre='2',sela=(15,14)):
    if nome=='maga':
        import estilo2 as e2,leve
        P=e2.maga();P.update(panos(P['tronco'][0],6,4,14));pernas2(dict(ro='marinho'),P);afina(P);g,p,pai=P.pop('cajado');P['armaD']=(g,p,'anteD');ob=dict(D='cajado_maga',tipo='magia');Q,ex=golpes.tudo(P,ob);r=leve.salva('arquimaga',[(P,{k:(q,E2,(0,0,0)) for k,q in Q.items()})],extra=ex);print(nome,r[0],'tri',r[1]//1024,'KB');return
    o=HUM.get(nome);k=(o or {}).get('grande',1);PP=p(o) if o else None
    if nome in('grifo','cavaleiro'):B=(cav if nome=='cavaleiro' else gri)();ck=CAV if nome=='cavaleiro' else GRF;R=PP or p(HUM['cavaleiro'])
    if nome=='trabuco':B=trb()
    C={};ex=None;KS=('parado','anda','golpe')
    if nome in('grifo','cavaleiro'):Q,ex=golpes.tudo(R,HUM['cavaleiro']);KS=tuple(Q);ck={k:ck[k] if k in ck else ck['parado'] for k in KS}
    if PP and nome!='cavaleiro':Q,ex=golpes.tudo(PP,o);C={ps:[(PP,q,E*k,(0,0,0))] for ps,q in Q.items()};KS=()
    for ps in KS:
        if nome in('grifo','cavaleiro'):y=sela[0]*E*1.12;incl=ck[ps].get('tronco',(0,0,0))[0];C[ps]=[(B,ck[ps],E*1.12,(0,0,0)),(R,Q[ps],E*.92,(0,y+max(0,-incl)*.004,-.10-max(0,-incl)*.006))]
        elif nome=='trabuco':C[ps]=[(B,TRB[ps],E*1.15,(0,0,0))]
        else:
            break
    import leve
    r=leve.salva({'maga':'arquimaga'}.get(nome,nome),[(C['parado'][i][0],{k_:L[i][1:] for k_,L in C.items()}) for i in range(len(C['parado']))],extra=ex);print(nome,r[0],'tri',r[1]//1024,'KB')
if __name__=='__main__':
    import importlib
    for n in sys.argv[1:]:importlib.import_module('h_humanos').HEROIS[n]() if n in('marechal','arquimaga','paladino') else faz(n)   # os heróis ficam em h_humanos.py
