# Estilo 2: blocos lisos com textura pixelada (uns 42 pontos de altura por pessoa; construções em blocos de 1 metro)
from nucleo import *
AZUL,AZULE,AZULC,NAVY,NAVYC='#2b62cf','#1b3f8f','#5b90ee','#222b4a','#33406a';OURO,OUROE,OUROC='#d99a2c','#8f5a14','#ffd873';ACO,ACOE,ACOC='#8f9ba6','#59646f','#cbd6de';COURO,COUROE,COUROC='#80502c','#4e2e17','#a87043';PELE,PELEE,PELEC='#dca07a','#b77753','#efbd98'
def pix(cores,s=0,liso=0):   # pontos sorteados entre os tons (mais do tom do meio)
    c=np.stack([H(q) for q in cores]);c=c*.58+c[len(c)//2]*.42
    return lambda X,Y,Z:c[np.clip((acaso(X+s*13,Y+s*7,Z+s*3)*len(c)).astype(int),0,len(c)-1)]
def bloco(g,a,b,cores,t=0,borda=1,s=0,modo='+'):   # bloco com luz em cima e à esquerda, sombra embaixo e à direita, como desenho pixelado
    a_,b_=np.array(a,float),np.array(b,float);f=pix(cores,s);e,c=H(cores[0])*.74,H(cores[-1])*1.10
    def cor(X,Y,Z):
        C=f(X,Y,Z)
        if borda:
            pe=(Y<a_[1]+1)|(X>b_[0]-1)&(abs(Z)>=0)&(Y<b_[1]-1)&(b_[0]-a_[0]>3);to=(Y>b_[1]-1);C=np.where(pe[...,None],C*.62+e*.38,C);C=np.where(to[...,None],C*.45+np.clip(c,0,1)*.55,C)
        return C
    return g.caixa(a,b,cor,t,modo,var=.0)
def arte(g,linhas,x,y,z0,z1,pal,t=0,espelho=0,costas=0):   # desenho por linhas; o canto de cima à esquerda fica em x,y
    for j,l in enumerate(linhas):
        l=l+l[::-1] if espelho else l
        for i,q in enumerate(l):
            if q in pal:c=pal[q];g.caixa((x+i,y-j-1,z0),(x+i+1,y-j,z1),c[0] if isinstance(c,tuple) else c,c[1] if isinstance(c,tuple) else t,var=.0)
TA=(AZULE,AZUL,AZUL,AZULC);TN=(NAVY,NAVY,NAVYC);TAC=(ACOE,ACO,ACO,ACOC);TC=(COUROE,COURO,COURO,COUROC);TP=(PELEE,PELE,PELE,PELE,PELEC);TOU=(OUROE,OURO,OURO,OUROC);TCA=('#2d333d','#363d49','#404855');CR=('#d8c8a0','#ece0c0','#f7efd8')
def malhinha(X,Y,Z):return np.where(((np.floor(X+Z)+np.floor(Y))%2>0)[...,None],H('#98a4ae'),H('#5c6771'))*(.92+.16*acaso(X,Y,Z))[...,None]
def recruta():
    P={};g=G(40,40,30,6);g.caixa((-6,14,-4),(6,28,4),malhinha,METAL,var=0);g.caixa((-4,28,-3),(4,30,3),malhinha,METAL,var=0)
    bloco(g,(-4,14,4),(4,27,5),TA);g.caixa((-4,14,4),(-3,27,5),OURO,METAL);g.caixa((3,14,4),(4,27,5),OURO,METAL);bloco(g,(-4,14,-5),(4,27,-4),TA)
    arte(g,[".#.","###","#.#","###","##.",".#."],-3,26,4,5,{'#':(OUROC,METAL)},espelho=1)
    bloco(g,(-7,13,-5),(7,16,5),TC);g.caixa((-2,13,5),(2,16,6),OURO,METAL);g.caixa((-1,14,5),(1,15,6),'#e23a34',CRISTAL);bloco(g,(4,10,3),(8,14,6),TC,s=2)
    for x0,x1,z0,z1 in((-6,6,3,5),(-6,6,-5,-3),(-7,-5,-4,4),(5,7,-4,4)):bloco(g,(x0,8,z0),(x1,13,z1),TA,s=3);g.caixa((x0,8,z0),(x1,9,z1),OURO,METAL)
    P['tronco']=(g,(0,14,0),None);P['pescoco']=(G(2,2,2),(0,29.5,0),'tronco')
    h=G(30,40,30,6);bloco(h,(-5,0,-5),(5,10,5),TP,borda=0);h.caixa((-3,-2,-3),(3,0,3),PELEE)
    arte(h,["bb..bb","wi..iw","......"],-3,7,5,5.01,{});F={'b':'#5a3420','w':'#f4f0ea','i':'#3a78c8','p':'#1c3f78','n':PELEC,'m':'#94503a','s':PELEE,'q':'#c98a66'}
    arte(h,["..........",".bbb..bbb.",".wip..piw.","qwis..siwq","....nn....","....nn....","..q.ss.q..","...mmmm...","...qnnq..."],-5,9,4,5,F)
    h.caixa((-1,2.99,5),(1,6,6),PELEC)
    h.caixa((-6,-1,-6),(6,8,4),malhinha,METAL,modo='novo',var=0);bloco(h,(-6,8,-6),(6,13,6),TAC,METAL);bloco(h,(-5,13,-5),(5,14,5),TAC,METAL);h.caixa((-7,7,-7),(7,9,7),lambda X,Y,Z:pix(TOU)(X,Y,Z),METAL,var=0);h.caixa((-5,7,-5),(5,8,5),PELE,modo='pinta');h.caixa((-1,8,-7),(1,15,7),OURO,METAL)
    h.caixa((-1,4,6),(1,9,7),ACOC,METAL)
    for z0,z1,y in((-1,3,20),(-4,-1,21),(-7,-4,20),(-9,-7,18)):bloco(h,(-1,15 if z0>-7 else 13,z0),(1,y,z1),TA,s=5)
    P['cabeca']=(h,(0,0,0),'pescoco')
    for s,l in((-1,'D'),(1,'E')):
        a=G(20,30,20,20);bloco(a,(-3,-8,-3),(3,1,3),TA);bloco(a,(-4,-2,-4),(4,3,4),TAC,METAL,s=2);a.caixa((-4,-3,-4),(4,-2,4),OURO,METAL);bloco(a,(-3,3,-3),(3,4,3),TAC,METAL);a.caixa((-1,4,-1),(1,5,1),'#e23a34',CRISTAL)
        b=G(24,30,24,22);bloco(b,(-3,-8,-3),(3,0,3),TAC,METAL,s=4);b.caixa((-3,-1,-3),(3,0,3),OURO,METAL);b.caixa((-3,-8,-3),(3,-7,3),OURO,METAL);b.caixa((-3,-5,-3),(3,-4,3),ACOE,METAL);bloco(b,(-3,-12,-3),(3,-8,3),TC,s=1)
        P['braco'+l]=(a,(s*9,26.4,0),'tronco');P['ante'+l]=(b,(0,-7.6,0),'braco'+l)
        c=G(20,30,20,20);bloco(c,(-3,-6,-3),(3,1,3),TCA,borda=0);k=G(20,30,26,20);bloco(k,(-3,-8,-3),(3,0,3),TAC,METAL,s=3);k.caixa((-3,-2,3),(3,1,4),ACOC,METAL);k.caixa((-3,0,-3),(3,1,3),OURO,METAL);k.caixa((-3,-5,-3),(3,-4,3),COUROE);bloco(k,(-3,-8,-3),(3,-5,6),TAC,METAL,s=6);k.caixa((-3,-6,4),(3,-5,5),OURO,METAL);k.caixa((-4,-9,-4),(4,-8,7),COUROE)
        P['perna'+l]=(c,(s*3.3,14,0),None);P['canela'+l]=(k,(0,-5,0),'perna'+l)
    e=G(16,40,8,8);arte(e,["....ab....","...aabb...","...aabb..."]+["...aabb..."]*11+["o..aabb..o","oooorroooo","....cc....","....dd....","....cc....","....oo...."],-5,18,-1,1,{'a':('#c4d0d8',METAL),'b':('#7f8c98',METAL),'o':(OURO,METAL),'r':('#e23a34',CRISTAL),'c':COURO,'d':COUROE});P['espada']=(e,(0,-10,0),'anteD')
    q=G(24,30,8,14);L=["oooooooo","obbbbbbb","obccbbbb","obcbbobo","obbbbooo","obbbooeo","obbbbooo","obbbbeoo","obbbbboo","obbbbbbo","obbbbbbb",".obbbbbb","..obbbbb","...oobbb",".....obb","......oo"]
    arte(q,L,-8,8,-1,1,{'o':(OURO,METAL),'b':AZUL,'c':AZULC,'e':OUROE},espelho=1);[q.caixa((x,-9,-1),(x+1,8,1),lambda X,Y,Z:q.c[tuple((np.stack([X,Y,Z],-1)+q.o-.5).astype(int).reshape(-1,3).T)].reshape(X.shape+(3,))*(.93+.12*acaso(X,Y,1))[...,None],0,'pinta',0) for x in range(-8,8)];arte(q,["ooo","ooo","ooo"],-3,1,1,1,{},espelho=1);P['escudo']=(q,(1.5,-7,4.4),'anteE');return P
def maga():
    P={};g=G(44,44,34,6)
    for i,(y0,y1,w,d) in enumerate(((1,6,9,7),(6,11,8,6),(11,15,7,5))):bloco(g,(-w,y0,-d),(w,y1,d),TA,borda=0,s=i)
    g.caixa((-9,1,-7),(9,2,7),OURO,METAL);bloco(g,(-6,15,-4),(6,28,4),TN,borda=0)
    for i,(y0,y1,w,d) in enumerate(((4,6,10,8),(6,11,9,7),(11,15,8,6))):
        for s in(-1,1):a,b=sorted((s*(4+(2-i)*.0),s*w));bloco(g,(a,y0,-d),(b,y1,d),TN,borda=0,s=i)
        bloco(g,(-4,y0,-d),(4,y1,-d+2),TN,borda=0,s=i)
    for s in(-1,1):
        for y0,y1,d in((4,6,8),(6,11,7),(11,15,6)):a,b=sorted((s*4,s*5));g.caixa((a,y0,d-1),(b,y1,d),OURO,METAL)
        a,b=sorted((s*4,s*10));g.caixa((a,4,-8),(b,5,8),OURO,METAL)
    for y0,y1,d in((3,6,9),(6,11,8),(11,15,7)):bloco(g,(-3,y0,d-2),(3,y1,d),CR,borda=0);g.caixa((-3,y0,d-1),(-2,y1,d),OURO,METAL);g.caixa((2,y0,d-1),(3,y1,d),OURO,METAL)
    g.caixa((-3,3,8),(3,4,9),OURO,METAL);arte(g,["..#","###","..#","..#"],-2,10,7,8,{'#':AZUL},espelho=0);arte(g,[".##.","####",".##.",".##."],-2,11,7,8,{'#':AZUL})
    bloco(g,(-7,15,-5),(7,18,5),TC);g.caixa((-2,15,5),(2,18,8),OURO,METAL);g.caixa((-1,16,7),(1,17,9),'#e23a34',CRISTAL);g.caixa((-5,26,4),(5,27,5),OURO,METAL);g.caixa((-2,25,4),(2,26,5),OURO,METAL);g.caixa((-1,23,4),(1,25,5.9),'#67ccff',CRISTAL);g.caixa((-4,28,-3),(4,30,3),NAVY)
    for y0,y1,z in((2,9,-10),(9,17,-8),(17,28,-6)):bloco(g,(-8 if y0<17 else -7,y0,z),(8 if y0<17 else 7,y1,z+2),('#161c34','#1c2442','#232d50'),borda=0);[g.caixa((x,y0,z),(x+1,y1,z+2),OURO,METAL) for x in((-8,7) if y0<17 else(-7,6))]
    g.caixa((-8,2,-10),(8,3,-8),OURO,METAL)
    for s in(-1,1):a,b=sorted((s*1,s*6));bloco(g,(a,0,4),(b,3,11),TC)
    P['tronco']=(g,(0,14,0),None);P['pescoco']=(G(2,2,2),(0,29.5,0),'tronco')
    h=G(34,50,34,18);bloco(h,(-5,0,-5),(5,10,5),TP,borda=0);h.caixa((-2,-2,-2),(2,0,2),PELEE);LO=['#a8742a','#d49f3e','#e8bd5a','#f7dc8c']
    fio=lambda X,Y,Z:np.stack([H(c) for c in LO])[np.clip((acaso(X,Z,3)*3.2+acaso(X,np.floor(Y/3),Z)*1.1).astype(int),0,3)]
    F={'b':'#a8742a','c':'#3a2018','w':'#f8f5f0','i':'#38a0e8','p':'#17609e','m':'#c4524a','r':'#e58a74','s':PELEE,'n':PELEC,'q':'#cf8f6c'}
    arte(h,["..........","..bb..bb..",".ccc..ccc.",".wip..piw.",".wii..iiw.",".rr....rr.",".r..ss..r.","....mm....","...qnnq..."],-5,10,4,5,F);h.caixa((-1,3.99,5),(1,5,6),PELEC)
    h.caixa((-6,8,-6),(6,12,6),fio,var=0);h.caixa((-5,12,-5),(5,13,5),fio,var=0);h.caixa((-7,-3,-6),(7,11,2),fio,modo='novo',var=0);h.caixa((-6,0,2),(-5,9,6),fio,var=0);h.caixa((5,0,2),(6,9,6),fio,var=0)
    h.livre((-7,-14,-7),(7,0,3),lambda X,Y,Z:(Y>-12+np.floor(acaso(X,Z,1)*5))&((abs(X)>5)|(Z<-3)),fio,var=0);h.caixa((-7,9,-7),(7,10,7),OURO,METAL);h.caixa((-5,9,-5),(5,10,5),PELE,modo='pinta');h.caixa((-1,9,6),(1,12,8),'#67ccff',CRISTAL)
    P['cabeca']=(h,(0,0,0),'pescoco')
    for s,l in((-1,'D'),(1,'E')):
        a=G(20,30,20,20);bloco(a,(-3,-8,-3),(3,1,3),TA,borda=0);bloco(a,(-4,-2,-4),(4,3,4),TN,s=2);a.caixa((-4,-3,-4),(4,-2,4),OURO,METAL)
        b=G(24,30,24,22);bloco(b,(-3,-5,-3),(3,1,3),TA,borda=0);bloco(b,(-4,-8,-4),(4,-4,4),TA,borda=0,s=1);b.caixa((-4,-9,-4),(4,-8,4),OURO,METAL);bloco(b,(-2,-13,-2),(2,-9,2),TP,borda=0)
        P['braco'+l]=(a,(s*8.6,26.4,0),'tronco');P['ante'+l]=(b,(0,-7.6,0),'braco'+l)
    c=G(16,80,16,30);bloco(c,(-1,-17,-1),(1,24,1),('#4e2c14','#74441f','#935d30'),borda=0);c.caixa((-1,-18,-1),(1,-15,1),ACO,METAL)
    for y in(-4,3,12,22):c.caixa((-2,y,-2),(2,y+1,2),OURO,METAL)
    c.caixa((-2,24,-2),(2,26,2),OURO,METAL)
    for x,z in((1,0),(-1,0),(0,1),(0,-1)):
        for y0,y1,r in((25,27,3),(27,33,4),(33,35,3)):
            A=(x*r-(1 if x<=0 else 0)-(0 if x else 0),y0,z*r-(1 if z<=0 else 0));A=np.array((x*r-(1 if x<0 else 0) if x else -1,y0,z*r-(1 if z<0 else 0) if z else -1));B=A+np.array((1 if x else 2,y1-y0,1 if z else 2));c.caixa(A,B,OURO,METAL)
    c.livre((-3,26,-3),(3,36,3),lambda X,Y,Z:np.maximum(abs(X),abs(Z))<np.minimum((Y-25)*.7,np.minimum(2.2,(36-Y)*.7)),lambda X,Y,Z:mist('#38a4f0','#d2f3ff',np.round(acaso(X,Y,Z)*3)/3),CRISTAL,var=0)
    P['cajado']=(c,(0,-11,0),'anteD');return P
PARADO_R={'bracoD':(6,0,-6),'anteD':(-18,0,0),'espada':(138,20,0),'bracoE':(4,0,12),'anteE':(-30,0,0),'escudo':(26,24,0),'pernaD':(0,-8,-3),'canelaD':(2,0,2),'pernaE':(-4,8,3),'canelaE':(6,0,-2),'cabeca':(2,8,0)}
ANDA_R={'tronco':(6,-6,0),'bracoD':(-28,0,-8),'anteD':(-60,0,0),'espada':(40,0,0),'bracoE':(-22,0,10),'anteE':(-66,-20,0),'escudo':(66,14,0),'pernaD':(-34,0,0),'canelaD':(22,0,0),'pernaE':(28,0,0),'canelaE':(26,0,0),'cabeca':(-2,6,0)}
GOLPE_R={'tronco':(10,20,0),'bracoD':(-140,0,-12),'anteD':(-34,0,0),'espada':(40,0,0),'bracoE':(-40,0,12),'anteE':(-52,-26,0),'escudo':(80,16,0),'pernaD':(22,0,-3),'canelaD':(14,0,0),'pernaE':(-36,0,3),'canelaE':(26,0,0),'cabeca':(-4,-12,0)}
PARADO_M={'bracoD':(-26,0,-14),'anteD':(-40,0,8),'cajado':(66,0,4),'bracoE':(4,0,10),'anteE':(-16,0,-6),'cabeca':(2,8,0)}
MAGIA_M={'tronco':(4,-12,0),'bracoD':(-24,0,-24),'anteD':(-52,0,10),'cajado':(72,0,6),'bracoE':(-80,0,12),'anteE':(-16,0,0),'cabeca':(-2,8,0)}
if __name__=='__main__':
    E=1.8/42;R=recruta();M_=maga()
    for n,P,q in(('2_recruta_parado',R,PARADO_R),('2_recruta_anda',R,ANDA_R),('2_recruta_golpe',R,GOLPE_R),('2_maga_parado',M_,PARADO_M),('2_maga_golpe',M_,MAGIA_M)):
        m=monta(P,q,E);y=min(a[:,1].min() for a in m.p)
        for a in m.p:a[:,1]-=y
        m.grava(n)
