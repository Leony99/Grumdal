from r_anoes import *
def of(**k):return dict(dict(w=5,h=9,d=5,ye=5,to='amarelo',nariz=[(4,3,5,1),(2,4,6,1)],queixo=(6,-2,3,2),by=0,boca='larga',sob=4,sobc='#241c16',orelha=(5,.55,4),presas=[(2,0,4,2)],bochecha=0),**k)
def tatu(cor):
    def f(g,F,Y):
        z=F['d']+1;[bx(g,s,(2+i,Y(11)-i,z-1),(3+i,Y(13)-i,z),cor,modo='pinta',var=0) for s in(-1,1) for i in range(4)];[bx(g,s,(2,Y(k),z-2),(5,Y(k)+1,z),cor,modo='pinta',var=0) for s in(-1,1) for k in(8.5,)]
    return f
def penas(h):[h.caixa((5+i,1-i*2,-5-i),(6+i,8-i,-3-i),c) for i,c in enumerate(('#2b62cf','#f0ece2','#2b62cf'))]
ORCS=dict(
 servente=A(f='orc',pele='orcesc',co='couro',cinto=('couro','argola'),sa=('creme',4),avental='couroclaro',munheca='couro',ca='bege',bo='couro',D='picareta',tipo='lamina',c=of(ch=[('bandana','azul')],triste=1,sob=2,presas=[(3,0,2,1)],nariz=[(4,2,5,2),(2,4,6,1)],orelha=(5,-.2,4))),
 bruto=A(f='orc',pele='orc',forte=1,faixa='couro',colar=1,cinto=('couro','caveira'),sa=('pelo',4),tanga=('azul',6,None),munheca='couro',omE='espinho',ca='calca',bo='couro',bp=1,D='machadao',tipo='haste',c=of(cab=('preto','coque'),pint=('risco','#2b62cf'),presas=[(2,0,5,2)],cic=1)),
 cacador=A(f='orc',pele='orcama',cor='couro',manto='pelo',cinto=('couro','caveira'),sa=('pelo',3),tanga=('azul',5,None),munheca='couro',ca='calca',bo='couro',bp=1,D='flecha',E='arco_o',tipo='arco',c=of(w=5,cab=('castanho','moicano',4),pint=('mascara','#a82a20'),orelha=(6,.8,3),nariz=[(2,3,6,2)],queixo=(5,-2,3,2),presas=[(2,0,3,1)],sob=3,brinco=1)),
 xama=A(f='orc',pele='orcazul',colar=1,cinto=('couro','caveira'),sa=('marinho',9,1,'barra'),tanga=('azul',10,'Y'),tw=3,manto=None,om='pelo',cp='azul',munheca='couro',ca='marrom',bo='couro',D='cajado_osso',E='raio_v',tipo='magia',bolsa=(-1,1),c=of(ch=[('pelete',)],chifre=[('galhada','osso',.8)],barba=('branco','cavanhaque',3),sobc='#e8e9e8',rugas=1,to='brilho',olho='#a8ffb8',queixo=(5,-1,3,2),presas=[(3,0,4,1)])),
 ogro=A(f='ogro',pele='orcama',forte=1,barriga=3,faixa='couro',cinto=('couro','caveira'),sa=('pelo',4),tanga=('azul',7,None),tw=4,munheca='couro',omE='caveira',ca='marrom',bo='couro',D='clava',tipo='lamina',grande=1.22,q=dict(parado={'armaD':(180,0,0,W),'bracoD':(-24,0,-14),'anteD':(-24,0,0)}),c=of(w=6,h=9,d=5,cab=('castanho','lados'),ye=5,queixo=(8,-3,3,3),nariz=[(5,3,5,2),(3,5,6,1)],presas=[(5,0,5,2),(1,0,2,1)],orelha=(3,.2,3),sob=4,brinco=-1)),
 duelista=A(f='orc',pele='orc',forte=1,x=tatu('#b02a20'),faixa='couro',gola='pelo',cinto=('couro','rubi'),sa=('azul',5),tanga=('marinho',8,'X'),munheca='couro',mo='couro',omE='couro',ca='marrom',bo='couro',D='cimitarra',E='cimitarra',tipo='duas',grande=1.12,c=of(cab=('preto','trancas',9),barba=('preto','cavanhaque',2),ch=[('tapa','x',-1)],cic=1,queixo=(5,-1,3,2),nariz=[(3,3,6,2)],presas=[(3,0,4,1)],orelha=(7,.7,3),brinco=1)),
 vidente=A(f=dict(FIS['orc'],w=6,b=3,h=14),pele='orcazul',ro='marinho',ro2='azul',manto='pelob',cinto=('couro','caveira'),tanga=('azul',8,'X'),mg='azul',an='azul',boca_manga=1,mo='pele',D='cajado_osso',E='raio_v',tipo='magia',grande=1.1,c=of(w=5,cab=('branco','longo',12),chifre=[('galhada','osso',.55)],ch=[('tiara',)],to='brilho',olho='#d0ffd8',queixo=(4,-1,3,1),boca='labio',bc='#6a2a5a',by=0,presas=[(2,0,2,1)],nariz=[(2,3,6,1)],sob=1,orelha=(5,.4,3),pint=('testa','#e8f0f0'),sobc='#c4c6c6')),
 senhor=A(f=dict(FIS['orc'],w=8,h=16),pele='orc',tr='malha',pe='ferro',pe2='preto',cinto=('couro','caveira'),sa=('marinho',7,1,'barra'),tanga=('azul',10,'Y'),mg='marinho',an='ferro',mo='preto',om='espinho',cp='marinho',gola='pelop',ca='calca',bo='aco',D='machado_d',tipo='haste',grande=1.2,c=of(cab=('preto','longo',4),barba=('preto','cheia'),ch=[('coroa',RUB,'#5d6670')],chifre=[('touro','osso',.9,8)],queixo=(6,-1,3,2),presas=[(3,0,6,2)],sob=4,by=1)))
LOBO=dict(W=6,H=11,L=15,Q=13,r=2,pl=PAL['pelo'],ombro=1,corcova=2,ventre=PAL['pelob'],felpa=.13,pesc=(4,9,5),pata=PAL['pelob'],cara=lambda:cara_fera(PAL['pelo'],w=4,hh=8,claro=PAL['pelob'],ore=(5,3),olho='#ffb81a',luz=1,felp=.1),rabo=lambda:rabo_peludo(PAL['pelo'],15,3.2,'#f0ece0'),
 x=lambda g:(mat(g,(-7,17,-8),(7,26,2),'azul',2,0),ouro(g,(-7,17,-8),(7,18,2)),mat(g,(-4,24,-7),(4,27,1),'couro')),xpesc=lambda n:(mat(n,(-5,2,-6),(5,5,6),'couro'),[bx(n,s,(x,1,5.5),(x+2,3,7.5),OSSO[2]) for s in(-1,1) for x in(0,3)]))
CAVLOBO=A(f='orc',pele='orc',faixa='couro',cinto=('couro','caveira'),tanga=('azul',5,None),munheca='couro',omD='pelo',ca='calca',bo='couro',bp=1,D='lanca_o',tipo='montado',c=of(cab=('castanho','espeto',6),pint=('risco','#b02a20'),orelha=(6,.3,4),presas=[(1,0,4,1),(4,0,3,1)]))
def mamute():
    pl=PAL['pelom'];M='madeira'
    def cara():
        h=G(80,90,80,56);bloco(h,(-8,-8,-6),(8,10,6),pl,0,0);bloco(h,(-6,10,-5),(6,14,4),pl,0,0,2);h.caixa((-7,11,-6),(7,13,6),fio('castanho'),var=0)
        for s in(-1,1):bx(h,s,(8,-6,-3),(12,6,-1),pl[2]);bx(h,s,(9,-4,-2),(11,4,-.9),mist(pl[1],'#c08a70',.5));bx(h,s,(4,1,6),(7,3,7),'#ffc21a');bx(h,s,(5,1,6),(6,3,7.0),'#1a120c');bx(h,s,(3,3,6),(8,5,8),pl[0]);traco(h,[(s*6,-6,5),(s*8,-14,10),(s*10,-19,19),(s*8,-17,28),(s*4,-12,33)],2.6,1.1,OSSO[2]);[h.livre((-14,-26,z),(14,0,z+2),lambda X,Y,Z,s=s:(X*s>5)&(X*s<13)&(h.f[tuple((np.stack([X,Y,Z],-1)+h.o-.5).astype(int).reshape(-1,3).T)].reshape(X.shape)),T('ferro')[2],METAL,'pinta',var=.05) for z in(12,20)]
        for i in range(24):r=3.4-i*.075;z=8+np.sin(i*.17)*3+(max(0,i-17)*1.0);bloco(h,(-r,-i-2,z-r),(r,-i-1,z+r),pl if i%3 else(pl[0],)*2,0,0,i)
        mat(h,(-9,5,-7),(9,8,7),'couro');caveira(h,0,8,5,1);felpa(h,.10,2);return h
    def corpo_(g):
        franja(g,(-13,13,-20),(13,30,16),'pelom',8,3);mat(g,(-13,24,-12),(13,41,6),'azul',1,0);[ouro(g,(-13,24,-12),(13,25,6)),ouro(g,(-13,24,-12),(13,41,-11)),ouro(g,(-13,24,5),(13,41,6))]
        for s in(-1,1):
            for i,l in enumerate([".####.","######","#.##.#","######",".#..#."]):[bx(g,s,(12.9,36-i,-6+j),(14,37-i,-5+j),OSSO[2]) for j,q in enumerate(l) if q=='#']
        mat(g,(-11,41,-14),(11,43,6),M,1,0)
        for a,b in(((-11,43,-14),(-9,52,-12)),((9,43,-14),(11,52,-12)),((-11,43,4),(-9,52,6)),((9,43,4),(11,52,6)),((-11,48,-14),(11,50,-12)),((-11,48,-14),(-9,50,6)),((9,48,-14),(11,50,6))):mat(g,a,b,M,2,0)
        [g.caixa((x,52,z),(x+1,56,z+1),OSSO[2]) for x in(-10.5,9.5) for z in(-13,5)];franja(g,(-12,43,-15),(12,47,-11),'pelo',2)
        for s in(-1,1):g.caixa((s*10-.5,50,-14),(s*10+.5,68,-13),COUROE);mat(g,(s*10-5,54,-13),(s*10+5,66,-12),'azul',3,0);ouro(g,(s*10-6,66,-14),(s*10+6,67,-12));caveira(g,s*10,60,-13,1)
    o=dict(W=11,H=22,L=18,Q=17,r=4,pl=pl,ombro=1,corcova=6,anca=1,felpa=.14,pesc=(8,6,6),cara=cara,rabo=lambda:rabo_fino(pl,12,'castanho'),x=corpo_,garra=OSSO[0],xpata=lambda k,i,h:franja(k,(-5,-h+3,-5),(5,-h+12,6),'pelom',4,i));P=fera(o);P['pesc']=(P['pesc'][0],(0,36,16),'tronco');return P
def catapulta():
    P={};g=G(70,80,80,6);M='madeira'
    for s in(-1,1):
        mx(g,s,(7,7,-24),(11,11,24),M,1,0);[g.caixa((s*9-2,10+i,q*(13-i*.45)-2),(s*9+2,11+i,q*(13-i*.45)+2),PAL[M][(i//3)%4]) for i in range(28) for q in(-1,1)];[mat(g,(s*9-3,y,-q),(s*9+3,y+2,q),'pelo',1,0) for y,q in((18,12),(30,6))];mat(g,(s*9-3,34,-4),(s*9+3,40,4),M,2,0);caveira(g,s*9,44,1,2);traco(g,[(s*9,9,22),(s*9,10,29),(s*9,13,34)],2.4,.7,OSSO[2]);mx(g,s,(12,18,-7),(13,30,7),'azul',1,0);ouro(g,*[tuple(q) for q in((min(s*12,s*13),18,-7),(max(s*12,s*13),19,7))])
    for z in(-22,-2,18):mat(g,(-9,7,z),(9,10,z+4),M,z,0)
    [g.caixa((x,10,z),(x+1,15,z+1),ACOC,METAL) for x in range(-8,9,4) for z in(24,)];mat(g,(-11,33,-1.5),(11,36,1.5),'ferro');mat(g,(-3,32,-3),(3,38,3),'couro');P['tronco']=(g,(0,8,0),None)
    b=G(30,50,100,20);mat(b,(-2,-2,-38),(2,2,12),M,0,0);[mat(b,(-3,-3,z),(3,3,z+2),'couroclaro',1,0) for z in(-28,-18,-8,4)];mat(b,(-6,2,-42),(6,4,-32),'ferro');mat(b,(-6,4,-42),(6,6,-40),'ferro');b.elip((0,7,-37),(4.6,4.4,4.6),'#4a4448',var=.15);chama(b,(0,9,-37),4,9);pedras(b,(-6,-10,8),(6,0,18),T('pedra'),T('pedra')[0],5);P['alav']=(b,(0,35,0),'tronco')
    for i,(x,z) in enumerate(((-15,-16),(15,-16),(-15,16),(15,16))):P['roda%d'%i]=(roda(9,2,'madeira','ferro',5,'osso','osso'),(x,9,z),None)
    return P
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]:
        if n in("duelista", "vidente", "senhor"):import herois,h_orcs;herois.HEROIS[n]();continue   # os heróis ficam em h_orcs.py
        if n in ORCS:faz_pessoa(n,ORCS[n])
        if n=='lobo':faz_fera(n,LOBO,CAVLOBO,E2*1.12,E2*.95,27)
        if n=='mamute':faz_fera(n,dict(P=mamute()),None,E2*1.2,q={k:dict(v,pesc=(8 if k!='golpe' else -8,0,0),cara=(0,6,0)) for k,v in FER.items()})
        if n=='catapulta':maquina(n,catapulta(),TRB,E2*1.12)
