# Heróis dos Elfos
from herois import *
def copa(g,c,r,s=0):g.elip(c,r,lambda X,Y,Z:np.stack([H(q) for q in FO])[np.clip((acaso(X,Y,Z)*2.4+np.clip((Y-c[1])/r[1],-1,1)*.8+.8).astype(int),0,3)],var=0)   # folhagem lisa, bem mais leve
SYL_C=ef(cab=('gelo','longo',18),olho='#3a9ad8',cic=-1,sobc='#94d8ec',orelha=(10,.6,3));SEIVA=luz2('#5ce0a0','#e0ffe8');LUAR=luz2('#9adcff','#f4fcff')
def tronco_(g,P,r0,r1,s=0):traco(g,P,r0,r1,lambda X,Y,Z:np.stack([H(c) for c in CA])[np.clip((acaso(X+s,np.floor(Y/4),Z)*2.6+acaso(X,Y,Z+s)).astype(int),0,3)],var=0)
def galhada(h,k=1.,y=8,luz='#d8ffe0'):   # galhada larga de galhos vivos, com folhas e brotos acesos
    for s in(-1,1):
        L=[(s*3,y,-1),(s*9*k,y+7*k,-4),(s*17*k,y+13*k,-5),(s*20*k,y+24*k,-2),(s*16*k,y+33*k,2)];tronco_(h,L,2.2,.8)
        for a,b in(((s*9*k,y+7*k,-4),(s*13*k,y+5*k,5)),((s*14*k,y+11*k,-5),(s*10*k,y+22*k,-4)),((s*18*k,y+17*k,-4),(s*28*k,y+21*k,-2)),((s*20*k,y+24*k,-2),(s*27*k,y+31*k,1)),((s*10*k,y+22*k,-4),(s*6*k,y+28*k,-2))):tronco_(h,[a,b],1.4,.6)
        for i,(x,yy,z) in enumerate(((28,21,-2),(27,31,1),(16,34,2),(6,28,-2),(13,5,5),(20,15,-5))):
            h.elip((s*x*k,y+yy*k,z),(2.8,1.9,2.4),FO[1+i%3]);i in(1,3) and luz and h.caixa((s*x*k-1,y+yy*k+1.6,z-1),(s*x*k+1,y+yy*k+3.6,z+1),luz,LUZ,var=0)
def lanca_viva():
    g=G(70,160,50,48);tz=lambda y:1.5*np.sin(y*.12)
    for y in range(-24,42,3):g.caixa((round(tz(y))-1,y,-1),(round(tz(y))+1,y+3,1),CA[y//3%3+1],var=.05)
    for s in(-1,1):
        for z in(-1,1):tronco_(g,[(0,38,0),(s*7,44,z*3),(s*8,54,z*3),(s*2,62,0)],1.5,.6,z)
    g.elip((0,50,0),(4,5.4,4),SEIVA,LUZ,var=0);[copa(g,c,r,i) for i,(c,r) in enumerate((((-9,52,2),(4,3,3)),((9,46,-2),(4,3,3)),((4,61,0),(3,2.4,3)),((-3,24,1),(3,2,3)),((3,10,1),(2.6,1.8,2.6))))];return g
@heroi
def guardabosque():   # senhor da mata: cervo gigante da cintura para baixo, armadura de casca e galhada imensa
    def corpo_(g):
        mat(g,(-9,33,-20),(9,39,14),'folha',2,0);franja(g,(-9,29,-20),(9,34,14),'folha',4,2);[bloco(g,(-9,24+i,-16+i*9),(9,41,-9+i*9),CA,0,0,i) for i in range(3)];[copa(g,c,r,i) for i,(c,r) in enumerate((((-7,40,-12),(5,3,5)),((6,41,-4),(4,3,5)),((0,41,-17),(5,3,4))))];mat(g,(-9,21,-6),(9,30,4),'azul',1,0);ouro(g,(-10,20,-7),(10,21,5))
        for x,y,z in((-5,43,-9),(4,44,-14)):g.caixa((x-.5,y-1,z-.5),(x+.5,y+2,z+.5),'#e8dcc0');g.elip((x,y+2.4,z),(2.4,1.4,2.4),SEIVA,LUZ,var=0)
    C=dict(CERVO,W=8,H=15,L=20,Q=23,r=3,x=corpo_,corcova=1,rabo=lambda:rabo_peludo(PAL['creme'],8,3.2),xpata=lambda k,i,h:(franja(k,(-4,-h+2,-4),(4,-h+12,5),'pelob',4,i),i<2 and bloco(k,(-4,-7,2),(4,1,5),CA,0,0,i)))
    def cab(h):galhada(h,1.05);[h.caixa((x,8,5),(x+2,9.5,6.6),FO[2+x%2]) for x in range(-5,5,2)]
    def peito(g,F,Y):
        z=F['d']+1;[g.livre((-F['w']-2,0,-z-1),(F['w']+2,60,z+1.6),lambda X,Y_,Z:(abs(Y_-Y(8)-s*X*.7)<1.5)&(abs(Z)>z-1.4),pix(CA),var=0) for s in(-1,1)];joia(g,0,int(Y(8)),z+1,2,SEIVA,LUZ)
    F=dict(w=8,d=5,q=14,h=18,b=4,la=11,lf=9,lm=5,t=5,p=3,cz=1)
    o=dict(CERN,f=F,x=peito,manto=None,sa=('folha',5,1),colar=0,an='pele',munheca='marrom',semxale=1,c=dict(CERN['c'],barba=('laranja','trancas',14),cab=('laranja','longo',12),x=cab))
    R=pessoa(o);R['armaD']=(lanca_viva(),*R['armaD'][1:])
    for s,l in((-1,'D'),(1,'E')):
        a=R['braco'+l][0];[bloco(a,sorted2(s*(j-5),s*(j+7),3-j*3,7-j*3,-6,6)[0],sorted2(s*(j-5),s*(j+7),3-j*3,7-j*3,-6,6)[1],CA,0,1,j) for j in range(3)];[tronco_(a,[(s*x,6,z),(s*(x+3),12+b,z-1)],1.6,.6) for x,z,b in((1,-2,3),(5,1,0))];copa(a,(s*1,7.4,1),(5,2.4,5),s)
    B=fera(C);B.pop('pesc');B.pop('cara');[R.pop(q+l) for q in('perna','canela') for l in 'DE'];Q,ex=golpes.tudo(R,o);E=E2*1.04;K={}
    for ps in Q:b=ps if ps in('parado','anda') else 'parado';t=-min(0,FER[b].get('tronco',(0,0,0))[0]);K[ps]=[(B,FER[b],E,(0,0,0)),(R,{k:v for k,v in Q[ps].items() if 'perna' not in k and 'canela' not in k},E,(0,(22.5+t*.45)*E,14*E))]
    salva('guardabosque',K,ex)
def sorted2(x0,x1,y0,y1,z0,z1):return (min(x0,x1),y0,z0),(max(x0,x1),y1,z1)
def arco_lua():   # lua crescente de prata com corda de luz
    g=G(20,110,60,54);R=25
    g.livre((-.9,-30,-22),(1.0,30,16),lambda X,Y,Z:(np.hypot(Y,Z+17)<R+2.6-abs(Y)*.07)&(np.hypot(Y*1.04,Z+19)>R)&(Z>-13),lambda X,Y,Z:np.where((np.hypot(Y,Z+17)>R+1.0-abs(Y)*.07)[...,None],H('#f4fbff'),pix(('#8ea6bc','#b4c8da','#ccdcea'))(X,Y,Z)),METAL,var=.03)
    g.caixa((-2,-4,5),(2,4,10),COUROE);[ouro(g,(-2.4,y,4.6),(2.4,y+1,10.4)) for y in(-5,4)];[(ouro(g,(-2,s*13-1,1),(2,s*13+1,8)),g.elip((0,s*13,8),(1.6,2,1.6),LUAR,LUZ,var=0)) for s in(-1,1)];g.caixa((-.5,-25,-13),(.5,25,-12),LUAR,LUZ,var=0);return g
@heroi
def cacadora():   # esguia, de capuz e capa, sobre uma pantera branca de armadura de lua
    pl=PAL['pelob']
    def cara():
        h=cara_fera(pl,w=5,hh=8,d=4,foc=(3,-3,1,4),olho='#4fc0ff',luz=1,ore=(4,3),nariz='#c87a7a');mat(h,(-3,4,0),(3,6.4,6),'aco',1,0);h.livre((-4,4,4),(4,13,6),lambda X,Y,Z:(np.hypot(X,Y-9)<4)&(np.hypot(X,Y-10.4)>3),OUROC,METAL);[bx(h,s,(4,-2,-2),(6,1+i,2-i*2),pl[3]) for s in(-1,1) for i in range(2)];return h
    def corpo_(g):
        mat(g,(-7,19,-12),(7,31,1),'azul',2,0);[ouro(g,(-8,a,-13),(8,a+1,2)) for a in(18,)];[ouro(g,(-8,18,z),(8,31,z+1)) for z in(-13,1)]
        for s in(-1,1):[mx(g,s,(6,21-i*1.6,4+i*4),(8.6,31-i*2.2,8+i*4),'aco',i,0) for i in range(3)];[bx(g,s,(6,21-i*1.6,4+i*4),(9,22-i*1.6,8+i*4),OURO,METAL) for i in range(3)];[bx(g,s,(5.4,24-i%2*4,-17+i*2),(6.3,25.6-i%2*4,-15.6+i*2),'#8a98a8') for i in range(2)]
    def pata(k,i,h):mat(k,(-3,-h*.62,-3),(3,-h*.3,4),'aco',i,0);ouro(k,(-3,-h*.32,-3),(3,-h*.32+1,4.6))
    B=fera(dict(W=5,H=11,L=19,Q=18,r=2,pl=pl,ombro=1,corcova=1,pesc=(4,9,4),cara=cara,rabo=lambda:rabo_peludo(pl,24,2.2),x=corpo_,xpata=pata,xpesc=lambda n:(mat(n,(-5,1,-5),(5,5,5),'aco'),ouro(n,(-5,0,-5),(5,1,6)),joia(n,0,2,5.4,1,LUAR,LUZ))))
    def capuz(h):   # diadema de lua por cima do cabelo
        h.livre((-5,9,5),(5,17,7),lambda X,Y,Z:(np.hypot(X,Y-13)<4.4)&(np.hypot(X,Y-14.6)>3.3),OUROC,METAL);h.caixa((-1,12,5.4),(1,14,7),LUAR,LUZ,var=0);ouro(h,(-6,9,-6),(6,10,6.5))
    F=dict(w=4,d=3,q=16,h=14,b=2,la=9,lf=8,lm=3,t=7,p=2,cz=0)
    o=dict(SYL,f=F,tipo='montado',D='flecha',E='arco_e',cp=None,semxale=1,x=folhaco,an='couro',om=None,c=dict(SYL_C,x=capuz))
    R=pessoa(o);R['armaE']=(arco_lua(),*R['armaE'][1:]);capona(R,F,'azul',L=24,larg=6);[placas(R['braco'+l][0],s,2,'aco',2,1,LUAR,LUZ) for s,l in((-1,'D'),(1,'E'))]
    g=G(20,50,20,24);mat(g,(-3,-10,-2),(3,8,3),'couro',1,0);ouro(g,(-3,6,-2),(3,7,3));[(g.caixa((x,8,z),(x+1,13,z+1),'#e8dcc0'),g.caixa((x-.5,13,z-.5),(x+1.5,16,z+1.5),'#4a90d8')) for x,z in((-2,-1),(0,1),(1,-1))];R['aljava']=(g,(-3,F['q']+10,-F['d']-5),'tronco')
    Q,ex=golpes.tudo(R,o);E=E2*1.1;K={};co=golpes.Corpo(R,o)
    for k in('parado','anda'):Q[k]=golpes.montado(golpes.pose(co,{},(6,0,0) if k=='anda' else (0,0,0),(0,6,0),D=dict(m=(-1.1,-.75,.35),a=(150,0,0),fora=16),E=dict(m=(1.9,-.62,.34),a=(24,10,-10),fora=36)))
    for ps in Q:b=dict(FER[ps if ps in('parado','anda') else 'parado']);t=-min(0,b.get('tronco',(0,0,0))[0]);v=dict(Q[ps],capona=(30 if ps=='anda' else 16,0,0),aljava=(0,0,-24));K[ps]=[(B,b,E,(0,0,0)),(R,v,E,(0,(31-F['q']+t*.2)*E,(-5-t*.1)*E))]
    salva('cacadora',K,ex)
@heroi
def dragao_():   # ancião esmeralda: peito fundo dourado, chifres em coroa, crista de cristal e asas enormes
    pl=('#0e4a2a','#16683a','#208248','#46b070');ve=('#b89a48','#d8bc62','#ecd480','#fff0b0')
    def cara():
        h=cara_dragao(pl,ve,7,12,'#ffe23a',('#e8dcb0',1.9),cri=None);ES=luz2('#3ce08a','#d8ffe4')
        for s in(-1,1):
            traco(h,[(s*4,7,2),(s*8,15,-3),(s*8,25,-8),(s*4,32,-8)],2.2,.7,OUROC,METAL);traco(h,[(s*7,4,0),(s*13,8,-5),(s*16,15,-11)],1.8,.6,'#e8dcb0');traco(h,[(s*6,-3,3),(s*9,-8,1),(s*9,-13,-2)],1.5,.5,pl[3]);[traco(h,[(s*5,-5,7-i*3),(s*5,-10-i,5-i*3)],1.2,.4,ve[1]) for i in range(3)];traco(h,[(s*4,2,16),(s*8,0,20),(s*13,-3,19),(s*17,-1,15)],.9,.4,OUROC,METAL)
        joia(h,0,7,7,2,ES,LUZ);[cristal(h,(0,7,z),(0,12+b,z-3),1.3,ES) for z,b in((3,2),(0,5),(-3,3))];return h
    ES=luz2('#2cc878','#c8ffdc',3)
    def corpo_(g):
        mat(g,(-11,18,-6),(11,38,4),'azul',1,0);[ouro(g,(-12,17,z),(12,39,z+1)) for z in(-7,4)];ouro(g,(-12,17,-7),(12,18,5));g.elip((0,24,17),(8,10,7),lambda X,Y,Z:pix(ve)(X,Y,Z)*np.where((np.floor(Y)%4<1)[...,None],.8,1),var=0);joia(g,0,27,24,3,ES,LUZ)
        [cristal(g,(0,37,z),(0,43+b,z-4),2.0,ES) for z,b in((14,4),(8,7),(-10,7),(-15,4))]
    P=dragao(dict(pl=pl,ventre=ve,W=10,H=18,L=20,Q=16,r=4,pesc=(6,7,6),cauda=(10,6.4,6),esp='#5cf0a0',cara=cara,asa=lambda s:asa(s,66,48,('#0f5a34','#178048','#28a862','#6ee0a0'),pl[2],OUROC),x=corpo_,xpesc=lambda n:(ouro(n,(-8,-8,1),(8,8,3.4)),n.caixa((-7,-7,0),(7,7,4),0,modo='novo')),ponta=lambda n,z:[cristal(n,(0,0,z),(a,b,z-9),1.8,ES) for a,b in((0,0),(5,3),(-5,3),(0,7))]))
    q={k:dict(v,pesc5=(10,0,0)) for k,v in DRG.items()};E=E2*1.16;salva('dragao',{ps:[(P,q[ps],E,(0,0,0))] for ps in QUAIS},None)
HEROIS['dragao']=HEROIS.pop('dragao_')
if __name__=='__main__':roda_()
