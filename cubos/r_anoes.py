from feras2 import *
def af(**k):return dict(dict(w=5,h=9,d=5,ye=5,nariz=[(3,3,6,2)],sob=2,orelha=(1,0,3)),**k)
def barril(P,o,F):
    g=G(30,40,24,16);disco(g,-8,8,6,'madeira');[disco(g,y,y+2,6.6,'ferro') for y in(-6,4)];caveira(g,0,-1,5,1,0);[g.caixa((x,-6+i%2*2,-2),(x+3,4+i%2*2,1),pix(('#a8201c','#c8302a','#dc4438')),var=0) for i,x in enumerate((-10,-7.0,7,10))];chama(g,(0,9,0),1.5,4);P['barril']=(g,(0,F['q']+8,-F['d']-6),'tronco')
def xcint(g,F,Y):[g.caixa((s*x-1,F['q']-5,F['d']+1),(s*x+1,F['q']+1,F['d']+3),pix(('#a8201c','#c8302a','#dc4438')),var=0) for s in(-1,1) for x in(5,7)]
def pcost(h):pass
def xgolem(g,F,Y):
    w,d,y1=F['w'],F['d'],F['q']+F['h'];f=pix(T('folha'));g.livre((-w,y1-2,-d),(w,y1+1,d),lambda X,Y_,Z:(acaso(X//2,Z//2)>.45)&(Y_<y1+acaso(X,Z)*1),f,modo='novo',var=0);[traco(g,[(x*.7,y1-6,-d),(x,y1+h_,-d-3)],2.2,.6,lambda X,Y_,Z:mist('#8edcf0','#f0ffff',np.round(acaso(X,Y_,Z)*2)/2),CRISTAL,var=0) for x,h_ in((-7,5),(-3,10),(2,12),(6,7))];[runa(g,k,x,y1-3,d+1,'#8fe4ff',LUZ) for k,x in(('X',-6),('Y',0),('N',6))]
def cgolem(h):
    [h.caixa((-r,-a,3),(r,-b,7),pix(T('pedra'),2),var=.05) for r,a,b in((6,3,-3),(5,7,3),(3,11,7))];[h.caixa((s*2-.5,-9+s,6.0),(s*2+.5,2,7.0),T('pedra')[0],0,'pinta') for s in(-1,1)];h.caixa((-5,2,6),(5,4,8),T('pedra')[3]);h.caixa((-1.5,3,6),(1.5,6,8),T('pedra')[3])
A=dict
ANOES=dict(
 mineiro=A(f='anao',pele='corada',tr='creme',co='azul',cinto=('couro','argola'),sa=('marrom',3),avental='couroclaro',mg='creme',mangac=1,an='pele',munheca='couro',mo='couro',ca='marrom',bo='couro',D='picareta',tipo='lamina',bolsa=(1,),c=af(cab=('castanho','curto'),barba=('castanho','cheia'),ch=[('minerador',)],olho='#6a8a3a',nariz=[(4,2,6,3)],sob=2)),
 guardiao=A(f='anao',pele='corada',tr='malha',pe='aco',cinto=('couro','rubi'),sa=('aco',4),tanga=('azul',6,'T'),mg='malha',an='aco',mo='couro',om='aco',ca='calca',bo='aco',D='lanca_a',E='escudo_redondo',tipo='haste',c=af(cab=('laranja','curto'),barba=('laranja','trancas',9),ch=[('elmo','aco'),('nasal',)],chifre=[('viking','osso',.9,8)],olho='#3a78c8',sob=2)),
 fuzileiro=A(f='anao',pele='clara',tr='azul',cor='couro',laco=0,cinto=('couro','rubi'),sa=('azul',4),mg='azul',an='couro',mo='couro',om='couro',manto=None,gola='pelo',ca='marrom',bo='couro',D='mosquete',tipo='tiro',bolsa=(1,-1),c=af(cab=('louro','curto'),barba=('louro','trancas',10),ch=[('aba','marrom')],olho='#4f9a6a',nariz=[(2,2,7,2),(3,2,4,3)],sob=1)),
 dinamiteiro=A(f='anao',pele='morena',forte=1,faixa='couro',cinto=('couro','rubi'),tanga=('azul',5,None),mo='couro',munheca='couro',ca='preto',bo='couro',D='dinamite',E='bomba',tipo='magia',x=xcint,xp=barril,c=af(cab=('fogo','moicano',5),barba=('preto','longa',7),ch=[('oculos_t',)],olho='#8a5a20',nariz=[(4,3,5,3)],sob=3,boca='dentes',cic=-1,sobc='#1c181a')),
 runista=A(f='anao',pele='palida',ro='marinho',ro2='azul',manto='marinho',cinto=('couro','rubi'),tanga=('creme',8,'Y'),mg='azul',an='azul',boca_manga=1,mo='pele',D='cajado_runa',E='runas_mao',tipo='magia',c=af(cab=('branco','curto'),barba=('branco','trancas',12),ch=[('pontudo','azul')],olho='#58b8e8',nariz=[(2,3,7,2),(4,2,4,3)],sob=3,rugas=1)),
 martelo=A(f='anaog',pele='corada',tr='malha',pe='aco',cinto=('couro','rubi'),sa=('azul',4),tanga=('marinho',7,'N'),mg='marinho',an='aco',mo='couro',om='aco',ca='calca',bo='aco',cp='azul',cpy=3,D='martelo_r',tipo='lamina',grande=1.16,c=af(w=6,cab=('vermelho','curto'),barba=('vermelho','longa',13),ch=[('elmo','aco'),('asas',),('nasal',)],olho='#4a8ac0',nariz=[(4,2,6,2)],sob=4)),
 polvora=A(f='anao',pele='clara',tr='azul',cor='marrom',cort=11,cinto=('couro','rubi'),sa=('marrom',5),mg='azul',an='couro',mo='couro',omD='aco',ca='preto',bo='couro',D='bacamarte',E='bomba',tipo='tiro',grande=1.1,q=dict(parado={'bracoE':(-26,0,30),'anteE':(-64,12,0),'armaE':(0,0,0,W)},anda={'armaE':(0,0,0,W),'anteE':(-60,0,0)}),bolsa=(-1,),c=af(cab=('laranja','trancas',12),ch=[('oculos_t',)],olho='#3fae5a',nariz=[(2,3,5,1)],sob=1,boca='labio',bochecha='#e08a68')),
 golem=A(f='golem',pele='pedra',pedra=(T('pedra'),'#4a4d52',0),cinto=('couro','rubi'),tanga=('azul',8,'V'),pulso='latao',tipo='punho',grande=1.12,x=xgolem,c=dict(w=5,h=9,d=5,ye=5,pedra=(T('pedra'),'#5a5d62',0),to='fundo',olho='#9ff0ff',sob=0,ch=[('elmo','cobre')],x=cgolem,boca='nada',bochecha=0)))
def canhao():
    P={};g=G(70,60,90,6)
    for s in(-1,1):mx(g,s,(5,8,-22),(7,14,10),'madeira',1,0);mx(g,s,(4,12,-4),(7,26,8),'ferro',2);bx(g,s,(6.9,13,-3),(8,25,7),pix(T('ferro')),METAL);[bx(g,s,(7,y,-4),(8,y+1,8),OURO,METAL) for y in(12,25)];[bx(g,s,(7,12,z),(8,26,z+1),OURO,METAL) for z in(-4,7)]
    for s in(-1,1):arte(g,RUNAS['N'][:0] or ["..#..",".###.","#.#.#","..#..","..#.."],0,0,0,0,{}) ;[bx(g,s,(8,y,z),(8.9,y+1,z+1),'#8fe4ff',LUZ) for y,z in((22,2),(21,1),(21,2),(21,3),(20,0),(20,2),(20,4),(19,2),(18,2),(17,2),(16,2))]
    mat(g,(-3,6,-34),(3,10,-20),'madeira',3,0);mat(g,(-5,10,-24),(5,12,-14),'madeira',4,0);mat(g,(-6,12,-2),(6,15,2),'ferro');P['tronco']=(g,(0,10,0),None)
    c=G(40,40,90,20);tubo(c,-16,28,5.5,0,'cobre');tubo(c,-18,-14,6.5,0,'latao');tubo(c,-21,-18,3,0,'latao');[tubo(c,z,z+2,6.6,0,'latao') for z in(-6,6,18)];tubo(c,26,32,7.5,0,'cobre');tubo(c,30.9,33,6.4,0,'latao');tubo(c,28,34,4.2,0,lambda X,Y,Z:np.broadcast_to(H('#0c0a0a'),X.shape+(3,)),t=0);c.caixa((-4.2,-4.2,31),(4.2,4.2,34),0,modo='-');tubo(c,30,31,4.2,0,lambda X,Y,Z:np.broadcast_to(H('#0c0a0a'),X.shape+(3,)),t=0);chama(c,(0,5.5,-15),1.4,4);rosto_anao(c,1,33,1) if 0 else None;P['cano']=(c,(0,24,2),'tronco')
    for s in(-1,1):P['roda%d'%s]=(roda(13,1.6,'madeira','ferro',8,'latao'),(s*11,13,0),None)
    return P
def tanque():
    P={};g=G(90,90,110,6);mat(g,(-13,12,-26),(13,26,22),'ferro');mat(g,(-11,26,-24),(11,30,16),'ferro',2);g.livre((-13,12,20),(13,26,32),lambda X,Y,Z:(Z-20)<12-abs(Y-17)*1.1,pix(T('ferro'),3),METAL,var=0)
    for s in(-1,1):
        mx(g,s,(13,16,-28),(20,21,26),'azul',3,0);[bx(g,s,(13,y,-28),(20.0,y+1,26),OURO,METAL) for y in(15,21)];[bx(g,s,(19.9,17,z),(21,20,z+2),'#8fe4ff',LUZ) for z in(-20,-8,4,16)]
        for i in range(0,60,4):
            z=-28+i;bx(g,s,(14,1,z),(20,3,z+3),T('ferro')[i//4%2]);bx(g,s,(14,13,z),(20,15,z+3),T('ferro')[i//4%2])
        for z in(-30,29):[bx(g,s,(14,y,z+ (1 if abs(y-7)<3 else 0)*(-1 if z<0 else 1)),(20,y+3,z+3),T('ferro')[y//4%2]) for y in(2,6,10)]
        bx(g,s,(14,3,-27),(16,13,27),'#1a1c20')
    [g.caixa((x,y,z),(x+1,y+1,z+1),OUROC,METAL) for x in(-13.9,13) for z in range(-24,22,6) for y in(24,)];rosto_anao(g,18,30);[g.caixa((x-2,20,24),(x+2,24,30),'#fff0b0',LUZ,var=0) for x in(-9,9)];[ouro(g,(x-3,19,24),(x+3,25,29)) for x in(-9,9)];[g.caixa((x-2,20,28),(x+2,24,30),'#fff0b0',LUZ,var=0) for x in(-9,9)]
    for x in(-7,7):disco(g,28,42,3,'cobre',x,-19);disco(g,40,44,4,'latao',x,-19)
    disco(g,29,38,7,'cobre',0,-17);disco(g,31,32.9,7.6,'latao',0,-17);bandeira(g,10,28,-6,20);P['tronco']=(g,(0,12,0),None)
    t=G(60,50,100,12);disco(t,0,6,11,'aco');disco(t,6,9,9,'aco');disco(t,9,11,5,'aco');disco(t,0,1,11.8,'ouro');tubo(t,8,34,4.5,4,'cobre');[tubo(t,z,z+2,5.6,4,'latao') for z in(12,22,32)];tubo(t,33,38,6,4,'cobre');t.livre((-3.6,0,35),(3.6,8,38),lambda X,Y,Z:np.hypot(X,Y-4)<3.6,'#0c0a0a',modo='pinta',var=0);P['torre']=(t,(0,30,2),'tronco')
    for s in(-1,1):[P.update({'roda%d%d'%(s,i):(roda(5.4,1.8,'ferro','latao',5,'latao'),(s*17,7.6,z),None)}) for i,z in enumerate((-20,-7,7,20))]
    return P
def giro():
    P={};g=G(70,80,110,24);tubo(g,-12,14,8,0,'cobre');tubo(g,14,20,7.4,0,'azul');tubo(g,20,24,5.6,0,'azul');tubo(g,24,26,3,0,'azul');[tubo(g,z,z+1.9,8.7,0,'latao') for z in(-12,0,13)];[bx(g,s,(3,1,20.5),(7,4,22.5),'#fff0b0',LUZ,var=0) for s in(-1,1)];tubo(g,-24,-12,3,1,'cobre');tubo(g,-36,-22,1.6,3,'ferro');g.caixa((-5,2,-8),(5,9,5),0,modo='-');mat(g,(-6,6,-9),(6,8,-7),'couro');mat(g,(-4,2,-8),(4,12,-6),'couro')
    mat(g,(-1,2,-38),(1,14,-32),'azul',1);mat(g,(-9,4,-36),(9,5,-31),'azul',2);ouro(g,(-1,13,-38),(1,14,-32));[ouro(g,(x,4,-36),(x+1,5,-31)) for x in(-9,8)]
    for s in(-1,1):tubo(g,4,22,2,-6,'ferro',x=s*9);tubo(g,20,24,2.6,-6,'latao',x=s*9);[bx(g,s,(6,-13+i,z),(8,-12+i,z+2),ACOE,METAL) for z in(-6,8) for i in range(8)];bx(g,s,(6.5,-15,-12),(8.5,-13,16),pix(T('madeira')))
    [g.caixa((-1,y,-10),(1,y+1,-8),ACOE,METAL) for y in range(8,32)];ouro(g,(-2,30,-11),(2,32,-7));P['tronco']=(g,(0,0,0),None)
    h=G(110,12,110,6);[h.livre((-46,-1,-46),(46,1,46),lambda X,Y,Z,a=a:(abs(X*np.cos(a)+Z*np.sin(a))<2.6)&(np.hypot(X,Z)<45)&(Y<1),lambda X,Y,Z:np.where((np.hypot(X,Z)>38)[...,None],pix(T('azul'))(X,Y,Z),np.where((abs(np.hypot(X,Z)-36)<1.6)[...,None],H(OURO),pix(T('ferro'))(X,Y,Z))),var=.03) for a in(.4,.4+pi/2)];ouro(h,(-3,-1,-3),(3,3,3));P['helice']=(h,(0,33,-9),'tronco')
    for s in(-1,1):P['roda%d'%s]=(roda(4,1,'madeira','ferro',4,'latao'),(s*9,-15,8),'tronco')
    return P
PILOTO=A(f='goblin',pele='corada',tr='couro',gola='pelo',cinto=('marrom',None),mg='couro',an='couro',mo='marrom',ca='marrom',bo='couro',tipo='punho',c=af(cab=('laranja','curto'),barba=('laranja','longa',6),ch=[('aviador',),('oculos','x','#ffc63c')],sob=0))
def maquina(nome,P,q,E,R=None,by=0,qr=None,Er=None,bz=0):grava(nome,{ps:[(P,q[ps],E,(0,0,0))]+([(R,dict(qr[ps]) if ps in (qr or {}) else dict(qr or {}),Er or E,(0,by*E,bz*E))] if R else []) for ps in QUAIS})
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]:
        if n in("martelo", "polvora", "golem"):import herois,h_anoes;herois.HEROIS[n]();continue   # os heróis ficam em h_anoes.py
        if n in ANOES:faz_pessoa(n,ANOES[n])
        if n=='canhao':maquina(n,canhao(),dict(parado={'cano':(-8,0,0)},anda={'cano':(-8,0,0),'roda1':(20,0,0),'roda-1':(20,0,0)},golpe={'cano':(-14,0,0,0,0,-4)}),E2*.98)
        if n=='tanque':maquina(n,tanque(),dict(parado={'torre':(0,10,0)},anda={'torre':(0,-8,0)},golpe={'torre':(-4,20,0)}),E2*1.12)
        if n=='giro':
            S={'pernaD':(-80,0,-8),'pernaE':(-80,0,8),'bracoD':(-50,0,-4),'bracoE':(-50,0,4),'anteD':(-20,0,0),'anteE':(-20,0,0)};maquina(n,giro(),dict(parado={},anda={'tronco':(10,0,0),'helice':(0,40,0)},golpe={'tronco':(16,0,0),'helice':(0,70,0)}),E2,pessoa(PILOTO),-4,S,E2*.95,-2)
