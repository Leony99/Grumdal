from r_elfos import *
def gf(**k):return dict(dict(w=6,h=9,d=5,ye=4,to='amarelo',nariz=[(2,2,5,2),(2,1,4,4),(2,0,2,5)],orelha=(9,.35,5),sob=2,sobc='#2a2418',boca='riso',by=1,bochecha=0),**k)
def tralha(P,o,F):
    g=G(40,50,30,20);mat(g,(-6,-8,-3),(6,6,3),'couro');mat(g,(-7,4,-4),(7,6,4),'marrom');mat(g,(-4,6,-2),(-1,13,1),'cobre');tubo(g,-1,1,4,9,'latao',2,x=4);g.caixa((1,-4,-5),(5,1,-3),ACO,METAL);mat(g,(5,-6,-2),(9,-1,2),'ferro');P['tralha']=(g,(0,F['q']+5,-F['d']-4),'tronco')
def pavios(g,F,Y):[g.caixa((-3+i*2,Y(5)+i*1.4,F['d']+1),(-2+i*2,Y(5)+3+i*1.4,F['d']+3),'#c8302a') for i in range(4)];[g.caixa((-3+i*2,Y(5)+3+i*1.4,F['d']+1),(-2+i*2,Y(5)+4+i*1.4,F['d']+3),'#ffd23c',LUZ) for i in range(4)]
def vidrinhos(g,F,Y):[(g.caixa((x,F['q']-4,F['d']+3),(x+2,F['q']-1,F['d']+5),c,CRISTAL),g.caixa((x,F['q']-1,F['d']+3),(x+2,F['q'],F['d']+5),COUROC)) for x,c in((-7,'#a04ae0'),(4,'#ffc21a'),(7,'#4fc8f0'))]
GOBS=dict(
 sucateiro=A(f='goblin',pele='goblin',tr='creme',co='couro',cinto=('couro','argola'),sa=('bege',3),tanga=('azul',4,None),mg='creme',mangac=1,munheca='couro',mo='couro',ca='marrom',bo='couro',D='chave',tipo='lamina',bolsa=(1,-1),xp=tralha,c=gf(cab=('preto','espeto',5),ch=[('oculos_t',)])),
 trombadinha=A(f='goblin',pele='gobesc',tr='marinho',cor='couro',laco=0,cinto=('couro','argola'),sa=('marinho',4),tanga=('azul',5,None),mg='marinho',an='couro',mo='couro',ca='preto',bo='couro',D='faca',E='faca',tipo='duas',bolsa=(-1,),c=gf(ch=[('capuz','marinho',COUROC)],pint=('mascara','#17151c'),nariz=[(2,2,4,2),(2,2,3,4)],orelha=(9,.1,4),boca='sorriso')),
 estilingue=A(f='goblin',pele='goblin',forte=0,faixa='couro',colar=1,cinto=('couro','argola'),sa=('folha',3),tanga=('azul',4,None),munheca='couro',ca='bege',bo='couro',D='estilingue',tipo='haste',bolsa=(1,),q=dict(parado={'bracoD':(-24,0,-12),'anteD':(-54,0,0)},golpe={'bracoD':(-88,20,0),'anteD':(-4,0,0),'bracoE':(-80,20,0),'anteE':(-60,40,0)}),c=gf(cab=('fogo','moicano',5),sobc='#d86a14',nariz=[(2,3,6,2),(2,2,5,4),(2,2,3,6)],orelha=(8,.6,4),brinco=1,boca='dentes',pint=('risco','#2b62cf'))),
 jogabomba=A(f='goblin',pele='gobesc',tr='vermelho',cor='couro',laco=0,x=pavios,cinto=('couro','argola'),sa=('couro',4),tanga=('azul',5,None),mg='vermelho',mangac=1,munheca='couro',mo='couro',ca='marrom',bo='couro',E='bombag',tipo='magia',q=dict(parado={'bracoD':(4,0,-10),'anteD':(-16,0,0),'bracoE':(-14,0,50)}),c=gf(cab=('preto','espeto',7),ch=[('oculos','x','#ffb52e')],nariz=[(4,1,4,3)],orelha=(9,.0,5),sob=0,boca='riso',x=lambda h:[bx(h,s,(4,1,4),(6,3,5),'#2a2a1a',modo='pinta') for s in(-1,1)])),
 alquimista=A(f='goblin',pele='gobama',ro='verde',cor='couro',laco=0,x=vidrinhos,cinto=('couro','argola'),tanga=('azul',6,None),mg='verde',an='verde',boca_manga=1,mo='couro',D='frascao',E='frasco',tipo='magia',c=gf(h=10,cab=('branco','lados'),ch=[('redondo',)],rugas=1,sob=3,sobc='#e8e9e8',nariz=[(2,3,6,2),(2,1,5,4),(2,-1,3,5)],orelha=(8,-.2,4),boca='larga')),
 barao=A(f=dict(FIS['goblin'],w=6,d=5),pele='goblin',tr='carmim',co='roxo',barriga=2,cinto=('couro','rubi'),sa=('roxo',5,1),tanga=('azul',5,'V'),tw=2,mg='roxo',an='roxo',mo='pele',om='aco',ca='preto',bo='couro',D='bengala',q=dict(parado={'bracoE':(-14,0,48)}),E='saco',tipo='magia',grande=1.22,colar=0,x=lambda g,F,Y:[g.caixa((i,Y(10)-2+abs(i)//2,F['d']+1),(i+1,Y(10)-1+abs(i)//2,F['d']+2),OUROC,METAL) for i in range(-4,5)],c=gf(cab=('preto','franja'),barba=('preto','bigode'),ch=[('cartola',),('monoculo',)],nariz=[(3,2,5,3),(3,1,4,5)],orelha=(9,.25,5),boca='nada',sob=3)))
GPIL=A(f='goblin',pele='goblin',tr='creme',cor='couro',laco=0,cinto=('couro','argola'),sa=('marrom',2),tanga=('azul',4,None),mg='creme',an='couro',mo='couro',omE='couro',ca='marrom',bo='couro',D='lanca_o',tipo='montado',c=gf(ch=[('elmo','cobre')],nariz=[(2,2,4,3),(2,2,3,5)],orelha=(8,.15,4),boca='dentes',cic=-1))
JAV=dict(W=6,H=12,L=13,Q=8,r=2,pl=PAL['pelom'],ombro=1,corcova=3,felpa=.2,casco=1,pesc=(5,5,4),cara=lambda:cara_fera(PAL['pelom'],w=5,hh=8,d=4,foc=(3,-3,2,6),olho='#ffb81a',ore=(3,3),dente=0,nariz='#d88a8a',felp=.1,x=lambda h:[traco(h,[(s*3,-2,8),(s*6,-1,10),(s*7,4,11)],1.4,.7,OSSO[3]) for s in(-1,1)]+[h.caixa((-1,5,-4),(1,8,3),fio('castanho'),var=0)]),rabo=lambda:rabo_fino(PAL['pelom'],6,'castanho'),x=lambda g:(mat(g,(-7,12,-7),(7,21,2),'azul',2,0),ouro(g,(-7,12,-7),(7,13,2)),mat(g,(-4,20,-6),(4,23,2),'couro'),g.caixa((-1,20,4),(1,26,12),fio('castanho'),var=0)),xpesc=lambda n:(mat(n,(-6,1,-5),(6,4,5),'couro'),n.caixa((-1,-1,5),(1,1,7),'#9fe6ff',CRISTAL)))
def balao():
    P={};g=G(80,130,80,10);g.livre((-27,38,-27),(27,100,27),lambda X,Y,Z:np.hypot(X,Z)<np.where(Y>70,26*np.sqrt(np.clip(1-((Y-70)/28)**2,0,1)),26-(np.clip(70-Y,0,40)/32)**2*17),lambda X,Y,Z:np.where(((np.floor((np.arctan2(X,Z)+pi)/(pi/6)))%2<1)[...,None],pix(T('vermelho'))(X//2,Y//2,Z//2),pix(T('creme'))(X//2,Y//2,Z//2)),var=0);g.livre((-20,38,-20),(20,60,20),lambda X,Y,Z:np.hypot(X,Z)<7,0,modo='-');disco(g,37,40,10.5,'azul',oco=7);disco(g,68,71,26.8,'azul',oco=22)
    [mat(g,a,b,n,1,0) for a,b,n in(((8,78,20),(15,85,26),'azul'),((-18,58,17),(-11,64,24),'couroclaro'))];chama(g,(0,34,0),3,9)
    for x in(-9,8):
        for z in(-9,8):g.caixa((x,10,z),(x+1,39,z+1),'#e2cfa4')
    f=lambda X,Y,Z:np.where(((np.floor((X+Z)/2)+np.floor(Y/2))%2<1)[...,None],H('#b98f42'),H('#94702e'));g.livre((-12,0,-12),(12,13,12),lambda X,Y,Z:(np.hypot(X,Z)<9.5+Y*.15)&((np.hypot(X,Z)>8)|(Y<2)),f,var=.05);disco(g,12,14,12.4,'couro',oco=9);caveira(g,0,6,10,1,0);mat(g,(-3,30,-3),(3,34,3),'latao')
    for x,z in((-13,4),(13,4),(-8,-12),(8,-12)):g.elip((x,1,z),(3.4,3.4,3.4),'#2c313c');g.caixa((x,4,z),(x+1,9,z+1),'#d8c8a0')
    P['tronco']=(g,(0,20,0),None);return P
def lagartas(P,g,L=26,x0=11,x1=17,n=3,R=6.4):
    for s in(-1,1):
        bx(g,s,(x0,3,-L+3),(x1-1,12,L-3),'#1a1c20')
        for i in range(0,2*L,4):z=-L+i;[bx(g,s,(x0,y,z),(x1,y+2,z+3),T('ferro')[i//4%2]) for y in(1,12)]
        for z in(-L-1,L-2):[bx(g,s,(x0,y,z),(x1,y+3,z+3),T('ferro')[y//4%2]) for y in(2,6,9)]
        mx(g,s,(x0,14,-L-2),(x1+1,16,L+2),'cobre',1,0)
        for i,z in enumerate(np.linspace(-L+7,L-7,n)):P[f'roda{s}{i}']=(roda(R-.8,1.4,'cobre','latao',5,'latao'),(s*(x1-1),7.4,z),None)
def broca():
    P={};g=G(80,80,120,6);lagartas(P,g,24,8,14);tubo(g,-24,10,11,18,'cobre');[tubo(g,z,z+2,11.9,18,'latao') for z in(-24,-8,8)];tubo(g,10,14,12.5,18,'ferro');g.caixa((-7,19,-14),(7,31,2),0,modo='-');mat(g,(-8,18,-16),(8,30,-14),'azul',1);mat(g,(-7,18,-13),(7,20,0),'couro');mx(g,-1,(8,20,-14),(10,28,2),'azul',2);mx(g,1,(8,20,-14),(10,28,2),'latao',2);[disco(g,28,42,2.6,'cobre',x,-20) for x in(-5,5)];[chama(g,(x,42,-20),2,6) for x in(-5,5)];bandeira(g,9,26,-22,18);[g.caixa((s*9-2,24,9),(s*9+2,28,12),'#fff0b0',LUZ,var=0) for s in(-1,1)];P['tronco']=(g,(0,12,0),None)
    b=G(40,40,60,20);f=pix(T('aco'));b.livre((-14,-14,0),(14,14,32),lambda X,Y,Z:np.hypot(X,Y)<12.5*(1-(Z/32)**1.15)+1.3*(np.floor((Z*1.0+np.arctan2(Y,X)*8/(2*pi))/1)%8<3),lambda X,Y,Z:np.where((np.floor(Z+np.arctan2(Y,X)*8/(2*pi))%8<3)[...,None],H(ACOC),pix(T('acoesc'))(X,Y,Z)),METAL,var=.03);P['ponta']=(b,(0,18,14),'tronco');return P
def robo(cabine):
    P={};g=G(80,90,80,10);L=lambda n:pix(T(n))
    g.livre((-15,20,-13),(15,46,13),lambda X,Y,Z:np.hypot(X/14.5,Z/12.5)<np.sin(np.clip((Y-17)/30,0,1)*2.6)**.35,lambda X,Y,Z:np.where((np.floor((Y-20)/9)%2<1)[...,None],L('cobre')(X,Y,Z),L('azul' if cabine else 'latao')(X,Y,Z)),METAL,var=.03);[disco(g,y,y+2,13.6,'ferro') for y in(28,37)]
    [mat(g,a,b,n,1) for a,b,n in(((4,30,10),(11,36,13.4),'latao'),((-12,21,8),(-6,27,12),'aco'))];[g.caixa((x,y,12),(x+1,y+1,14),OUROC,METAL) for x in(4,10) for y in(30,35)]
    if cabine:
        g.livre((-10,36,-9),(10,48,11),lambda X,Y,Z:np.hypot(X/9.5,Z/8.5)<1,0,modo='-');disco(g,44,46,14,'latao',oco=11);[g.caixa((s*8-2,31,11),(s*8+2,35,14),'#fff0b0',LUZ,var=0) for s in(-1,1)];[ (g.caixa((x,22,11),(x+1,28,13.4),'#1a1614')) for x in range(-4,5,2)];traco(g,[(-11,44,-6),(-10,64,-6),(0,70,-6),(10,64,-6),(11,44,-6)],1.2,1.2,T('cobre')[2],METAL);bandeira(g,9,62,-6,14)
    else:
        g.livre((-8,46,-8),(8,60,8),lambda X,Y,Z:np.hypot(np.hypot(X,Z),(Y-48))<8.2,L('cobre'),METAL,var=.03);[(g.caixa((s*4-2,49,6),(s*4+2,53,9),ACOE,METAL),g.caixa((s*4-1,50,7),(s*4+1,52,10),c,LUZ,var=0)) for s,c in((-1,'#fff0b0'),(1,'#ff4a2a'))];[g.caixa((x,47,7.0),(x+1,49,9),'#f4efe0' if x%2 else '#1a1614') for x in range(-5,5)];mat(g,(-9,46,-8),(9,47.9,8),'ferro',1,0);tubo(g,11,14,6,27,'latao',x=0);tubo(g,12,14.4,4.4,27,lambda X,Y,Z:mist('#ff7a18','#ffd860',np.round(acaso(X,Y)*2)/2),t=LUZ);[g.caixa((x,22,13),(x+1,32,15.4),ACOE,METAL) for x in(-3,0,2)];disco(g,34,37,3,'creme',9,9) if 0 else None
    for x in((-9,) if cabine else(-9,9)):disco(g,40,58,2.6,'cobre',x,-10);disco(g,57,60,3.4,'latao',x,-10);chama(g,(x,60,-10),2.2,7)
    mat(g,(-9,16,-7),(9,21,7),'ferro');mat(g,(-4,8,6),(4,18,8),'azul',1,0);ouro(g,(-4,8,6),(4,9,8));P['tronco']=(g,(0,18,0),None)
    for s,l in((-1,'D'),(1,'E')):
        a=G(40,60,40,40);om=('latao','cobre','azul','latao')[(s>0)+2*(not cabine)];a.elip((0,0,0),(7.5,7,7.5),L(om),METAL,var=0);disco(a,-3,-1,7.9,'ferro');disco(a,-14,-4,3,'ferro');b=G(50,70,50,46);disco(b,-14,0,5.6,'azul' if (s>0)==cabine else 'cobre');[disco(b,y,y+2,6.4,'latao') for y in(-14,-2)];mat(b,(-5.0,-9,4),(2,-4,6.4),'aco',1)
        if cabine and s<0:[traco(b,[(np.cos(q)*3,-14,np.sin(q)*3),(np.cos(q)*7,-20,np.sin(q)*7),(np.cos(q)*2.4,-27,np.sin(q)*2.4)],2.0,1.0,T('latao')[2],METAL) for q in(.5,2.6,4.7)]
        elif cabine:disco(b,-20,-14,5,'ferro');[traco(b,[(np.cos(q)*3,-19,np.sin(q)*3),(np.cos(q)*3.6,-25,np.sin(q)*3.6)],1.5,.6,'#d83020') for q in np.arange(0,6.2,1.26)]
        elif s<0:b.elip((0,-20,0),(6.5,6.5,6.5),L('ferro'),METAL,var=0)
        else:disco(b,-24,-14,1.8,'ferro');tubo(b,-10,10,6,-26,'aco');[tubo(b,z,z+2,6.8,-26,'latao') for z in(-10,8)]
        P['braco'+l]=(a,(s*19,41,0),'tronco');P['ante'+l]=(b,(0,-14,0),'braco'+l);c=G(40,50,40,30);disco(c,-8,2,4.4,'cobre');mat(c,(-5,-8,-5),(5,-2,6),('aco','latao')[s>0],1);k=G(40,50,50,30);disco(k,-6,1,3.6,'ferro');mat(k,(-6,-10,-6),(6,-5,8),'cobre',2);[k.caixa((x,-10,8),(x+2,-8,11),ACOC,METAL) for x in(-5,-1,3)];ouro(k,(-6,-6,-6),(6,-5,8));P['perna'+l]=(c,(s*7,17,0),None);P['canela'+l]=(k,(0,-8,0),'perna'+l)
    return P
ROBO=dict(tipo='punho')
ROBQ={k:{a:b for a,b in v.items() if 'arma' not in a and a!='cabeca'} for k,v in POSES['punho'].items()}
ZIZI=dict(GPIL,D=None,tipo='punho',omE=None,sa=None,c=gf(cab=('laranja','espeto',5),nariz=[(2,2,4,2),(2,2,3,4)],olho='#5fd04a',to='normal',sobc='#c86018',boca='sorriso',orelha=(8,.4,4),ch=[('oculos_t',)],brinco=1))
if __name__=='__main__':
    import sys
    S={'pernaD':(-80,0,-8),'pernaE':(-80,0,8),'bracoD':(-50,0,-4),'bracoE':(-50,0,4),'anteD':(-20,0,0),'anteE':(-20,0,0)}
    for n in sys.argv[1:]:
        if n in("barao", "mecha", "trambolho"):import herois,h_goblins;herois.HEROIS[n]();continue   # os heróis ficam em h_goblins.py
        if n in GOBS:faz_pessoa(n,GOBS[n])
        if n=='javali':faz_fera(n,JAV,GPIL,E2*1.12,E2*1.0,23)
        if n=='balao':
            ob=dict(ZIZI,c=gf(ch=[('aviador',),('oculos_t',)],orelha=(9,.2,5)),E='bomba',tipo='magia',golpe='jogaE');R=pessoa(ob);Q,ex=golpes.tudo(R,ob);B=balao();ex['voa']=[['armaE',.66,1.62,5,.4,6]];grava(n,{k:[(B,{'tronco':(5,0,0)} if k=='anda' else {},E2,(0,0,0)),(R,q,E2*.95,(0,2*E2,0))] for k,q in Q.items()},extra=ex)
        if n=='broca':maquina(n,broca(),dict(parado={},anda={'ponta':(0,0,40)},golpe={'ponta':(0,0,80),'tronco':(4,0,0)}),E2*1.12,pessoa(dict(ZIZI,c=gf(ch=[('minerador',),('oculos','x','#ffc63c')],cab=None,sob=0,nariz=[(4,1,4,3)]))),17,S,E2*1.05,-6)
        if n=='mecha':B=robo(1);R=pessoa(ZIZI);Q,ex=golpes.tudo(B,ROBO);grava(n,{k:[(B,q,E2*1.1,(0,0,0)),(R,S,E2*1.0,(0,30*E2*1.1 if 0 else 30*E2,0))] for k,q in Q.items()},extra=ex)
        if n=='trambolho':B=robo(0);Q,ex=golpes.tudo(B,ROBO);grava(n,{k:[(B,q,E2*1.16,(0,0,0))] for k,q in Q.items()},extra=ex)
