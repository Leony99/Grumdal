# Heróis dos Mortos-Vivos
from herois import *
ALMA=luz2('#2ec46a','#c8ffc0')
def cavalo():   # corcel de osso e armadura negra, com crina, cauda e cascos de fogo verde
    pl=T('preto')
    def cara():
        h=G(50,70,70,30);f=pix(T('osso'));h.caixa((-4,-3,-4),(4,6,5),f,var=0);h.caixa((-3,-5,5),(3,3,15),f,var=0);h.caixa((-2.5,-6,12),(2.5,1,17),f,var=0);h.caixa((-3,-3,6),(3,-2,16),'#1c1612',0,'pinta',var=0);[bx(h,s,(1,-3.5,15),(2.4,-1.5,17),'#1c1612',modo='pinta',var=0) for s in(-1,1)]
        for s in(-1,1):bx(h,s,(3,1,1),(4.6,4,4),'#101410',var=0);bx(h,s,(3.4,2,1.6),(4.9,3.4,3.2),ALMA,LUZ,var=0);bx(h,s,(2,6,-4),(4,10,-2),f)
        mat(h,(-3,3,2),(3,5,14),'ferro',1,0);ouro(h,(-3,3,13),(3,5.5,14.4));h.cap((0,5,6),(0,14,10),1.7,.5,ACOC,METAL);return h
    def rb():g=G(40,70,40,54);[chama(g,(0,-6-i*5,-i*1.2),3.4-i*.4,9,FV,i) for i in range(5)];return g
    def corpo_(g):
        mat(g,(-8,16,-4),(8,35,16),'ferro',2,0);mat(g,(-8,14,-17),(8,31,-5),'azul',1,0);[ouro(g,(-9,a,b),(9,a+1,c)) for a,b,c in((13,-18,-4),(15,-5,17))];ouro(g,(-9,13,-18),(9,33,-17));caveira(g,0,26,15,2,0,FV[1])
    def pesc(n):
        mat(n,(-5,-4,2),(5,14,6),'ferro',3,0);[ouro(n,(-5,y,2),(5,y+1,7)) for y in(0,6,12)];[chama(n,(0,y,-5),2.6,8,FV,y) for y in(-3,2,7,12)]
    def casco(k,i,h):mat(k,(-4,-h+4,-4),(4,-h+9,4),'ferro',i,0);chama(k,(0,-h+2,0),3.4,7,FV,i)
    return fera(dict(W=7,H=14,L=17,Q=17,r=3,pl=pl,ombro=1,corcova=1,casco=1,pesc=(4,15,5),cara=cara,rabo=rb,x=corpo_,xpesc=pesc,xpata=casco))
def espadao(c=FV[2]):
    g=G(50,110,30,18);g.livre((-7,4,-1),(7,54,1),lambda X,Y,Z:abs(X)<np.where(Y>46,4.2-(Y-46)*.5,4.2+(np.floor(Y/5)%2)*.8),lambda X,Y,Z:np.where((abs(X)>3)[...,None],H('#9aa8b4'),H('#39424e')),METAL,var=.05);g.caixa((-1,7,-1.4),(1,44,1.4),ALMA,LUZ,var=0);mat(g,(-11,2,-2),(11,5,2),'ferro',1);[g.cap((s*10,3,0),(s*14,9,0),1.8,.6,T('ferro')[3],METAL) for s in(-1,1)];caveira(g,0,4,0,1,0,FV[1]);g.caixa((-1,-10,-1),(1,2,1),COUROE);mat(g,(-2,-13,-2),(2,-10,2),'ferro',1);return golpes.vira(g)
@heroi
def semcabeca():   # cavaleiro decapitado montado num corcel espectral, com a própria caveira na mão
    F=dict(w=7,d=5,q=14,h=17,b=3,la=10,lf=9,lm=4,t=6,p=3,cz=0)
    def pesc(h):
        mat(h,(-5,-2,-5),(5,3,5),'ferro');ouro(h,(-6,2,-6),(6,3.4,6));h.caixa((-3,2,-3),(3,4,3),'#0c100c',var=0);chama(h,(0,2,0),4.6,15,FV)
    o=A(f=F,pele='osso',tr='malha',pe='preto',pe2='ferro',cinto=('couro','caveira'),sa=('marinho',5,1),mg='malha',an='ferro',mo='preto',ca='ferro',bo='aco',D='espada_g',E='elmo_mao',tipo='montado',golpe='corte',semxale=1,c=dict(sem=1,x=pesc))
    P=pessoa(o);P['armaD']=(espadao(),*P['armaD'][1:]);capona(P,F,'azul',L=27,larg=3,rasga=7)
    for s,l in((-1,'D'),(1,'E')):placas(P['braco'+l][0],s,3,'ferro',3,3,'#5cff8a',LUZ,esp=3,ce=T('ferro')[3])
    e=G(40,60,40,20);caveira(e,0,7,0,2,0,FV[1]);mat(e,(-5,11,-5),(5,15,5),'ferro');ouro(e,(-6,11,-6),(6,12,6));chama(e,(0,13,0),3.4,11,FV);P['armaE']=(e,*P['armaE'][1:])
    B=cavalo();K,ex=golpes.tudo(P,o);E=E2*1.06;C={}
    for k,v in K.items():
        b=dict(FER['anda' if k=='anda' else 'golpe' if k in('golpe','fim') else 'parado']);t=-min(0,b.get('tronco',(0,0,0))[0]);v['capona']=(34 if k=='anda' else 20,0,0);v=dict(v,**({'armaE':(0,0,0,W)}))
        C[k]=[(B,b,E,(0,0,0)),(P,v,E,(0,(31-F['q']+t*.1)*E,(-4-t*.1)*E))]
    salva('semcabeca',C,ex)
@heroi
def dama():   # espectro alto: saia que se desfaz em fiapos, véu e cabelo subindo, coroa fina
    fan=lambda X,Y,Z:mist('#9ad8ea','#f4ffff',np.round(acaso(X,np.floor(Y/2),Z)*3)/3)
    def cabelo(h):
        f=fio('gelo')
        for i,a in enumerate(np.linspace(-1.5,1.5,9)):
            pr=None
            for t in np.linspace(0,1,14):p=(np.sin(a)*(5+13*t)+2*np.sin(t*5+i),9+np.cos(a)*(2+13*t)+2*np.sin(t*4+i*2),-3-7*t);pr and h.cap(pr,p,2.3*(1-t*.75),2.3*(1-t*.8),f,modo='novo',var=0);pr=p
        mat(h,(-6,8,-6),(6,10,6),'aco',1,0);[traco(h,[(x,10,z),(x*1.15,15+b,z*1.1)],1.1,.5,GEL,CRISTAL,var=0) for x,z,b in((0,6,7),(-3.4,6,3),(3.4,6,3),(-6,3,2),(6,3,2))];joia(h,0,9,6,1,'#67ccff',LUZ)
        for s in(-1,1):bx(h,s,(2,1,4),(3,4.8,5.3),'#67ccff',LUZ,modo='pinta',var=0)
    F=dict(w=4,d=3,q=22,h=14,b=2,la=10,lf=10,lm=4,t=8,p=2,cz=0)
    o=A(f=F,pele='fantasma',ro='gelo',ro2='azul',flutua=1,cinto=('aco','esm'),mg='gelo',an='gelo',mo='pele',garra='#e8fbff',E='raio_g',tipo='magia',semxale=1,c=dict(w=5,h=10,cab=('branco','longo',14),to='brilho',olho='#c8f8ff',nariz=[(2,3,5,1)],sob=1,sobc='#8ab0bc',boca='labio',bc='#3a6a94',bochecha=0,x=cabelo))
    P=pessoa(o);g=P['tronco'][0];g.caixa((-30,-14,-30),(30,13,30),0,modo='-')
    c=G(70,90,60,50)   # saia em tiras que afinam para baixo
    for i,a in enumerate(np.arange(0,2*pi,pi/9)):
        L=22+acaso(i,3)*17;BR=pix(('#7ab4c8','#a8d4e2','#c4e4ee','#e4f6fa'));pr=None
        for t in np.linspace(0,1,14):r=5.5+5.5*np.sin(t*2.2);p=(np.sin(a+t*.7)*r,-L*t,np.cos(a+t*.7)*r*.8-6*t*t);pr and c.cap(pr,p,2.3*(1-t*.75),2.3*(1-t*.8),pix(T('azul')) if i%3==0 else BR,0,modo='novo',var=0);pr=p
    P['cauda']=(c,(0,15,0),'tronco')
    for s,l in((-1,'D'),(1,'E')):   # manga comprida em farrapos
        b=P['ante'+l][0];[b.livre((-4,-9-L,z),(4,-4,z+2),lambda X,Y,Z:abs(X)<4+Y*.06,pix(('#7ab4c8','#a8d4e2','#c4e4ee','#e4f6fa')),var=0) for z,L in((-4,13),(-2,9),(2,4))];ouro(b,(-4,-4,-5),(4,-3,4)) if 0 else mat(b,(-4,-4,-5),(4,-3,4),'aco',1,0);placas(P['braco'+l][0],s,2,'aco',2,1,'#67ccff',LUZ,friso='gelo')
    f2=lambda X,Y,Z:mist('#8fd4e8','#f4ffff',np.round(acaso(X,Y,Z)*2)/2)
    for i,(x,y,z,s) in enumerate(((-26,33,-6,1),(25,40,-8,-1))):
        g=G(34,50,44,26);g.elip((0,2,0),(4.6,5.2,4.6),f2,CRISTAL,var=0);[bx(g,q,(1,2,3),(3,4.4,5),'#0f2430',var=0) for q in(-1,1)];g.caixa((-1.4,-2,3),(1.4,.6,5),'#0f2430',var=0);traco(g,[(0,-2,-1),(s*2,-7,-4),(-s*1,-13,-8),(s*2,-18,-11)],3.4,.6,f2,CRISTAL,var=0);P[f'fant{i}']=(g,(x,y,z),'tronco')
    K,ex=golpes.tudo(P,o)
    for k,v in K.items():v['cauda']=(26,0,0) if k=='anda' else (14,0,0) if k in('golpe','fim') else (0,0,0)
    E=E2*1.18;salva('dama',{k:[(P,v,E,(0,20*E,0))] for k,v in K.items()},ex)
def cajado_lich():
    g=G(70,160,50,48);haste(g,-24,38,'ferro',1);[mat(g,(-2,y,-2),(2,y+1,2),'aco',0,0) for y in(-22,-8,6,22,34)];caveira(g,0,42,0,2,0,'#8af0ff');[traco(g,[(s*3,38,0),(s*10,42,0),(s*12,52,0),(s*6,61,0)],1.7,.6,T('ferro')[3],METAL) for s in(-1,1)];[cristal(g,(x*.4,47,z),(x,60+b,z),2.4) for x,z,b in((0,0,9),(-4,-1,2),(4,-1,2))];return g
@heroi
def lich():   # rei esquelético altíssimo, gola de gelo em leque e costelas abertas com o coração gelado
    def caraL(h):
        f=pix(T('osso'));h.caixa((-5,3,-5),(5,12,5),f,var=0);h.caixa((-4,-4,-1),(4,3,5),f,var=0);h.caixa((-3,-7,1),(3,-4,5),f,var=0)
        for s in(-1,1):bx(h,s,(1,4,3),(4.4,7.6,6),'#0c1418',var=0);bx(h,s,(1.8,4.8,4),(3.4,6.4,6.2),'#a8f4ff',LUZ,var=0);bx(h,s,(0,7.6,4),(5,9,6.4),T('osso')[0]);bx(h,s,(4,-3,-2),(5.2,2.6,4),0,modo='-')
        h.caixa((-.9,1.6,4),(.9,3.9,6),'#0c1418',var=0);h.caixa((-3,-1.6,4),(3,-.6,5.4),'#0c1418',var=0);[h.caixa((x,-3,4),(x+1,0,5.5),OSSO[3],var=0) for x in(-3,-1,1)]
        f=fio('gelo');[h.caixa((-r,a,2),(r,b,6.4),f,var=0) for r,a,b in((2.6,-10,-5),(1.6,-16,-10))]
        mat(h,(-6,9,-6),(6,12,6),'ferro',1,0);h.caixa((-6,11,-6),(6,12.3,6),ACOC,METAL);joia(h,0,10,6,2,'#8af0ff',LUZ)
        for x,z,b in((0,6,15),(-5.5,5,8),(5.5,5,8),(-7,0,11),(7,0,11),(-5,-6,8),(5,-6,8),(0,-7,13)):cristal(h,(x,11,z),(x*1.35,13+b,z*1.2),1.9)
    def peito(g,F,Y):
        d=F['d'];y1=F['q']+F['h'];g.caixa((-4,Y(3),0),(4,Y(12.5),d+2),0,modo='-');g.caixa((-4,Y(3),-1),(4,Y(12.5),0),'#0c1418',0,'pinta',var=0);g.elip((0,Y(8),2),(2.6,3.2,2.2),GEL,LUZ,var=0)
        for i,yy in enumerate(range(int(Y(4)),int(Y(12)),2)):[bx(g,s,(1.6,yy-i*0,d),(5,yy+1,d+1.4),OSSO[2]) for s in(-1,1)]
        g.caixa((-1,Y(11),d),(1,Y(13),d+1.6),OSSO[3])
    def gola(P,o,F):
        g=G(80,70,40,20)
        for a in np.linspace(-1.35,1.35,9):L=23-abs(a)*5;x,y=np.sin(a),np.cos(a);cristal(g,(x*5,y*3,0),(x*L,y*L,-5),3.0,luz2('#4aa8d8','#d8f8ff'))
        mat(g,(-8,-4,-3),(8,4,1),'ferro',1,0);P['gola']=(g,(0,F['q']+F['h']-1,-F['d']-1),'tronco')
    F=dict(w=6,d=4,q=23,h=17,b=2,la=12,lf=11,lm=4,t=9,p=2,cz=2,cv=4)
    o=A(f=F,pele='osso',ro='marinho',ro2='azul',tr='marinho',x=peito,cinto=('aco','caveira'),tanga=('azul',14,'Y'),mg='marinho',an='ferro',mo='pele',bo='aco',garra=OSSO[3],D='cajado_gelo',E='raio_g',tipo='magia',semxale=1,xp=gola,c=dict(sem=1,x=caraL))
    P=pessoa(o);P['armaD']=(cajado_lich(),*P['armaD'][1:]);capona(P,F,'azul',larg=7,rasga=8)
    for s,l in((-1,'D'),(1,'E')):a=P['braco'+l][0];placas(a,s,2,'ferro',3,2,'#8af0ff',LUZ,friso='aco');[cristal(a,(s*x,4,z),(s*(x*1.7+1),4+b,z),1.9) for x,z,b in((0,-1,9),(4,1,7),(-2,2,5))]
    fecha('lich',P,o,1.17,q={'*':dict(gola=(-8,0,0))})
if __name__=='__main__':roda_()
