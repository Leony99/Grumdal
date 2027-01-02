from r_goblins import *
CVT=dict(FIS['troll'],cv=16)
def tf(**k):   # nariz comprido e caído, presas curvas para fora, orelhas longas para baixo
    d=dict(dict(w=4,h=11,d=5,ye=6,to='amarelo',nariz=[(2,4,8,2),(2,3,6,4),(3,1,4,5)],queixo=(4,-2,3,2),by=0,boca='larga',sob=3,sobc='#1c3a40',orelha=(9,-.05,3),bochecha=0,pr=1.0),**k);x0=d.get('x');p=d['pr'];a=d.get('pra',1)
    def x(h):
        for s in(-1,1):
            if s<0 and d.get('quebrada'):traco(h,[(-3,0,7),(-6,-1,9)],1.4,1.2,OSSO[2]);ouro(h,(-8,-3,8),(-6,1,11));continue
            traco(h,[(s*3,0,7),(s*(4+2*p),-1,9),(s*(5+3*p),1+3*a,11),(s*(4.5+3*p),2+7*p*a,11)],1.5,.7,OSSO[2])
        x0 and x0(h)
    d['x']=x;return d
def cristap(h,cs,L=8,y=10):   # penas em leque na cabeça
    for i,t in enumerate(np.linspace(-1,1,7)):a=t*.95;[h.caixa((np.sin(a)*r-1+0,y+np.cos(a)*r,-3),(np.sin(a)*r+1,y+np.cos(a)*r+1.4,-2+0),(cs[i%len(cs)] if r<L-1 else '#f4ecd8'),var=.05) for r in np.arange(2,L+2-abs(t)*2,1)]
PNS=('#ffc21a','#e23a34','#2cae9a')
def lancas(P,o,F):
    g=G(30,80,20,30);mat(g,(-3,-10,-2),(3,6,2),'couro');[(g.caixa((x,4,z),(x+1,22+i*2,z+1),PAL['madeira'][2]),g.caixa((x-1,22+i*2,z),(x+2,28+i*2,z+1),OSSO[2]),g.caixa((x,20+i*2,z-1),(x+1,22+i*2,z),PNS[i])) for i,(x,z) in enumerate(((-3,0),(0,1),(2,-1)))];P['lancas']=(g,(2,F['q']+8,-F['d']-3),'tronco')
def pinta(cor,L=((2,11,5,12),(2,9,5,10),(1,4,4,5))):
    def f(g,F,Y):[bx(g,s,(a,Y(b),F['d']-1),(c,Y(d),F['d']+1),cor,modo='pinta',var=.04) for s in(-1,1) for a,b,c,d in L]
    return f
def capap(P,o,F):   # capa de penas
    g=G(60,70,30,60);w=F['w']+4
    for l in range(6):
        for x in range(-w,w,3):y=-l*5-((x+w)//3%2)*2;c=(PNS+('#2b62cf',))[(l+(x+w)//3)%4];g.caixa((x,y-6,-l*.8-1),(x+3,y,-l*.8+1),c,var=.08);g.caixa((x+1,y-6,-l*.8-1),(x+2,y-5,-l*.8+1),'#f4ecd8')
    P['capap']=(g,(0,F['q']+F['h'],-F['d']-1),'tronco')
def mascj(h):mascara(h,(0,6,7),8,15,'#8a5a30');cristap(h,PNS,14,14);[bx(h,s,(6,-8+i*0,7),(8,-4,9),PNS[i%3]) for s in(-1,1) for i in range(1)]
SAP=dict(ca='pele',bo='pele')
TROLLS=dict(
 lenhador=A(f=CVT,pele='troll',co='vermelho',cinto=('couro','argola'),sa=('couro',5),tanga=('azul',7,None),munheca='couro',D='machado_lenha',tipo='haste',**SAP,c=tf(cab=('laranja','curto'),barba=('laranja','cavanhaque',5),orelha=(8,-.1,3),pr=.6,sobc='#b84a10')),
 brigao=A(f=dict(CVT,w=7),pele='troll',forte=1,x=pinta('#e8e0c8'),colar=1,faixa='couro',cinto=('couro','argola'),sa=('trapo',5),tanga=('azul',7,None),munheca='couro',omE='pelo',D='machado_t',E='machado_t',tipo='duas',**SAP,c=tf(cab=('fogo','moicano',9),pr=1.3,brinco=1,pint=('risco','#e8e0c8'),sobc='#d8400c')),
 lanceiro=A(f=dict(CVT,w=5,q=18,t=9),pele='trollv',faixa='couro',cinto=('couro','argola'),sa=('palha',5),tanga=('azul',6,None),munheca='vermelho',D='lanca_t',tipo='haste',xp=lancas,**SAP,q=dict(golpe={'bracoD':(-140,0,-14),'anteD':(-30,0,0),'armaD':(74,0,0,W)}),c=tf(h=12,ye=7,cab=('turquesa','coque'),nariz=[(2,5,9,2),(2,3,7,4),(2,1,5,6),(2,0,3,6)],pr=.8,pra=.4,orelha=(11,.1,3),pint=('faixa','#e23a34'),sobc='#14786c')),
 vodu=A(f=CVT,pele='trollv',colar=1,x=pinta('#f4ecd8',((2,10,3,13),(4,10,5,13),(1,5,5,6),(1,3,4,4))),cinto=('couro','caveira'),sa=('palha',10,1),tanga=('azul',9,None),munheca='palha',om='folha',D='cajado_vodu',E='raio_v',tipo='magia',**SAP,c=tf(cab=('magenta','moicano',6),ch=[],pr=.7,x=lambda h:(mascara(h,(0,6,7),6,9,'#8a5a30'),cristap(h,PNS,7,12)))),
 rubro=A(f=dict(CVT,w=8,h=16,b=4,p=4),pele='trollr',forte=1,x=pinta('#e23a34',((2,11,6,13),(2,8,6,9),(1,4,5,5),(6,9,8,11))),faixa='couro',cinto=('couro','caveira'),sa=('couro',6),tanga=('azul',9,None),tw=4,munheca='couro',om='pelo',colar=1,D='machado_t',E='machado_t',tipo='duas',grande=1.16,**SAP,c=tf(w=5,cab=('vermelho','moicano',12),to='brilho',olho='#ff4a2a',pr=1.7,cic=1,pint=('mascara','#c8302a'),brinco=-1,sob=4,sobc='#8a1c10',orelha=(9,.15,4))),
 mascarado=A(f=CVT,pele='troll',colar=1,cinto=('couro','caveira'),sa=('palha',12,2),tanga=('azul',11,None),munheca='palha',om='folha',D='raio_v',E='raio_v',tipo='magia',grande=1.12,xp=capap,**SAP,q={k:{'bracoD':(-26,0,-40),'anteD':(-60,-16,0),'armaD':(0,0,0,W),'bracoE':(-26,0,40)} for k in('parado','anda')}|dict(golpe={'bracoD':(-96,0,-24),'anteD':(-10,0,0),'armaD':(0,0,0,W)}),c=tf(pr=1.0,x=mascj)),
 reitroll=A(f=dict(CVT,w=8,h=16,b=4,p=4,cv=12),pele='troll',forte=1,colar=1,x=pinta('#ffc21a',((2,11,6,12),(1,4,5,5))),gola='pelom',cinto=('ouro','rubi'),sa=('couro',7,1),tanga=('azul',11,'S'),tw=4,munheca='ouro',om='caveira',cp='azul',D='cetro_rei',tipo='haste',grande=1.28,**SAP,c=tf(w=5,cab=('branco','trancas',10),barba=('branco','cavanhaque',7),rugas=1,sob=4,sobc='#e8e9e8',pr=1.8,quebrada=1,orelha=(9,-.2,4),brinco=1,ch=[('tiara',OURO,RUB)],x=lambda h:cristap(h,('#ffc21a','#e23a34','#2b62cf'),11,11))))
PH=('#8f6c3e','#a88250','#b8925e','#d2b080')
def manchas(g):I=np.argwhere(g.f);P_=I+.5-g.o;m=ruido(P_[:,0]*1.+30,P_[:,1],P_[:,2],3.)>.66;I=I[m];g.c[tuple(I.T)]=g.c[tuple(I.T)]*.42
HIENA=dict(W=5,H=11,L=13,Q=12,r=2,pl=PH,ombro=1,corcova=4,felpa=.08,pesc=(4,9,5),plp=PH,cara=lambda:cara_fera(PH,w=5,hh=8,d=4,foc=(3,-3,1,5),olho='#ffd23c',ore=(4,4),claro=('#4a3426','#5a4030','#664a38','#7a5a46'),x=lambda h:(h.livre((-1,3,-6),(1,11,4),lambda X,Y,Z:Y<9-abs(Z)*.6+acaso(Z)*2,fio('fogo'),var=0),[h.caixa((x,-2,q),(x+1,-.4,q+1),'#f8f2e0') for x in(-4,3) for q in(5,7,9)])),rabo=lambda:rabo_peludo(PH,9,1.8,'#4a3426'),x=lambda g:(manchas(g),g.livre((-1,24,-4),(1,34,13),lambda X,Y,Z:Y<27+Z*.35+acaso(Z)*3,fio('fogo'),var=0),mat(g,(-6,14,-8),(6,23,0),'azul',1,0),ouro(g,(-6,14,-8),(6,15,0))),xpesc=lambda n:(manchas(n),mat(n,(-5,2,-6),(5,5,6),'couro'),[n.caixa((x,0,5),(x+1,2,7),c) for x,c in((-3,'#ffc21a'),(0,RUB),(2,'#2cae9a'))]),xpata=lambda k,i,h:manchas(k))
def totem():
    P={};f=T('madeira');g=G(80,110,60,8)
    for i,(y,w,cor) in enumerate(((10,11,'#8a5a30'),(30,10,'#7a4a28'),(50,9,'#8a5a30'))):
        g.livre((-w,y,-w+1),(w,y+20,w-1),lambda X,Y,Z,w=w:(abs(X)+abs(Z)<w*1.55),lambda X,Y,Z:pix(f)(np.floor(X),np.floor(Y/4),np.floor(Z)),var=.04);z=w-1;c=(('#2cae9a','#ffc21a','#e23a34'),('#e23a34','#ffc21a','#2b62cf'),('#ffc21a','#e23a34','#2cae9a'))[i]
        for s in(-1,1):bx(g,s,(2,y+10,z-1),(w-2,y+15,z+1),'#f4ecd8');bx(g,s,(3,y+11,z),(w-3,y+14,z+2),'#6dffb0',LUZ,var=0);bx(g,s,(1,y+15,z-1),(w-1,y+17,z+2),c[0]);bx(g,s,(w-2,y+4,z-1),(w,y+10,z+1),c[2])
        g.caixa((-2,y+7,z),(2,y+15,z+3),c[1]);g.caixa((-w+2,y+2,z-1),(w-2,y+6,z+1),'#3a1a14');[g.caixa((x,y+4 if (x//2)%2 else y+2,z),(x+2,y+6 if (x//2)%2 else y+4,z+2),'#f4ecd8') for x in range(-w+2,w-2,2)];g.livre((-w-1,y+18,-w),(w+1,y+20,w),lambda X,Y,Z,w=w:(abs(X)+abs(Z)<w*1.6),c[2],var=.05)
    for s in(-1,1):   # asas de madeira do topo
        for i in range(5):bx(g,s,(9+i*3,56-i*1.5,-2),(12+i*3,66+i*1.2,1),PNS[i%3]);bx(g,s,(9+i*3,55-i*1.5,-2),(12+i*3,57-i*1.5,1),f[0])
    cristap(g,PNS,12,68);mat(g,(-4,10,9),(4,18,12),'azul',1,0) if 0 else mat(g,(-12,28,-10),(12,30,10),'azul',1,0);folhagem(g,(-7,70,3),(4,2,3));P['tronco']=(g,(0,12,0),None)
    for s,l in((-1,'D'),(1,'E')):
        a=G(40,50,40,34);a.cap((0,0,0),(s*2,-13,0),3.6,3,PAL['madeira'][1]);b=G(50,60,50,40);mat(b,(-5,-16,-5),(5,-2,5),'madeira',2);mat(b,(-6,-7,-6),(6,-5,6),'azul',1,0);[b.caixa((x,-19,z),(x+3,-16,z+3),OSSO[1]) for x in(-5,-1,3) for z in(2,)];mascara(b,(0,-10,5),4,4.4,'x');P['braco'+l]=(a,(s*11,36,0),'tronco');P['ante'+l]=(b,(s*2,-12,0),'braco'+l);c=G(40,40,40,26);mat(c,(-5,-12,-5),(5,2,6),'madeira',3);[c.caixa((x,-12,6),(x+3,-9,9),OSSO[1]) for x in(-5,-1.0,3)];mat(c,(-6,-5,-6),(6,-3,7),'vermelho',1,0);P['perna'+l]=(c,(s*6,12,0),None)
    return P
SP=('#1a6a62','#248478','#309a8c','#56c0ae')
def asa_pena(s):   # asa de penas coloridas
    w=G(110,80,14,44);CO=('#1f8a7c','#ffc21a','#e23a34','#2cae9a')
    w.livre((-50,-38,-1),(50,24,1),lambda X,Y,Z:(X*s>0)&(X*s<48)&(Y<4+np.sin(np.clip(X*s/48,0,1)*2.3)*14)&(Y>-6-22*np.sin(np.clip(X*s/48,0,1)*2.6)+(np.floor(X*s/5)%2)*3+np.where(X*s>40,(X*s-40)*2,0)),lambda X,Y,Z:np.stack([H(q) for q in CO])[np.clip(((4+np.sin(np.clip(X*s/48,0,1)*2.3)*14-Y)/(9+0*X)).astype(int),0,3)]*np.where((np.floor(X*s)%5<1)[...,None],.76,1),var=.06);return w
def serpente():
    P=dragao(dict(pl=SP,ventre=('#d8b84a','#e8cc62','#f0d870','#fff0a0'),W=5,H=9,L=9,Q=16,r=2,sempata=1,pesc=(5,4.2,5),cauda=(10,4.4,6),esp='#ff7a2a',cara=lambda:cara_dragao(SP,('#e8cc62','#f0d870','#fff0a0'),5,8,'#ff5a2a',None),asa=asa_pena,ponta=lambda n,z:[n.caixa((x-1+0,-1,z-L_),(x+1,1,z),c) for x,L_,c in((-3,7,'#ffc21a'),(0,10,'#e23a34'),(3,7,'#ffc21a'))],x=lambda g:(mat(g,(-6,17,-4),(6,26,2),'azul',1,0),ouro(g,(-6,17,-4),(6,18,2)))))
    h=P['cara'][0];[[h.caixa((s*(5+r*.8)-1,1+t*r*.7,-3),(s*(5+r*.8)+1,2.6+t*r*.7,-1),PNS[i%3] if r<7 else '#f4ecd8') for r in range(0,9)] for s in(-1,1) for i,t in enumerate((-.5,.1,.7,1.3))];h.caixa((-1,-4,12),(1,-3,18),'#e23a34') ;return P
SRQ=dict(parado={**arco_('pesc',3,-34),'pesc3':(26,0,0),'pesc4':(38,0,0),'cara':(52,0,0),'rabo0':(-20,0,0),'rabo1':(-20,24,0),**{f'rabo{i}':(6,30,0) for i in range(2,10)},'asaD':(-10,20,-14),'asaE':(-10,-20,14)})
SRQ['anda']=dict(SRQ['parado'],**arco_('rabo',10,5,8),asaD=(-30,10,-30),asaE=(-30,-10,30));SRQ['golpe']=dict(SRQ['parado'],**arco_('pesc',3,-14),pesc3=(30,0,0),pesc4=(34,0,0),cara=(20,0,0),asaD=(-20,6,24),asaE=(-20,-6,-24))
TR=('#8a4a2a','#a45c36','#b46a40','#d08a5c')
def cara_tric():
    h=G(80,80,80,30);bloco(h,(-6,-6,-3),(6,5,8),TR,0,0);bloco(h,(-4,-6,8),(4,2,14),TR,0,0,2);bloco(h,(-2,-7,13),(2,1,18),OSSO,0,0);g=h;g.livre((-19,-9,-5),(19,20,-2),lambda X,Y,Z:np.hypot(X,(Y-2)*1.05)<17+(np.floor(np.arctan2(X,Y-2)*4)%2)*1.2,lambda X,Y,Z:np.where((np.hypot(X,(Y-2)*1.05)>14)[...,None],H(OSSO[1]),np.where(((np.hypot(X,(Y-2))>9)&(np.hypot(X,(Y-2))<11))[...,None],H('#2cae9a'),pix(TR)(X,Y,Z))),var=.04)
    for s in(-1,1):traco(h,[(s*4,5,4),(s*6,9,10),(s*7,13,20)],2.4,.7,OSSO[2]);bx(h,s,(5.2,0,3),(7,3,6),'#ffc21a');bx(h,s,(6,0,4),(7.1,3,5),'#1a120c');bx(h,s,(4,3,2),(7,4,7),TR[0]);[bx(h,s,(a,b,-2),(a+2,b+2,0),'#e23a34') for a,b in((8,6),(5,12))]
    traco(h,[(0,2,12),(0,6,15),(0,10,17)],1.9,.7,OSSO[2]);ouro(h,(-8,8,11),(-4,11,13)) if 0 else None;return h
TRIC=dict(W=9,H=16,L=18,Q=11,r=3,pl=TR,ombro=1,corcova=2,anca=1,ventre=PAL['creme'],pesc=(7,4,6),cara=cara_tric,rabo=lambda:(lambda g:(g.cap((0,0,0),(0,-20,0),5,1.4,TR[1]),g)[-1])(G(24,60,24,40)),garra=OSSO[0],x=lambda g:(mat(g,(-11,16,-12),(11,29,6),'azul',1,0),[ouro(g,a,b) for a,b in(((-11,16,-12),(11,17,6)),((-11,16,-12),(11,29,-11)),((-11,16,5),(11,29,6)))],[bx(g,s,(10.9,20+abs(z+3)//3*1,z),(12,22+abs(z+3)//3,z+2),PNS[i%3]) for s in(-1,1) for i,z in enumerate(range(-9,4,3))],[g.caixa((-1,28,z),(1,31+(z%2),z+2),OSSO[1]) for z in(-16,8,13)],mat(g,(-6,29,-10),(6,32,4),'couro'),[traco(g,[(s*5,31,-9),(s*6,42,-9)],1,1,PAL['madeira'][1]) for s in(-1,1)],[g.caixa((s*6-3,34,-9),(s*6+3,42,-8),PNS[(s+1)//2]) for s in(-1,1)]))
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]:
        if n in("rubro", "mascarado", "reitroll"):import herois,h_trolls;herois.HEROIS[n]();continue   # os heróis ficam em h_trolls.py
        if n in TROLLS:faz_pessoa(n,TROLLS[n])
        if n=='hiena':faz_fera(n,HIENA,None,E2*1.15)
        if n=='totem':maquina(n,totem(),{k:{a:b for a,b in v.items() if a[:6]!='canela'} for k,v in ENTQ.items()},E2*1.02)
        if n=='serpente':faz_fera(n,dict(P=serpente()),None,E2*1.1,q=SRQ)
        if n=='tricorne':faz_fera(n,TRIC,None,E2*1.25,q={k:dict(v,pesc=(70 if k!='golpe' else 78,0,0),cara=(-66 if k!='golpe' else -52,6,0),rabo=(62,0,0)) for k,v in FER.items()})
