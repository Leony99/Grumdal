from r_orcs import *
def cf(**k):return dict(dict(w=5,h=9,d=5,ye=4,pele='osso',to='oco',olho='#8cff9a',boca='dentes',by=1,bochecha=0,nariz=[],sob=0,x=lambda h:[bx(h,s,(4,0,-5),(5,2,5),0,modo='-') for s in(-1,1)]),**k)
def correntes(P,o,F):
    for l in 'DE':g=P['canela'+l][0];mat(g,(-F['p']-1,-F['q']+F['t']+3,-F['p']-1),(F['p']+1,-F['q']+F['t']+5,F['p']+1),'ferro',1,0)
    [g.caixa((4+i*1.5,-9+i%2,0),(6+i*1.5,-8+i%2,1.5),ACOE,METAL) for i in range(4)]
def barriga_cost(g,F,Y):
    d=F['d'];costura(g,[(-6+i,Y(12)-i*.7//1) for i in range(12)],d+1);[costura(g,[(-7+i,int(Y(5)-abs(i-7)*.4)) for i in range(14)],z) for z in(d+3,d+4)];g.caixa((4,Y(9),d-1),(8,Y(12),d+1),mist(PELES['carne'][1],'#c86a6a',.55),0,'pinta',var=.06)
def cab_aberr(h):mat(h,(1,6,-6),(7,11,6),'ferro',1);[h.caixa((x,y,6),(x+1,y+1,7),ACOC,METAL) for x in(2,5) for y in(7,9)];costura(h,[(-4+i,8-i%2) for i in range(5)],5);bx(h,-1,(1,4,4),(4,7,6),'#f4f0ea',modo='+');bx(h,-1,(2,5,5),(3,6,6.0),'#8a1a14')
def sem(h):mat(h,(-4,-1,-4),(4,2,4),'ferro');h.caixa((-3,1,-3),(3,2,3),'#0c100c',modo='pinta');chama(h,(0,1,0),4.4,20,FV)
def fantasmas(P,o,F):
    f=lambda X,Y,Z:mist('#8fd4e8','#f4ffff',np.round(acaso(X,Y,Z)*2)/2)
    for i,(x,y,z) in enumerate(((-17,44,-4),(15,52,-8),(18,20,4),(-16,14,6))):
        g=G(30,40,30,20);g.livre((-4,-10,-4),(4,7,4),lambda X,Y,Z:np.hypot(X+np.sin(Y*.5)*1.2*(Y<0),Z)<np.where(Y>2,np.sqrt(np.clip(18-(Y-2)**2,0,99)),3.4+Y*.22),f,LUZ if 0 else CRISTAL,var=0);[g.caixa((q,2,2),(q+1.5,4,5),'#0f1c24',modo='pinta',var=0) for q in(-2.5,1)];g.caixa((-1,-1,2),(1,1,5),'#0f1c24',modo='pinta',var=0);traco(g,[(-3,0,1),(-6,-1,4)],1,.7,f,CRISTAL,sim=1);P[f'fant{i}']=(g,(x,y-F['q'],z),'tronco')
def cristais_om(a,s):[traco(a,[(s*x,3,z),(s*(x+1.5),3+h_,z)],1.5,.6,lambda X,Y,Z:mist('#8edcf0','#f0ffff',np.round(acaso(X,Y,Z)*2)/2),CRISTAL,var=0) for x,z,h_ in((0,-2,7),(2.5,1,6),(-1,2,4))]
def coroa_gelo(h):[traco(h,[(x,8,z),(x*1.12,9+q,z*1.12)],1.3,.5,lambda X,Y,Z:mist('#8edcf0','#f0ffff',np.round(acaso(X,Y,Z)*2)/2),CRISTAL,var=0) for x,z,q in((-5,5,6),(0,6,10),(5,5,6),(-6,0,8),(6,0,8),(-5,-5,6),(5,-5,6),(0,-6,8))];mat(h,(-6,7,-6),(6,9,6),'aco',1,0);h.caixa((-5,0,-5),(5,9,5),0,modo='pinta') if 0 else None
MORTOS=dict(
 coveiro=A(f=dict(FIS['humano'],cv=10,cz=2),pele='morto',tr='cinza',co='couro',cinto=('couro','argola'),sa=('marinho',5),tanga=('azul',7,None),mg='cinza',an='cinza',mo='pele',gola='pelo',ca='preto',bo='couro',D='pa',E='lampiao',tipo='haste',q=dict(parado={'armaE':(0,0,0,W)},anda={'armaE':(0,0,0,W)},golpe={'armaE':(0,0,0,W)}),c=dict(cab=('branco','lados'),ch=[('cartola',)],to='fenda',olho='#f4d23c',nariz=[(2,2,6,3)],boca='larga',by=1,sob=3,sobc='#c4c6c6',rugas=1,bochecha='#5a6a50',orelha=(2,0,3))),
 esqueleto=A(f='osso',pele='osso',ossos=1,faixa='couro',cinto=('couro','argola'),sa=('trapo',5),tanga=('azul',7,None),munheca='couro',omD='aco',D='espada_o',E='escudo_caveira',tipo='lamina',grande=1.03,c=cf(ch=[('elmo','ferro')])),
 carnical=A(f=dict(FIS['orc'],w=6,q=13,b=3,cv=20,cz=4),pele='mortocl',forte=1,colar=1,cinto=('couro','caveira'),sa=('trapo',5),tanga=('azul',5,None),garra='#2a2420',tipo='punho',xp=correntes,x=lambda g,F,Y:costura(g,[(-3+i,Y(12)-i) for i in range(8)],F['d']+1),c=dict(w=5,h=9,ye=5,cab=('branco','lados'),sobc='#8a8270',to='fenda',olho='#ff5a2a',nariz=[(2,4,5,1)],queixo=(5,-3,2,2),boca='dentes',by=0,presas=[(3,0,3,1)],orelha=(5,.9,3),bochecha='#7a6f60',sob=3)),
 necromante=A(f='humano',pele='morto',ro='preto',ro2='azul',manto='preto',om='caveira',cinto=('couro','caveira'),tanga=('marinho',9,'X'),mg='preto',an='preto',boca_manga=1,mo='pele',D='cajado_cav',E='raio_v',tipo='magia',c=dict(ch=[('capuz','preto')],barba=('branco','longa',9),to='brilho',olho='#8cff9a',nariz=[(2,3,6,1)],sob=1,bochecha='#5a6a50')),
 aberracao=A(f=dict(FIS['ogro'],cv=6),pele='carne',forte=1,barriga=4,faixa='couro',cinto=('couro','argola'),sa=('couro',6),munheca='couro',omE='couro',ca='marrom',bo='couro',D='cutelo',E='corrente',tipo='duas',grande=1.2,q=dict(parado={'armaE':(0,0,0,W)},anda={'armaE':(20,0,0,W)},golpe={'armaE':(-40,0,0,W)}),x=barriga_cost,c=dict(w=5,h=9,ye=4,to='cego',nariz=[(2,3,4,1)],queixo=(6,-2,2,2),boca='dentes',by=0,sob=0,x=cab_aberr,bochecha=0,orelha=(1,0,3))),
 semcabeca=A(f=dict(FIS['humano'],w=7,h=15),pele='osso',tr='malha',pe='preto',pe2='ferro',cinto=('couro','caveira'),sa=('marinho',6,1),tanga=('azul',9,'X'),mg='malha',an='ferro',mo='preto',om='espinho',cp='azul',ca='ferro',bo='aco',D='espada_g',E='elmo_mao',tipo='magia',grande=1.2,q=dict(parado={'bracoD':(6,0,-10),'anteD':(-20,0,0),'armaD':(170,0,0,W)},golpe={**POSES['lamina']['golpe'],'bracoE':(-40,0,30),'anteE':(-60,0,0),'armaE':(0,0,0,W)}),c=dict(sem=1,x=sem)),
 dama=A(f=dict(FIS['humano'],w=5,h=14,b=2,d=3),pele='fantasma',ro='gelo',ro2='azul',flutua=1,cinto=('aco','esm'),mg='azul',an='gelo',boca_manga=1,mo='pele',D='raio_g',E='raio_g',tipo='magia',grande=1.14,xp=fantasmas,q={k:{'bracoD':(-26,0,-34),'anteD':(-64,-16,0),'armaD':(0,0,0,W)} for k in('parado','anda')}|dict(golpe={'bracoD':(-96,0,-14),'anteD':(-10,0,0),'armaD':(0,0,0,W)}),c=dict(cab=('branco','longo',16),ch=[('coroa',AZG,ACO)],to='brilho',olho='#a8f0ff',nariz=[(2,3,5,1)],sob=1,sobc='#8ab0bc',boca='labio',bc='#5a8aa8',bochecha=0)),
 lich=A(f=dict(FIS['humano'],w=7,h=15),pele='osso',tr='marinho',pe='ferro',pe2='preto',gola='pelob',cinto=('couro','caveira'),ro=None,sa=('marinho',10,2),tanga=('azul',12,'Y'),mg='marinho',an='ferro',mo='pele',om='aco',ombro_x=cristais_om,cp='azul',ca='preto',bo='aco',D='cajado_gelo',E='raio_g',tipo='magia',grande=1.2,c=cf(olho='#a8f4ff',barba=('gelo','cavanhaque',4),x=coroa_gelo)))
def morcego():
    P={};pl=('#4a2a3a','#643a4c','#74465a','#98687c');g=G(40,50,40,20);g.elip((0,0,0),(5.5,7,5),pix(pl),var=0);g.livre((-5,0,-4),(5,7,6),lambda X,Y,Z:np.hypot(X,Y-2)<4.6,lambda X,Y,Z:pix(PAL['pelom'][2:]+('#c8a08a',))(X,np.floor(Y/2),Z),modo='pinta',var=0);felpa(g,.2);mat(g,(-6,-3,-5),(6,-1,6),'azul',1,0);[g.caixa((s*2-1,-10,0),(s*2+1,-5,2),pl[0]) for s in(-1,1)];[g.caixa((s*2+q,-12,1),(s*2+q+.9,-9,3),'#2a1c1c') for s in(-1,1) for q in(-1,0.2)];P['tronco']=(g,(0,0,0),None)
    h=G(40,50,40,14);bloco(h,(-5,-3,-4),(5,5,5),pl,0,0);bloco(h,(-2,-2,5),(2,1,7),pl[2:]+('#c8a08a',),0,0);h.caixa((-1,0,7),(1,1,8),'#1a1012')
    for s in(-1,1):bx(h,s,(1.5,1,4),(4,3,5.6),'#ff2a1a',LUZ,var=0);bx(h,s,(1,3,4),(5,4,6),pl[0]);bx(h,s,(.6,-4,5.4),(1.6,-1.9,6.6),'#fff8ea');[bx(h,s,(2.0+i*.25,5+i,-1),(5.6-i*.3,6+i,1),pl[1]) for i in range(8)];[bx(h,s,(2.9+i*.2,5+i,0),(4.7-i*.3,6+i,1.0),'#c87a7a',modo='pinta') for i in range(6)]
    felpa(h,.08);P['cara']=(h,(0,7,1),'tronco')
    for s,l in((-1,'D'),(1,'E')):P['asa'+l]=(asa(s,30,24,('#5a1c26','#74283200'[:7],'#8a323e','#a84a54'),'#3a2230'),(s*4,3,-2),'tronco')
    return P
def lancaossos():
    P={};f=T('osso');g=G(70,80,100,6)
    for s in(-1,1):
        traco(g,[(s*8,8,-24),(s*8,8,22)],2,2,f[2]);[(traco(g,[(s*2,8,z),(s*10,12,z),(s*11,19,z),(s*7,23,z)],1.4,.8,f[2])) for z in(-20,-15,-10,-5)];traco(g,[(s*9,8,-8),(s*8,24,0),(s*8,38,2)],2.2,1.6,f[2]);traco(g,[(s*9,8,12),(s*8,24,4)],2,1.6,f[1]);caveira(g,s*8,42,2,2);mx(g,s,(10,20,-2),(11,32,8),'azul',1,0)
    for z in(-22,-2,16):traco(g,[(-8,8,z),(8,8,z)],1.6,1.6,f[1])
    mat(g,(-10,34,0),(10,37,4),'carmim',1,0);h=G(60,60,60,20);pele(h,(-8,-4,-7),(8,8,8),f);pele(h,(-6,-9,0),(6,-4,10),f,2);[bx(h,s,(2,0,6),(6,4,8.1),'#120e0c',modo='pinta',var=0) for s in(-1,1)];[bx(h,s,(3,1,7),(5,3,8.6),FV[1],LUZ,var=0) for s in(-1,1)];h.caixa((-1,-3,7),(1,-1,8),'#120e0c',modo='pinta');[h.caixa((x,-9,9),(x+1,-6,10),'#4a3c2c',modo='pinta') for x in(-5,-3,-1,1,3)];[traco(h,[(s*7,5,0),(s*14,7,2),(s*17,14,5)],2.6,.8,f[2]) for s in(-1,1)];P['craneo']=(h,(0,14,28),'tronco');P['tronco']=(g,(0,8,0),None)
    b=G(30,50,110,20);traco(b,[(0,0,-38),(0,0,14)],2,2.4,f[2]);[b.caixa((-3,-3,z),(3,3,z+2),f[1]) for z in range(-34,12,7)];mat(b,(-6,2,-42),(6,4,-32),'osso');chama(b,(0,4,-37),4.4,12,FV);pele(b,(-6,-10,8),(6,0,18),f,3);P['alav']=(b,(0,36,2),'tronco')
    for i,(x,z) in enumerate(((-15,-16),(15,-16),(-15,14),(15,14))):P['roda%d'%i]=(roda(9,1.6,'osso','couro',8,'ferro'),(x,9,z),None)
    return P
def dracolich():
    return dragao(dict(pl=PAL['osso'],W=6,H=12,L=14,Q=13,r=2,ossos=1,pesc=(5,3.4,6),cauda=(8,3.4,6),cara=lambda:cara_dragao(PAL['osso'],PAL['osso'],5,10,'#7ce8ff',(OSSO[0],1.3),1),asa=lambda s:asa(s,46,34,('#2a3440','#36424e','#42505e','#5a6a78'),'osso',fur=3),x=lambda g:(mat(g,(-7,24,-6),(7,26,4),'azul',1,0),mx(g,1,(6,16,-6),(8,26,4),'azul',2,0),mx(g,-1,(6,16,-6),(8,26,4),'azul',2,0),[traco(g,[(x,25,-10+x),(x*1.5,33+abs(x),-12+x)],1.8,.6,'#c8f6ff',CRISTAL) for x in(-3,0,3)])))
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]:
        if n in("semcabeca", "dama", "lich"):import herois,h_mortos;herois.HEROIS[n]();continue   # os heróis ficam em h_mortos.py
        if n in MORTOS:faz_pessoa(n,MORTOS[n])
        if n=='morcego':grava(n,{ps:[(morcego(),dict(tronco=(t,0,0),asaD=(0,10,a),asaE=(0,-10,-a)),E2*.95,(0,0,0))] for ps,t,a in(('parado',0,14),('anda',58,-10),('golpe',-20,34))})
        if n=='lancaossos':maquina(n,lancaossos(),TRB,E2*1.1)
        if n=='dracolich':faz_fera(n,dict(P=dracolich()),None,E2*1.15,q=DRG)
