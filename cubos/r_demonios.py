from r_goblins import *
LAVA=lambda X,Y,Z:mist('#ff6a10','#ffd860',np.round(acaso(X,Y,Z)*2)/2)
def df(**k):return dict(dict(w=5,h=9,d=5,ye=5,to='brilho',olho='#ffd23c',nariz=[(4,3,5,1),(2,4,6,2)],queixo=(5,-2,3,2),by=0,boca='larga',sob=4,sobc='#2a1210',orelha=(6,.6,3),presas=[(2,0,3,1)],bochecha=0,chifre=[('diabo','osso')]),**k)
def veias(z0=0,cor=LAVA,seg=((-6,12,-2,8),(-2,8,-4,4),(5,13,3,9),(3,9,6,6),(1,5,3,2))):
    def f(g,F,Y):
        for a,b,c,d in seg:
            n=int(max(abs(c-a),abs(d-b))*1.6)
            for i in range(n+1):x,y=a+(c-a)*i/n+(i%3==1)*.8,Y(b)+(Y(d)-Y(b))*i/n;[g.caixa((np.floor(x),np.floor(y),z-1),(np.floor(x)+1,np.floor(y)+1,z),cor,LUZ,'pinta',var=0) for z in(F['d']+z0,F['d']+z0+1)]
    return f
def dorso(P,o,F):
    g=G(40,50,30,20);mat(g,(-5,-4,-3),(5,2,2),'ferro');[chama(g,(x,1,-1),2.6,h) for x,h in((-3,9),(0,13),(3,8))];P['fogo']=(g,(0,F['q']+F['h']-4,-F['d']-3),'tronco')
def cauda(c,ponta='seta',L=16):return lambda P,o,F:rabo(P,F,L,1.5,c,ponta)
def cab_diab(h):   # cara de morcego: focinho curto, boca enorme e olhos inclinados
    for s in(-1,1):bx(h,s,(2,5,4),(6,8,5.6),'#ffe23a',LUZ,var=0);bx(h,s,(3,5,5),(4,8,6),'#1a0804',var=0);[bx(h,s,(1+i,8+i*.6,4),(2+i,9+i*.6,7),PELES['demonio'][0]) for i in range(6)]
    h.caixa((-5,-1,4),(5,3,5.0),'#2a0806',modo='pinta',var=0);[h.caixa((x,1.0,5),(x+1,3,6),'#fff6e0') for x in range(-5,5,2)];[h.caixa((x,-1,5),(x+1,1,6),'#fff6e0') for x in(-4,3)]
def elmo_ab(h):mat(h,(-6,6,-6),(6,10,6),'preto',1);mat(h,(-6,0,-6),(6,7,-1),'preto',2);mat(h,(-6,0,-1),(-5,7,4),'preto',3);mat(h,(5,0,-1),(6,7,4),'preto',3);ouro(h,(-6,6,-6),(6,7,6));h.caixa((-1,7,6),(1,9,7),RUB,CRISTAL);mat(h,(-1,9,-6),(1,12,6),'latao')
DEM=dict(
 servo=A(f=dict(FIS['demonio'],cv=12,cz=2),pele='demonio',x=veias(),faixa='couro',cinto=('couro','argola'),sa=('trapo',5),tanga=('azul',5,None),munheca='couro',ca='preto',bo='pele',D='pa',E='cristais',tipo='magia',xp=dorso,c=df(chifre=[('diabo','osso',.55)],presas=[(3,0,2,1)],nariz=[(2,3,6,2)],sob=3,queixo=(4,-2,3,2),orelha=(4,.3,3))),
 diabrete=A(f='diabrete',pele='demonio',x=veias(0,LAVA,((-3,10,-1,6),(3,10,1,5))),cinto=('couro','caveira'),sa=('trapo',3),tanga=('azul',4,None),munheca='couro',garra=OSSO[1],bo='pele',asas=(26,20,('#7a1610','#9a2216','#b0301e','#d05038'),'#5a120c'),xp=cauda('#a62618'),D='fogo_mao',E='fogo_mao',tipo='magia',q={k:{'bracoD':(-20,0,-34),'anteD':(-64,-16,0),'armaD':(0,0,0,W)} for k in('parado','anda')}|dict(golpe={'bracoD':(-60,0,-20),'anteD':(-40,0,0),'armaD':(0,0,0,W)}),c=df(w=6,h=9,d=5,to='nada',nariz=[(4,3,5,2),(2,4,5,3)],queixo=None,boca='nada',sob=0,orelha=(10,.7,6),presas=None,chifre=[('touro','osso',.75,8)],x=cab_diab)),
 guarda=A(f='demonio_g',pele='demesc',tr='malha',pe='preto',pe2='ferro',cinto=('couro','caveira'),sa=('marinho',6,1),tanga=('azul',9,'X'),mg='malha',an='ferro',mo='pele',om='espinho',ca='ferro',bo='aco',D='tridente',E='escudo_demonio',tipo='haste',c=df(focinho=(3,-2,3,4,'demesc'),queixo=None,nariz=[],presas=[(3,-1,3,1)],chifre=[('touro','osso',1.0,8)],ch=[],argola=1,orelha=None,x=elmo_ab)),
 bruxa=A(f=dict(FIS['humano'],w=5,b=2),pele='demonio',ro='carmim',ro2='vermelho',cor='marrom',cort=12,om='caveira',cinto=('couro','caveira'),tanga=('azul',8,'S'),mg='vermelho',an='vermelho',boca_manga=1,mo='pele',D='cajado_brasa',E='fogo_mao',tipo='magia',c=df(cab=('preto','longo',14),chifre=[('carneiro','osso')],to='brilho',queixo=None,nariz=[(2,3,5,1)],presas=[(1,1,1,1)],boca='labio',bc='#2a0a14',by=1,sob=2,orelha=(6,.5,3))),
 gargula=A(f=dict(FIS['demonio'],cv=12,cz=2),pele='pedra',forte=1,cinto=('couro','caveira'),sa=('trapo',4),tanga=('azul',5,None),munheca='couro',garra='#3a3c40',bo='pele',asas=(46,34,('#5c6066','#70757b','#7d8288','#9a9ea3'),'#55585d'),xp=cauda('#85898d'),tipo='punho',q=dict(anda={'tronco':(60,0,0),'cabeca':(-48,0,0),'asaD':(0,6,-10),'asaE':(0,-6,10),'pernaD':(50,0,0),'pernaE':(58,0,0),'canelaD':(20,0,0),'canelaE':(14,0,0),'bracoD':(-30,0,-24),'bracoE':(-20,0,24)}),x=lambda g,F,Y:g.livre((-8,Y(10),-6),(8,Y(14)+1,6),lambda X,Y_,Z:acaso(X//2,Y_//2,Z//2)>.72,pix(T('folha')),modo='pinta',var=0),c=df(focinho=(3,-1,3,3,'pedra'),queixo=None,nariz=[],presas=[(2,0,3,1)],chifre=[('tras','#5c6066',1.0)],orelha=(7,.9,4),olho='#ffb52e',sob=4)),
 infernal=A(f=dict(FIS['golem'],h=18),pele='rocha',pedra=(T('rocha'),('#ff6a10','#ffd860'),LUZ),cinto=('couro','caveira'),tanga=('azul',8,None),tipo='punho',grande=1.16,x=lambda g,F,Y:[chama(g,(x,F['q']+F['h']-1,z),3,h_) for x,z,h_ in((-8,-2,9),(8,-2,9),(0,-5,13))],c=dict(w=5,h=8,d=5,ye=4,pedra=(T('rocha'),('#ff6a10','#ffd860'),LUZ),to='brilho',olho='#ffe070',boca='nada',sob=0,bochecha=0,chifre=[('touro','#3c3740',1.1,6)],x=lambda h:(chama(h,(0,8,0),4,12),h.caixa((-3,1,4),(3,2.9,5),LAVA,LUZ,'pinta',var=0),h.caixa((-5,6,4),(5,8,7),T('rocha')[2])))),
 ceifador=A(f=dict(FIS['demonio_g'],w=7,h=15),pele='demesc',forte=0,x=veias(0,LAVA),manto='marinho',om='caveira',cinto=('couro','caveira'),sa=('marinho',8,1),tanga=('azul',10,'O'),mg='pele',an='ferro',mo='preto',cp='marinho',ca='ferro',bo='aco',D='foice',E='espada_o',tipo='haste',grande=1.16,xp=lambda P,o,F:P.update(tocha=((lambda g:(caveira(g,0,0,0,1,0,FV[1]),chama(g,(0,4,1),2.4,9,FV),g)[-1])(G(30,40,30,14)),(F['w']+4,F['q']+F['h']+7,-3),'tronco')),c=df(ch=[('capuz','marinho')],chifre=[('alto','#4a3428',.9)],olho='#8cff9a',queixo=(4,-4,3,2),nariz=[(2,4,5,1)],by=-1,boca='dentes',presas=[(3,-1,4,1)],orelha=None)),
 brasas=A(f=dict(FIS['humano'],w=5,b=2,h=15),pele='demonio',ro='carmim',ro2='vermelho',cor='marrom',cort=12,x=veias(1,LAVA,((-3,13,0,10),(3,13,0,10))),om='aco',cinto=('couro','rubi'),tanga=('azul',9,'S'),mg='pele',an='pele',munheca='ferro',mo='pele',asas=(48,36,('#8a1a10','#ac2a18','#c83a22','#ec6a3a'),'#5a120c'),D='fogo_mao',E='fogo_mao',tipo='magia',grande=1.14,q={k:{'bracoD':(-26,0,-34),'anteD':(-64,-16,0),'armaD':(0,0,0,W)} for k in('parado','anda')}|dict(golpe={'bracoD':(-96,0,-14),'anteD':(-10,0,0),'armaD':(0,0,0,W)}),c=df(cab=('fogo','longo',15),ch=[('tiara',OURO,RUB)],chifre=[('alto','#3c3740',.7)],queixo=None,nariz=[(2,3,5,1)],presas=None,boca='labio',bc='#3a0810',by=1,sob=2,sobc='#ff9420',olho='#fff0a0',x=lambda h:chama(h,(0,11,-1),4,9))),
 lorde=A(f=dict(FIS['demonio_g'],w=9,h=17,d=6),pele='demonio',forte=1,x=veias(1),cinto=('couro','caveira'),sa=('ferro',5,1),tanga=('azul',10,'O'),tw=4,an='ferro',mo='preto',om='espinho',ca='ferro',bo='aco',colar=1,asas=(60,44,('#6a120c','#8a1c12','#a02818','#cc4a2c'),'#3a0c08'),xp=cauda('#a62618','seta',22),D='espada_fogo',tipo='lamina',grande=1.26,c=df(w=6,h=9,d=5,barba=('fogo','cavanhaque',3),chifre=[('viking','#3c3740',1.5,7),('diabo','osso',.6)],queixo=(6,-3,3,3),presas=[(4,0,6,2),(1,0,2,1)],nariz=[(4,3,5,2)],olho='#fff0a0',x=lambda h:chama(h,(0,8,-1),3,10))))
def lava_fera(g):
    F=g.f;I=np.argwhere(F);P_=I+.5-g.o;m=(abs(np.sin(P_[:,2]*.55+P_[:,1]*.35+np.sin(P_[:,1]*.8)*1.4))<.13)&(acaso(P_[:,0]//4,P_[:,1]//4,P_[:,2]//4)>.35);I=I[m];g.c[tuple(I.T)]=LAVA(*P_[m].T);g.t[tuple(I.T)]=LUZ
PC=('#3a1410','#521c16','#64241c','#8a382a')
def cara_cao(ore=(4,3)):
    def x(h):lava_fera(h) if 0 else None;[traco(h,[(s*4,4,-1),(s*6,7,-3),(s*6,11,-2)],1.3,.6,OSSO[1]) for s in(-1,1)];chama(h,(0,4,-3),2.6,9)
    return cara_fera(PC,w=5,hh=8,d=4,foc=(3,-3,1,7),olho='#ffd23c',luz=1,ore=ore,claro=PC[1:]+('#a04a34',),x=x,felp=.06)
def corpo_cao(g):[g.caixa((-1,23+(z>4)*2,z),(1,28+(z>4)*3,z+1.9),OSSO[0]) for z in range(-12,14,5)];lava_fera(g);mat(g,(-7,15,-8),(7,24,0),'azul',1,0);ouro(g,(-7,15,-8),(7,16,0))
CAO=dict(W=6,H=11,L=15,Q=12,r=2,pl=PC,ombro=1,corcova=2,felpa=.10,pesc=(4,8,5),cara=cara_cao,rabo=lambda:(lambda g:(chama(g,(0,-16,0),2.2,8),g)[-1])(rabo_peludo(PC,12,2.2)),x=corpo_cao,garra='#1a1412',xpata=lambda k,i,h:lava_fera(k),xpesc=lambda n:(mat(n,(-5,2,-6),(5,5,6),'couro'),[bx(n,s,(x,2,6),(x+1.5,4,8),ACOC,METAL) for s in(-1,1) for x in(0,3)]))
def cerbero():
    P=fera(dict(CAO,W=8,H=13,L=17,Q=13,r=3,xpesc=None));P['pesc']=(P['pesc'][0],P['pesc'][1],'tronco')
    for s,l in((-1,'D'),(1,'E')):n=G(50,70,50,14);bloco(n,(-4,-4,-5),(4,9,5),PC,0,0,3);lava_fera(n);P['pesc'+l]=(n,(s*7,23,12),'tronco');P['cara'+l]=(cara_cao(),(0,8,1),'pesc'+l)
    g=P['tronco'][0];mat(g,(-10,17,8),(10,20,18),'couro');caveira(g,0,19,17,2);return P
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]:
        if n in DEM:faz_pessoa(n,DEM[n])
        if n=='cao':faz_fera(n,CAO,None,E2*1.12)
        if n=='cerbero':faz_fera(n,dict(P=cerbero()),None,E2*1.22,q={k:dict(v,pescD=(v['pesc'][0]+4,-34,14),caraD=(-26,-6,0),pescE=(v['pesc'][0]+4,34,-14),caraE=(-26,6,0)) for k,v in FER.items()})
