from r_trolls import *
CVM=dict(FIS['mino'],cv=6)
def mf(foc='bege',**k):return dict(dict(w=5,h=9,d=5,ye=5,to='normal',focinho=(4,-2,4,4,foc),nariz=[],boca='nada',sob=4,sobc='#1a1210',orelha=(5,-.15,3),bochecha=0,chifre=[('touro','osso',1.0,7)]),**k)
def rab(c,p='crina'):return lambda P,o,F:rabo(P,F,15,1.5,c,p)
def tufo(cor,n=3):return lambda h:h.livre((-n,7,-5),(n,12,6),lambda X,Y,Z:Y<9.5+acaso(X,Z)*2.4,fio(cor),var=0)
def junta_(*f):return lambda *a:[q(*a) for q in f]
def aneis(h):[bx(h,s,(8.2,5,-1),(10,10,4),OUROC,METAL) for s in(-1,1)]
def estrelas(g,F,Y):[g.caixa((x,y,F['d']+2-(y<F['q']-2)*0),(x+1,y+1,F['d']+4),'#fff0a0',LUZ,'pinta') for x,y in((-6,Y(9)),(5,Y(11)),(-4,Y(5)),(6,Y(6)),(-7,Y(12)))]
def elmo_m(h):mat(h,(-6,6,-6),(6,11,6),'aco',1);mat(h,(-5,11,-5),(5,12,5),'aco',2);mat(h,(-6,0,-6),(6,7,-1),'aco',2);ouro(h,(-6,6,-6),(6,7,6));mat(h,(-2,2,5),(2,9,10),'aco',3);ouro(h,(-1,8,5),(1,9.0,10));[bloco(h,(-1,12,z),(1,18-abs(z)*.5,z+3),TA) for z in(-5,-2,1)]
def labir(g,x,y,z,s=1):[g.caixa((x+a,y-b,z),(x+a+1,y-b+1,z+1),'#7ce8ff',LUZ,var=0) for b,l in enumerate(["#######","#.....#","#.###.#","#.#.#.#","#.#...#","#.#####"]) for a,q in enumerate(l) if q=='#']
MN=dict(mg='pele',ca='pele',bo='casco')
MINOS=dict(
 lavrador=A(f=CVM,pele='minom',co='verde',cinto=('couro','argola'),sa=('creme',5),avental='couroclaro',munheca='couro',D='forcadao',tipo='haste',xp=rab(PELES['minom'][1]),**MN,c=mf(olho='#5a3a1c',chifre=[('touro','osso',.6,7)],ch=[('aba','palha')],sob=2,x=lambda h:h.caixa((-6,-1,9),(-3,0,15),'#e0c060'))),
 machadeiro=A(f=CVM,pele='minor',forte=1,faixa='couro',cinto=('couro','argola'),sa=('couro',6),tanga=('azul',8,'V'),munheca='couro',omE='aco',D='machado_mino',tipo='haste',pelo_pe='couro',xp=rab(PELES['minor'][1]),**MN,c=mf(olho='#c8641a',argola=1,x=tufo('ruivo'))),
 arremessador=A(f=dict(CVM,w=7,h=15),pele='minob',forte=1,x=lambda g,F,Y:manchas(g),colar=1,cinto=('couro','argola'),sa=('trapo',5),tanga=('azul',7,None),munheca='couro',omD='couro',D='machadinha',E='machadinha',tipo='duas',pelo_pe='pelob',xp=rab(PELES['minob'][1],'preto'),**MN,c=mf(('#a87870','#c09088','#cc9c94','#e0b8b0'),olho='#3a78c8',ch=[('bandana','azul')],chifre=[],orelha=(6,.1,3),x=lambda h:(traco(h,[(4.5,6,0),(9,7,1),(12,10,2),(12.5,15,3)],2,.8,OSSO[2]),traco(h,[(-4.5,6,0),(-8,7,1)],2,1.8,OSSO[2]),bx(h,1,(1,3,4),(5,9,5),PELES['minom'][1],modo='pinta')))),
 anciao=A(f=dict(CVM,cv=12),pele='minob',ro='creme',ro2='azul',manto='azul',cinto=('couro','esm'),tanga=('creme',9,'V'),mg='creme',an='creme',boca_manga=1,mo='pele',D='cajado_sol',E='estrela_mao',tipo='magia',**{k:v for k,v in MN.items() if k!='mg'},c=mf('minob',olho='#6a9ab8',barba=('branco','cavanhaque',9),sobc='#ffffff',sob=4,rugas=1,chifre=[('carneiro','osso')],orelha=(5,-.4,3),ch=[('redondo',)] if 0 else [],x=junta_(tufo('branco',5)))),
 couracado=A(f=dict(FIS['mino'],w=9),pele='minom',tr='malha',pe='aco',cinto=('couro','rubi'),sa=('aco',6,1),tanga=('azul',9,'V'),an='aco',mo='couro',om='aco',D='martelo',E='escudo_mino',tipo='lamina',xp=rab(PELES['minom'][1]),mg='malha',ca='malha',bo='casco',pelo_pe='pelom',c=mf(olho='#e8a020',to='brilho',chifre=[('touro','osso',1.1,8)],x=elmo_m)),
 talos=A(f=dict(FIS['golem'],q=13,h=18,w=11),pele='pedra',pedra=(('#8a7f6c','#a09480','#aea28e','#c8beaa'),'#5e5546',0),cinto=('latao','rubi'),tanga=('azul',9,None),tw=4,pulso='latao',D='machado_rei',tipo='haste',grande=1.22,x=lambda g,F,Y:labir(g,-3.0,Y(13),F['d']),c=mf(('#968a76','#a89c88','#b6aa96','#d0c6b2'),pedra=(('#8a7f6c','#a09480','#aea28e','#c8beaa'),'#5e5546',0),to='brilho',olho='#7ce8ff',chifre=[('touro',OURO,1.3,7)],argola=1,sob=0,x=lambda h:(ouro(h,(-6,8,-6),(6,10,6)),h.caixa((-5,7,4),(5,8,7),'#8a7f6c'),labir(h,-3,9,99) if 0 else None))),
 chifre=A(f=dict(CVM,w=9,h=17,b=5),pele='minop',forte=1,faixa='couro',fs=-1,colar=1,x=pinta('#e8e0c8',((3,11,7,12),(3,9,7,10))),cinto=('couro','caveira'),sa=('pelom',5),tanga=('azul',9,'V'),tw=4,munheca='ferro',om='espinho',D='clava',tipo='lamina',pelo_pe='pelom',grande=1.18,xp=rab(PELES['minop'][1]),**MN,q=dict(parado={'armaD':(180,0,0,W),'bracoD':(-24,0,-14),'anteD':(-24,0,0)}),c=mf('minop',w=5,to='brilho',olho='#ffb52e',chifre=[('touro','osso',1.7,6)],argola=1,cic=1,x=junta_(tufo('preto',4),lambda h:[bx(h,s,(13,12,3),(17,15,8),T('ferro')[2],METAL,modo='pinta') for s in(-1,1)]))),
 oraculo=A(f=dict(CVM,w=6,b=3,h=15,cv=4),pele='minor',ro='marinho',ro2='azul',manto='marinho',x=estrelas,cinto=('ouro','esm'),tanga=('creme',9,'O'),mg='azul',an='azul',boca_manga=1,mo='pele',D='cajado_estrela',E='estrela_mao',tipo='magia',grande=1.12,c=mf('creme',w=5,focinho=(3,-1,3,4,'creme'),to='brilho',olho='#a8f0ff',sob=2,cab=('castanho','longo',10),ch=[('tiara',OURO,'#a8f0ff')],chifre=[('alto','osso',.75)],pint=('testa','#fff0a0'),x=aneis if 0 else None)),
 reimino=A(f=dict(FIS['mino'],w=10,h=18,b=5,p=4,q=16),pele='minom',tr='pele',forte=1,pe='latao',pe2='ferro',gola='pelo',cinto=('ouro','rubi'),sa=('marinho',7,1),tanga=('azul',11,'V'),tw=4,munheca='latao',om='latao',cp='azul',D='machado_rei',tipo='haste',grande=1.24,xp=rab(PELES['minom'][1],'castanho'),**MN,c=mf('minob',w=6,h=10,to='brilho',olho='#ffd23c',barba=('castanho','cavanhaque',7),chifre=[('touro','#3a3230',1.5,8)],ch=[('coroa',RUB)],argola=1,sob=4,x=lambda h:[bx(h,s,(15.4,14,2),(18,20,7),OUROC,METAL,modo='pinta') for s in(-1,1)])))
MINOS['oraculo']['c'].pop('x')
def cara_touro(pl,k=1.2,met=0):
    h=G(90,70,70,26);bloco(h,(-6,-5,-4),(6,5,6),pl,0,0);bloco(h,(-4,-6,6),(4,1,12),PAL['bege'] if not met else T('latao'),0,0,2);h.caixa((-5,4,-4),(5,8,5),fio('castanho') if not met else pix(T('latao')),0 if not met else METAL,var=0)
    for s in(-1,1):traco(h,[(s*5,4,0),(s*(5+6*k),4,3),(s*(6+8*k),7,8),(s*(5+8*k),11,12)],2.4,.8,OSSO[2] if not met else ACOC,METAL if met else 0);bx(h,s,(3,0,6),(6,2,7),'#ff7a2a',LUZ,var=0);bx(h,s,(2.5,2,6),(7,4,8),pl[0]);bx(h,s,(1,-3,12),(3,-1,12.9),'#1a1210');bx(h,s,(6,0,-2),(11,3,0),pl[1])
    h.caixa((-2,-8,12),(2,-3,13),OURO,METAL,var=0);h.caixa((-1,-7,12),(1,-4,13),0,modo='-');return h
TO=PELES['minor'];TOURO=dict(W=8,H=16,L=17,Q=11,r=3,pl=TO,ombro=2,corcova=5,casco=1,felpa=.05,pesc=(7,6,6),cara=lambda:cara_touro(TO),rabo=lambda:rabo_fino(TO,15,'castanho'),x=lambda g:(g.livre((-9,24,2),(9,33,17),lambda X,Y,Z:g.f[tuple((np.stack([X,Y,Z],-1)+g.o-.5).astype(int).reshape(-1,3).T)].reshape(X.shape),fio('castanho'),modo='pinta',var=0),mat(g,(-9,14,-14),(9,28,-1),'azul',1,0),[ouro(g,a,b) for a,b in(((-9,14,-14),(9,15,-1)),((-9,14,-2),(9,28,-1)),((-9,14,-14),(9,28,-13)))]),xpesc=lambda n:(mat(n,(-8,2,-7),(8,5,7),'couro'),[bx(n,s,(x,2,7),(x+2,4,9.5),ACOC,METAL) for s in(-1,1) for x in(1,5)]))
def ariete():
    P={};M='madeira';g=G(70,80,90,6)
    for s in(-1,1):
        mx(g,s,(9,8,-26),(13,12,26),M,1,0);[mx(g,s,(9,12,z),(12,38,z+3),M,2,0) for z in(-22,-1,19)];mx(g,s,(8,36,-26),(13,39,26),M,3,0);mx(g,s,(13,16,-20),(14,33,20),'azul',1,0);[bx(g,s,(13,y,-20),(14.0,y+1,20),OURO,METAL) for y in(16,32)];[bx(g,s,(13.9,28-i,-6+j*2),(15,29-i,-4+j*2),OUROC,METAL) for i,l in enumerate(["#....#","##..##","######",".####.","..##.."]) for j,q in enumerate(l) if q=='#']
        for i in range(14):bx(g,s,(14-i,39+i*.8,-28),(15-i+1,41+i*.8,28),lambda X,Y,Z,i=i:pix(T('couroclaro' if i%4 else 'couro'))(X,Y,np.floor(Z/3)),var=.03)
    for z in(-24,20):mat(g,(-10,8,z),(10,11,z+4),M,z,0)
    [traco(g,[(s*13,40,27),(s*16,44,30),(s*16,49,32)],1.6,.7,OSSO[2]) for s in(-1,1)];[g.caixa((s*2,28,z),(s*2+1,38,z+1),ACOE,METAL) for s in(-1,1) for z in(-14,12)];P['tronco']=(g,(0,8,0),None)
    b=G(90,70,120,30);tubo(b,-30,30,5.5,0,lambda X,Y,Z:pix(T(M))(X,Y,np.floor(Z/4)));[tubo(b,z,z+3,6.4,0,'latao') for z in(-26,-14,12,24)];P['tora']=(b,(0,24,2),'tronco');P['touro']=(cara_touro(T('ferro'),1.1,1),(0,0,34),'tora')
    for i,(x,z) in enumerate(((-16,-17),(16,-17),(-16,17),(16,17))):P['roda%d'%i]=(roda(9,2,M,'ferro',6,'latao'),(x,9,z),None)
    return P
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]:
        if n in("chifre", "oraculo", "reimino"):import herois,h_minos;herois.HEROIS[n]();continue   # os heróis ficam em h_minos.py
        if n in MINOS:faz_pessoa(n,MINOS[n])
        if n=='touro':faz_fera(n,TOURO,None,E2*1.22,q={k:dict(v,pesc=(66 if k!='golpe' else 84,0,0),cara=(-58 if k!='golpe' else -40,6,0),rabo=(18,0,0)) for k,v in FER.items()})
        if n=='ariete':maquina(n,ariete(),dict(parado={},anda={'tora':(0,0,0,0,0,-6),'roda0':(20,0,0),'roda1':(20,0,0)},golpe={'tora':(0,0,0,0,0,12)}),E2*1.12)
