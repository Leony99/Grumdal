# Demônios em "Brasa viva": carvão rachado com fogo por dentro
from r_goblins import *
import golpes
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
PELES.update(carvao=('#1a1517','#262022','#342b2d','#4d4143'),cinzav=('#2c292c','#3b373a','#4a4548','#686165'))
PAL.update(carvao=PELES['carvao'],cinzav=PELES['cinzav'],trapo2=('#1d1618','#2b2124','#3a2d30','#54434a'),brasav=('#5a1408','#8a240a','#c2400e','#f07a1e'))
AM,LA,CL='#ffb52e','#ff7a18','#fff0a0'
CH_='#4d4143'
# rosto: olhos = lista (x0,x1,y0,y1,cor) contada do meio; boca idem; testa = sobrancelha de carvão
OLHO=dict(
 bravo=((1,3,5,7,CL),(2,5,6,8,AM),(4,6,7,9,AM)),
 triste=((2,4,5,7,CL),(1,3,6,8,AM),(4,6,4,6,AM)),
 fino=((1,3,5,6,CL),(3,5,6,7,AM),(5,6,7,8,AM)),
 redondo=((1,5,4,8,LA),(2,4,5,7,CL)),
 fenda=((1,5,6,7,CL),(2,4,5,6,AM)),
 alto=((1,3,4,8,AM),(2,3,5,7,CL),(3,4,6,9,LA)),
 duplo=((1,3,4,5.9,CL),(2,5,6,8,AM),(3,5,9,10,LA)),
 poco=((2,4,5,7,CL),(1,2,5,7,LA),(4,5,6,8,LA)))
def boca(h,k):
    c=lambda x0,x1,y0,y1,q:h.caixa((x0,y0,4),(x1,y1,5.8),q,LUZ,var=0)
    if k=='serra':[c(x,x+1,1+x%2,3+x%2,(LA,'#ffd860')[x%2]) for x in range(-5,5)]
    elif k=='sorriso':[c(x,x+1,1+(abs(x+.5)>3),2.9+(abs(x+.5)>3),(LA,'#ffd860')[x%2]) for x in range(-5,5)]
    elif k=='triste':[c(x,x+1,2-(abs(x+.5)>2),3-(abs(x+.5)>2),LA) for x in range(-3,3)]
    elif k=='labio':[c(x,x+1,2+(abs(x+.5)>2),3+(abs(x+.5)>2),'#ffd860') for x in range(-3,3)]
    elif k=='grito':c(-3,3,0,4,LA);c(-2,2,1,3,CL);[h.caixa((x,3,5),(x+1,4,6.4),CH_) for x in(-3,0,2)]
    elif k=='grade':c(-4,4,1,4,LA);[h.caixa((x,1,5),(x+1,4,6.4),PELES['carvao'][1]) for x in(-3,-1,1,3)]
    elif k=='bigorna':c(-5,5,1,2,AM);[c(s*4-.5 if s>0 else -4.5,(s*4+.5) if s>0 else -3.5,2,4,LA) for s in(-1,1)]
    elif k=='dentes':c(-4,4,0,3,LA);[h.caixa((x,(1.5 if x%4 else 0),5),(x+1,3 if x%4 else 1.5,6.4),PELES['cinzav'][3]) for x in range(-4,4,2)]
def rosto(o='bravo',b='serra',fogo=(3.4,11),testa=1,extra=None):
    def f(h):
        for x0,x1,y0,y1,c in OLHO[o]:[bx(h,s,(x0,y0,4),(x1,y1-.05,5.9),c,LUZ,var=0) for s in(-1,1)]
        if testa and o not in('triste','redondo'):[bx(h,s,(0,8,4),(6,10,6.5),PELES['carvao'][1]) for s in(-1,1)]
        if o=='triste':[bx(h,s,(i,10-i*.6,4),(i+1,11-i*.6,6.4),PELES['carvao'][1]) for s in(-1,1) for i in range(6)]
        b and boca(h,b);fogo and chama(h,(0,8,-1),*fogo);extra and extra(h)
    return f
def cb(x,chif=(),**q):return df(**dict(dict(w=6,h=10,d=5,to='nada',nariz=[],queixo=None,boca='nada',sob=0,presas=None,chifre=list(chif),orelha=None,x=x),**q))
def junta(*fs):return lambda P,o,F:[f(P,o,F) for f in fs]
def asas_brasa(P,o,F):   # rachaduras acesas na pele da asa e pontas queimando
    for l in 'DE':
        g=P['asa'+l][0];I=np.argwhere(g.f);p=I-g.o+.5;x=abs(p[:,0]);y=p[:,1];m=(abs(np.sin(x*.16+y*.10+np.sin(y*.28)*.9))<.16)&(np.sin(x*.21-y*.17)>-.35);J=tuple(I[m].T);g.c[J]=LAVA(*p[m].T);g.t[J]=LUZ
ASA_=(PELES['carvao'][0],'#2b2022','#3a2a2a','#57403c')
def acende(nome,de=-99,so=None):   # fio da arma em brasa
    def f(P,o,F):
        g=P[nome][0];c=g.c;m=g.f&(g.t==METAL)&(c[...,2]>=c[...,0]-.02);I=np.argwhere(m);viz=np.zeros(len(I),bool)
        for v in(so or((1,0,0),(-1,0,0),(0,1,0),(0,-1,0))):viz|=~g.f[tuple(np.clip(I+v,0,np.array(g.f.shape)-1).T)]
        I=I[viz&(I[:,1]-g.o[1]>de)];J=tuple(I.T);g.c[J]=LAVA(*(I+.5).T);g.t[J]=LUZ
    return f
# a unidade comum usa a mesma base: corpo de carvão rachado, olhos e boca em brasa. Os três heróis têm função própria, mais abaixo
MINI={k:{'bracoD':(-20,0,-34),'anteD':(-64,-16,0),'armaD':(0,0,0,W)} for k in('parado','anda')}|dict(golpe={'bracoD':(-60,0,-20),'anteD':(-40,0,0),'armaD':(0,0,0,W)})
VOA=dict(anda={'tronco':(60,0,0),'cabeca':(-48,0,0),**golpes.voo(24,14),'pernaD':(50,0,0),'pernaE':(58,0,0),'canelaD':(20,0,0),'canelaE':(14,0,0),'bracoD':(-30,0,-24),'bracoE':(-20,0,24)})
V=((-3,10,-1,6),(3,10,1,5),(-1,6,2,2));PEDRA=(T('rocha'),('#ff6a10','#ffd860'),LUZ)
def junta(*fs):return lambda P,o,F:[f(P,o,F) for f in fs]
DEM=dict(
 servo=A(f=dict(FIS['demonio'],cv=12,cz=2),pele='carvao',x=veias(0,LAVA,V),faixa='couro',cinto=('couro','argola'),sa=('trapo',5),tanga=('azul',5,None),munheca='couro',ca='trapo2',bo='pele',D='pa',E='cristais',tipo='magia',xp=dorso,c=cb(rosto('triste','triste',(2.2,7)),[('diabo',CH_,.45)])),
 diabrete=A(f='diabrete',pele='carvao',x=veias(0,LAVA,V),sa=('trapo2',3),tanga=('azul',5,None),garra='#ff8a1e',xp=cauda(CH_),D='fogo_mao',E='fogo_mao',tipo='magia',q=MINI,c=cb(rosto('bravo','serra',(2.8,9)),[('diabo',CH_,.8)]),cinto=('couro','argola'),munheca='couro',bo='pele'),
 guarda=A(f='demonio_g',pele='carvao',tr='malha',pe='preto',pe2='ferro',x=veias(1,LAVA),cinto=('couro','caveira'),sa=('marinho',6,1),tanga=('azul',9,'X'),mg='ferro',an='ferro',mo='pele',om='espinho',ca='ferro',bo='aco',D='tridente',E='escudo_demonio',tipo='haste',xp=acende('armaD',20),c=cb(rosto('fenda','grade',(3.6,12)),[('touro',CH_,1.1,8)])),
 bruxa=A(f=dict(FIS['humano'],w=5,b=2),pele='carvao',ro='trapo2',ro2='carvao',cor='ferro',cort=12,om='caveira',cinto=('couro','caveira'),tanga=('azul',8,'S'),mg='trapo2',an='trapo2',boca_manga=1,mo='pele',D='cajado_brasa',E='fogo_mao',tipo='magia',c=cb(rosto('fino','labio',None,1,lambda h:[chama(h,(0,8,-2),4.6,10),chama(h,(0,15,-5),3,10,s=2)]),[('carneiro',CH_)],w=5)),
 gargula=A(f=dict(FIS['demonio'],cv=12,cz=2),pele='cinzav',forte=1,cinto=('couro','caveira'),sa=('trapo2',4),tanga=('azul',5,None),munheca='couro',garra='#ff8a1e',bo='pele',asas=(46,34,ASA_,CH_),xp=junta(cauda(CH_),asas_brasa),tipo='punho',q=VOA,x=veias(1,LAVA,V),c=cb(rosto('alto',None,(2.2,6),1,lambda h:(pele(h,(-3,0,4),(3,4,8),PELES['cinzav'],5),pele(h,(-2,-2,5),(2,1,9),PELES['cinzav'],6),h.caixa((-3,.5,7),(3,1.5,8.6),LA,LUZ,var=0))),[('tras',CH_,1.1)],w=5,h=9,orelha=(7,.9,4))),
 infernal=A(f=dict(FIS['golem'],h=18),pele='carvao',pedra=PEDRA,cinto=('couro','caveira'),tanga=('azul',8,None),tipo='punho',grande=1.16,x=lambda g,F,Y:[chama(g,(x,F['q']+F['h']-1,z),3,h_) for x,z,h_ in((-8,-2,9),(8,-2,9),(0,-5,13))],c=dict(w=6,h=9,d=5,ye=4,pedra=PEDRA,to='nada',pele='carvao',olho='#ffe070',boca='nada',sob=0,bochecha=0,chifre=[('touro','#3c3740',1.25,7)],x=rosto('poco','dentes',(4.2,13)))))
PCV=PELES['carvao']
def cara_cao(f=0,olho=CL,foc=(3,-3,1,7)):
    def x(h):
        [traco(h,[(s*4,4,-1),(s*(6+f),7,-3),(s*6,11+f,-2)],1.4,.6,CH_) for s in(-1,1)];chama(h,(0,4,-3),3.2,11,s=f);h.caixa((-3.2,-2,5),(3.2,-1,10.5),LAVA,LUZ,var=0)
    return cara_fera(PCV,w=5,hh=8,d=4,foc=foc,olho=olho,luz=1,ore=(4,3),claro=PELES['cinzav'],x=x,felp=.04)
def lava_f(g,k=.24):
    I=np.argwhere(g.f);P_=I+.5-g.o;y,z=P_[:,1],P_[:,2];m=(abs(np.sin(z*.24+y*.16+np.sin(y*.42)*1.1))<k)&(np.sin(z*.19-y*.33)>-.3);I=I[m];g.c[tuple(I.T)]=LAVA(*P_[m].T);g.t[tuple(I.T)]=LUZ
def corpo_cao(g):
    lava_f(g);mat(g,(-7,15,-8),(7,24,0),'azul',1,0);ouro(g,(-7,15,-8),(7,16,0));[chama(g,(0,22+(z>4)*2,z),2.1,h_,s=z) for z,h_ in((-13,6),(3,8),(8,10),(12,9))]
CAO=dict(W=6,H=11,L=15,Q=12,r=2,pl=PCV,ombro=1,corcova=2,felpa=.05,pesc=(4,8,5),cara=cara_cao,x=corpo_cao,garra='#ff8a1e',xpata=lambda k,i,h:lava_f(k,.2),rabo=lambda:(lambda g:(chama(g,(0,-17,0),2.8,12),g)[-1])(rabo_peludo(PCV,12,2.0)),xpesc=lambda n:(mat(n,(-5,2,-6),(5,5,6),'ferro'),[bx(n,s,(x,2,6),(x+1.5,4,8),ACOC,METAL) for s in(-1,1) for x in(0,3)]))
def cerbero():
    P=fera(dict(CAO,W=8,H=13,L=17,Q=13,r=3,xpesc=None));P['pesc']=(P['pesc'][0],P['pesc'][1],'tronco')
    for s,l in((-1,'D'),(1,'E')):n=G(50,70,50,14);bloco(n,(-4,-4,-5),(4,9,5),PCV,0,0,3);lava_f(n);P['pesc'+l]=(n,(s*7,23,12),'tronco');P['cara'+l]=(cara_cao(2 if s>0 else 1,AM,(3,-3,1,5) if s>0 else (2,-3,1,9)),(0,8,1),'pesc'+l)
    g=P['tronco'][0];mat(g,(-10,17,8),(10,20,18),'ferro');caveira(g,0,19,17,2,1,LA);return P
CV=PELES['carvao'];OUR=('#efb745',METAL)
def joia(g,x,y,z,r,c=LAVA):
    for i in range(-r,r+1):w=max(1,round((r+1-abs(i))*.5));g.caixa((x-w,y+i,z),(x+w,y+i+1,z+1),c,LUZ,var=0)
def ombreira(a,s,b,n='ferro',k=3,larg=2,esp=1,pj=2):   # placas em camadas com friso de ouro, espinho de carvão e joia acesa
    for j in range(k):
        x=s*(1+j);mat(a,(x-b-larg,1-j*3,-b-2),(x+b+larg,4-j*3,b+2),n,j,0);ouro(a,(x-b-larg,1-j*3,b+1),(x+b+larg,2-j*3,b+3));ouro(a,(x-b-larg,1-j*3,-b-3),(x+b+larg,2-j*3,-b-1))
    for i in range(esp):traco(a,[(s*(b-2+i*4),3,-1),(s*(b+1+i*5),8-i*2,-2),(s*(b+1+i*6),14-i*4,-1)],2.1,.6,CH_);
    joia(a,s*2,2,b+3,pj)
def nimbo(P,y,z,r,n,c=LAVA):   # auréola negra: aro de ferro e brasa com pontas de carvão
    g=G(110,110,30,50)
    for a in np.arange(0,2*pi,.02):
        x,y_=np.sin(a),np.cos(a)
        if y_<-.55:continue
        X,Y=round(x*r),round(y_*r);g.caixa((X-1,Y-1,0),(X+1,Y+1,2),*OUR);X,Y=round(x*(r-2)),round(y_*(r-2));g.caixa((X-1,Y-1,0),(X+1,Y+1,1.9),c,LUZ,var=0)
    for a in np.arange(n)*2*pi/n:
        x,y_=np.sin(a),np.cos(a)
        if y_<-.4:continue
        L=11 if abs(x)<.1 else 8;g.cap((x*(r+1),y_*(r+1),1),(x*(r+L),y_*(r+L),1),2.0,.4,CH_);joia(g,round(x*r),round(y_*r),2,2,AM)
    P['nimbo']=(g,(0,y,z),'tronco')
# ---------------------------------------------------------------- Lorde das Chamas
def bocarra(g,F,Y):   # a barriga é outra boca, com a fornalha dentro
    yc=Y(3);zc=F['d']-3;R=(17,11.5,14);zs=lambda X,Y_:zc+R[2]*np.sqrt(np.clip(1-(X/R[0])**2-((Y_-yc)/R[1])**2,0,1));f=pix(CV)
    g.elip((0,yc,zc),R,lambda X,Y_,Z:f(X,Y_,Z),var=0);W=10
    cima=lambda X:yc+1.6+(X/W)**2*4;baixo_=lambda X:yc-5.2*np.sqrt(np.clip(1-(X/W)**2,0,1))+(X/W)**2*3.4
    boca_=lambda X,Y_,e=0:(abs(X)<W+e)&(Y_<cima(X)+e)&(Y_>baixo_(np.clip(X,-W,W))-e)
    g.livre((-13,yc-9,2),(13,yc+9,zc+R[2]+3),lambda X,Y_,Z:boca_(X,Y_,1.5)&(Z<zs(X,Y_)+1)&(Z>zs(X,Y_)-2),pix(PELES['cinzav']),var=0)
    g.livre((-12,yc-8,0),(12,yc+8,zc+R[2]+3),lambda X,Y_,Z:boca_(X,Y_)&(Z>zs(X,Y_)-3),0,modo='-')
    g.livre((-12,yc-8,0),(12,yc+8,zc+R[2]+3),lambda X,Y_,Z:boca_(X,Y_)&(Z<=zs(X,Y_)-2.2)&(Z>zs(X,Y_)-5),lambda X,Y_,Z:mist('#d83404','#ffb52e',np.clip(1.05-np.hypot(X/W,(Y_-yc+1)/5)+acaso(X,Y_)*.3,0,1)),LUZ,var=0)
    for x in(-8,-4.5,-1,2.5,6):
        y=cima(x+1);z=zs(x+1,y);g.caixa((x,y-2,z-3),(x+2,y+1,z+.6),OSSO[2]);g.caixa((x+.5,y-3.4,z-2.6),(x+1.5,y-2,z),OSSO[3])
    for x in(-6,-2,2,5.4):
        y=baixo_(x+.5);z=zs(x+.5,y);g.caixa((x-.5,y-1,z-3),(x+1.5,y+1.6,z+.6),OSSO[1]);g.caixa((x,y+1.6,z-2.6),(x+1,y+2.8,z),OSSO[3])
def peito_lorde(g,F,Y):
    bocarra(g,F,Y);z=F['d']+1
    for s in(-1,1):   # correntes de ouro que descem dos ombros até a joia
        for i in range(12):x=s*(F['w']-1-i*.95);y=Y(14)-i*.55;g.caixa((x-1,y-1,z),(x+1,y+1,z+1.9),OURO if i%2 else OUROC,METAL)
    joia(g,0,int(Y(9.4)),z+2,3);[bx(g,s,(2,Y(9.4)-1,z),(3.5,Y(9.4)+2,z+2.5),*OUR) for s in(-1,1)];veias(1,LAVA,((-9,13,-6,10),(9,13,6,10)))(g,F,Y)
def cabeca_lorde(h):
    pele(h,(-9,-3,-5),(9,3,6),CV,3);pele(h,(-7,-5,-3),(7,-2,7),CV,5);pele(h,(-8,1,-4),(8,5,7),CV,6)   # papada e bochechas
    for s in(-1,1):
        bx(h,s,(2,6,5),(5,7.9,6.6),AM,LUZ,var=0);bx(h,s,(2,6,5),(3.5,7,6.9),CL,LUZ,var=0);[bx(h,s,(1+i,8+i*.55,4),(2+i,9.6+i*.55,8),CV[1]) for i in range(6)]
        traco(h,[(s*5.5,.5,7),(s*6.5,2.5,8.6),(s*6.5,5.5,8.6)],1.3,.5,OSSO[2])
        traco(h,[(s*6,8,0),(s*12,9,1),(s*17,14,2),(s*17,22,3),(s*13,27,3)],3.0,.8,CH_);[h.elip((s*x,y,z),(3.1,3.1,3.1),*OUR) for x,y,z in((11,9,.8),)];h.elip((s*17,15.5,2.2),(2.5,1.4,2.5),*OUR)
    h.caixa((-5,.6,6),(5,2.4,7.4),LAVA,LUZ,var=0);[h.caixa((x,1.4,6),(x+1,2.8,7.9),OSSO[3]) for x in(-3,2)];h.caixa((-2,3,6),(2,6,8.6),CV[3]);ouro(h,(-1,2,8),(1,3.4,9.4))
    mat(h,(-7,9,-7),(7,12,7),'ouro');[h.cap((x,12,z),(x*1.15,16+(x==0)*3,z*1.1),1.3,.5,OUROC,METAL) for x in(-6,-3,0,3,6) for z in(-6,6)];joia(h,0,11,7,2);chama(h,(0,10,0),5.2,17)
def maca():   # braseiro na ponta de um cabo de ferro
    g=G(60,130,60,44);cabo(g,-14,22,2);mat(g,(-2,-14,-2),(2,22,2),'ferro',0,0);[ouro(g,(-3,y,-3),(3,y+2,3)) for y in(-15,-5,5,20)]
    g.elip((0,31,0),(7.4,7.6,7.4),LAVA,LUZ);[mat(g,(a-1.5,22,b-1.5),(a+1.5,41,b+1.5),'ferro',0,0) for a in(-7,7) for b in(-7,7)];[mat(g,(-8.5,y,-8.5),(8.5,y+3,8.5),'ferro',2,0) for y in(22,39)];g.caixa((-6,25,-6),(6,39,6),LAVA,LUZ)
    [ouro(g,(-9,y,-9),(9,y+1,9)) for y in(24,38)];[g.cap((a*7,31,b*7),(a*17,32,b*17),2.5,.5,CH_) for a,b in((1,0),(-1,0),(0,1),(0,-1))];chama(g,(0,41,0),5,13);return g
def lombo():
    g=G(70,70,90,8);B=lambda a,b,s=0:bloco(g,a,b,CV,0,0,s)
    B((-11,9,-28),(11,25,2));B((-13,10,-25),(13,22,-2),2);B((-9,7,-24),(9,12,-2),3);B((-12,11,-32),(12,23,-20),4);B((-8,23,-22),(8,27,0),1);lava_f(g,.2)
    mat(g,(-14,12,-21),(14,28,-7),'azul',1,0);[ouro(g,(-15,a,-22),(15,a+1,-6)) for a in(11,)];[ouro(g,(-15,11,z),(15,29,z+1)) for z in(-22,-7)];[joia(g,0,0,0,1) for _ in()]
    for s in(-1,1):
        for z in(-18,-14,-10):bx(g,s,(14,16,z-1),(15.5,19,z+1),*OUR)
    [chama(g,(0,24,z),3,h_,s=z) for z,h_ in((-28,8),(-24,10))];return g
def pata(i):
    k=G(40,60,50,44);tr=i>1;bloco(k,(-5,-7,-5-tr),(5,4,5),CV,0,0,i);bloco(k,(-4,-12,-4),(4,-5,4),CV,0,0,i+3);mat(k,(-5,-10,-5),(5,-4,5),'ferro',2,0);ouro(k,(-5,-5,-5),(5,-4,6));ouro(k,(-5,-10,-5),(5,-9,6));joia(k,0,-7,5,1);bloco(k,(-6,-14,-5),(6,-10,7),CV,0,0,6);[k.caixa((x,-14,6),(x+2,-11.5,9.5),'#ff8a1e') for x in(-5,-1,3)];return k
def lorde():
    F=dict(w=11,d=7,q=18,h=19,b=5,la=11,lf=9,lm=6,t=5,p=4,cz=5,barr=7);o=A(f=F,pele='carvao',forte=1,x=peito_lorde,an='ferro',mo='carvao',D='clava',E='fogo_mao',tipo='lamina',golpe='corte',c=dict(w=7,h=10,d=6,sem=0,to='nada',nariz=[],queixo=None,boca='nada',sob=0,bochecha=0,presas=None,orelha=None,x=cabeca_lorde))
    P=pessoa(o);[P.pop(n+l) for n in('perna','canela') for l in 'DE'];P['armaD']=(maca(),*P['armaD'][1:])
    for s,l in((-1,'D'),(1,'E')):ombreira(P['braco'+l][0],s,5,esp=2)
    P['lombo']=(lombo(),(0,0,0),None)
    for i,(x,z) in enumerate(((-9,1),(9,1),(-9,-22),(9,-22))):P[f'pata{i}']=(pata(i),(x,14,z),None)
    g=G(30,60,70,30);traco(g,[(0,0,0),(0,-3,-7),(1,-3,-14),(3,1,-20)],2.8,1.2,CV[2]);[g.cap((3,1,-20),(3+a,1+b,-24),1.6,.4,CH_) for a,b in((5,0),(-5,0),(0,5),(0,-5))];g.elip((3,1,-20),(3,3,3),LAVA,LUZ);P['rabo']=(g,(0,20,-30),'lombo')
    K,ex=golpes.tudo(P,o);PT=dict(parado=(-4,3,3,-4),anda=(-30,14,20,-16),prep=(10,-14,6,-6),golpe=(-18,8,10,4),fim=(-20,10,12,6))
    for k,q in K.items():[q.__setitem__(f'pata{i}',(a,0,0)) for i,a in enumerate(PT.get(k,PT['parado']))];q['rabo']=(20 if k=='anda' else 0,0,0)
    E=E2*1.12;grava('lorde',{k:[(P,q,E,(0,0,10*E))] for k,q in K.items()},extra=ex)
# ---------------------------------------------------------------- Rainha das Brasas
def cabeca_rainha(h):   # máscara de obsidiana sem boca, moldura de ouro, coroa de três pontas e cabelo de fogo
    for y in range(-3,12):   # queixo fino
        w=(1.6,2.8,4,5)[y+3] if y<1 else 6
        pele(h,(-w,y,-5),(w,y+1,5.9),CV,2);[bx(h,s,(w-.4,y,3),(w+1,y+1,6.9),*OUR) for s in(-1,1)]
    pele(h,(-1,1,5),(1,6,6.9),CV[2:]+(CV[3],CV[3]),1)
    for s in(-1,1):   # olhos grandes e puxados, com um risco de brasa descendo
        for x0,x1,y0,y1,c in((1.4,3,4,6,CL),(3,4.4,4.6,7,CL),(4.4,5.6,5.6,8,AM)):bx(h,s,(x0,y0,5),(x1,y1,6.5),c,LUZ,var=0)
        bx(h,s,(2.4,.6,5),(3.2,4,6.2),LA,LUZ,var=0)
    joia(h,0,8,6,2,AM);M=('#7a1a08','#b8300c','#e8540e','#ff8a1e')
    f=lambda X,Y,Z:np.stack([H(c) for c in M])[np.clip((1.4+np.sin(X*1.1+Y*.16)*1.3+acaso(X,np.floor(Y/3),Z)*1.2).astype(int),0,3)]
    h.caixa((-7,0,-7),(7,12,-1),f,0,modo='novo',var=0);h.caixa((-6,11,-6),(6,13,4),f,0,modo='novo',var=0)
    for s in(-1,1):   # mechas que descem e viram para fora
        for x,z,L,ab in((7,0,20,2),(7,-4,26,6),(3,-7,29,3)):
            pr=None
            for t in np.linspace(0,1,18):
                p=(s*(x+ab*t*t+1.3*np.sin(t*6+x)),9-L*t,z-3*np.sin(t*3));pr and h.cap(pr,p,2.4*(1-t*.7),2.4*(1-t*.75),f if t<.8 else '#ffa62a',0 if t<.8 else LUZ,modo='novo',var=0);pr=p
    mat(h,(-8,10,-7),(8,12,7),'ouro',0,0);mat(h,(-7,12,-6),(7,13,6),'carvao',0,0)
    for x,a in((-6.5,8),(0,17),(6.5,8)):h.cap((x,11,6),(x*1.5,12+a,4),2.2,.5,CH_);h.cap((x,11,7),(x*1.4,9+a*.8,5.6),.9,.4,OUROC,METAL)
    for x in(-3.3,3.3):h.cap((x,12,6.4),(x*1.2,18,5.4),1.1,.4,OUROC,METAL)
    chama(h,(0,12,-2),4,15)
def cetro():   # lua de ouro segurando um sol de brasa
    g=G(50,120,30,44);mat(g,(-1,-15,-1),(1,27,1),'ferro',0,0);[ouro(g,(-2,y,-2),(2,y+1,2)) for y in(-15,-4,4,18,26)];[g.cap((0,20,0),(s*5,25,0),1.3,.5,CH_) for s in(-1,1)]
    g.livre((-10,26,-1),(10,46,2),lambda X,Y,Z:(np.hypot(X,Y-35)<8)&(np.hypot(X,Y-37)>6.2)&(Y<43),*OUR);g.elip((0,35.5,.5),(3.6,3.6,3),lambda X,Y,Z:mist('#ff6a10','#fff0a0',np.clip(1.1-np.hypot(X,Y-35.5)/3.6+acaso(X,Y,Z)*.3,0,1)),LUZ,var=0);chama(g,(0,38,.5),2.4,9);joia(g,0,28,2,2)
    [g.cap((s*7.6,32,.5),(s*11,30,.5),1.3,.4,CH_) for s in(-1,1)];return g
def vestido(g,F,Y):
    d=F['d'];w=F['w']
    for i in range(5):l=w+1-i*.9;mat(g,(-l,Y(13)-i*2,d),(l,Y(13)-i*2+2,d+2),'ouro' if i%2 else 'carvao',1,0)
    joia(g,0,int(Y(11)),d+2,3)
    for s in(-1,1):   # frisos de brasa na saia
        for y in range(3,int(F['q'])-1,1):x=s*(6.6-(y/F['q'])*2.2);z=d+(3.2 if y<6 else 2.2 if y<11 else 1.4);g.caixa((x-.5,y,z-1),(x+.5,y+1,z+.9),LAVA,LUZ,var=0)
def gola(P,F):   # leque de pontas atrás da cabeça
    g=G(70,60,30,12)
    for a in(-64,-42,-21,21,42,64):
        r=np.radians(a);x,y=np.sin(r),np.cos(r);L=17 if abs(a)<50 else 14;g.cap((x*5,y*3,0),(x*L,y*L,-3),2.1,.5,CH_);g.cap((x*5,y*3,1.4),(x*(L-4),y*(L-4),-.6),.8,.4,LAVA,LUZ)
    P['gola']=(g,(0,F['q']+F['h']-1,-F['d']-2),'tronco')
def rainha():
    o=dict(f=dict(FIS['humano'],w=5,b=2,h=15),pele='carvao',ro='trapo2',ro2='brasav',x=vestido,cinto=('ouro','rubi'),tanga=('azul',10,None),mg='carvao',an='ouro',mo='carvao',cp='azul',cort=12,tipo='magia',grande=1.14,D='cajado_brasa',E='fogo_mao',c=dict(w=5,h=10,d=5,sem=1,w_=6,x=cabeca_rainha))
    P=pessoa(o);F=o['f'];P['armaD']=(cetro(),*P['armaD'][1:])
    for s,l in((-1,'D'),(1,'E')):ombreira(P['braco'+l][0],s,2,'carvao',2,2,1,2)
    for s,l in((-1,'D'),(1,'E')):P['asa'+l]=(asa(s,48,36,('#8a240a','#c2400e','#ee6a18','#ffae3a'),CH_),(s*3,F['q']+F['h']-4,-F['d']-1),'tronco')
    nimbo(P,F['q']+F['h']+9,-F['d']-4,16,8)
    K,ex=golpes.tudo(P,o);co=golpes.Corpo(P,o)
    for k in('parado','anda'):   # cetro longe do rosto
        ba={n:v for n,v in K[k].items() if n[:5] in('perna','canel','manto')};K[k]=golpes.pose(co,ba,(0,0,0) if k=='parado' else (6,-3,0),(0,6,0),D=dict(m=(-2.15,-.52,.42),a=(0,0,0),fora=34),E=dict(m=(1.5,-.3,.66),a=(0,0,0),fora=20))
    for k,q in K.items():q.update(golpes.ASAS['golpe' if k in('golpe','fim') else 'parado'])   # ela não voa: andando, a asa fica como parada
    grava('brasas',{k:[(P,q,E2*1.18,(0,0,0))] for k,q in K.items()},extra=ex)
# ---------------------------------------------------------------- Ceifador de Almas
def capuz_ceifador(h):   # capuz estreito que termina em ponta caída para trás; dentro, só os olhos
    for y in range(-4,20):
        w=5.6-max(0,y-7)*.42-max(0,-y)*.1;z0=-6-max(0,y-8)*.55;z1=6.4-max(0,y-9)*.95
        if w<.6 or z1<=z0:break
        mat(h,(-w,y,z0),(w,y+1,z1),'trapo2',y//3,0)
    for y in range(-3,11):
        a=min(3.9,1.4+(y+3)*.75,.9+(11-y)*.75);h.caixa((-a,y,1),(a,y+1,8),0,0,modo='-');h.caixa((-a,y,0),(a,y+1,1.6),'#0a0608',var=0);[bx(h,s,(a,y,5.4),(a+1,y+1,7.4),*OUR) for s in(-1,1)]
    for s in(-1,1):
        bx(h,s,(.9,4,1),(2.9,5.6,3),CL,LUZ,var=0);bx(h,s,(2,5.2,1),(3.6,6.8,3),AM,LUZ,var=0);bx(h,s,(1.4,1,1),(2,4,2.6),LA,LUZ,var=0)
        traco(h,[(s*4.6,8,0),(s*8,12,-1),(s*9,19,-3),(s*6.5,26,-4)],1.6,.5,CH_);h.cap((s*7.2,11,-.7),(s*8.2,13,-1),1.9,1.9,*OUR)
def foice_g():   # cabo torto e lâmina comprida, com o fio em brasa
    g=G(40,140,90,50);tz=lambda y:1.6*np.sin(y*.09)
    for y in range(-22,40):z=tz(y);g.caixa((-1,y,z-1),(1,y+1,z+1),pix(T('madeira') if 0 else CV[1:]+(CV[3],)),var=0)
    [g.caixa((-2,y,tz(y)-2),(2,y+1,tz(y)+2),*OUR) for y in(-22,-9,6,30,35)]
    for i in range(46):
        k=i/45;z=1+34*np.sin(k*1.5);y=41-22*k**2.3;L=7.2*(1-k)**.62+.5
        g.caixa((-.9,y-L,z),(.9,y+1,z+1.3),T('ferro')[1+i%2],METAL);g.caixa((-.9,y-L-1.2,z),(.9,y-L+.5,z+1.3),LAVA,LUZ,var=0)
    g.cap((0,38,0),(0,45,-9),2.2,.5,CH_);caveira(g,0,38,1,1,0,LA);return g
def trapos(P,F):   # manto rasgado, em tiras compridas, com a barra queimando
    g=G(60,70,40,56);w=F['w']+2;y0=-(F['q']+F['h']-3)
    for i,x in enumerate(range(-w,w,2)):
        L=y0+2+int(acaso(x,7)*11);f=pix(T('azul') if abs(x+1)<4 else T('trapo2'));g.livre((x,L,-9),(x+2,1,0),lambda X,Y,Z:abs(Z+2.2-Y*.10-(.6*np.sin(Y*.3+i)))<1,f,var=.03);zb=-2.2+L*.10;g.caixa((x,L-1,zb-1),(x+2,L+1,zb+1),LAVA,LUZ,var=0)
    P['trapos']=(g,(0,F['q']+F['h']-2,-F['d']),'tronco')
def ceifador():
    F=dict(FIS['humano'],w=4,d=3,q=20,h=16,b=2,la=11,lf=10,lm=4,t=8,p=2,cz=2,cv=7)
    o=dict(f=F,pele='carvao',ro='trapo2',x=lambda g,F,Y:([g.caixa((-3.4+i*.35,Y(12)-i*2,F['d']),(3.4-i*.35,Y(12)-i*2+1,F['d']+1.4),OSSO[2-i%2]) for i in range(4)],joia(g,0,int(Y(12.4)),F['d']+2,2)),cinto=('couro','caveira'),tanga=('azul',14,None),tw=2,mg='trapo2',an='ferro',mo='carvao',garra='#ff8a1e',D='foice',E='fogo_mao',tipo='haste',semxale=1,c=dict(sem=1,x=capuz_ceifador))
    P=pessoa(o);P['armaD']=(foice_g(),*P['armaD'][1:]);trapos(P,F)
    for s,l in((-1,'D'),(1,'E')):
        a=P['braco'+l][0];mat(a,(-3,0,-4),(3,3,4),'ferro',0,0);ouro(a,(-3,0,-4),(3,1,4));[traco(a,[(s*(1+i),2,z),(s*(4+i*2),7-i,z-1),(s*(5+i*3),12-i*3,z-2)],1.5,.4,OSSO[2]) for i,z in((0,0),(1,-2))]
    K,ex=golpes.tudo(P,o);co=golpes.Corpo(P,o)
    for k in('parado','anda'):   # foice ao lado do corpo, com a lâmina para fora
        ba={n:v for n,v in K[k].items() if n[:5] in('perna','canel','manto')};K[k]=golpes.pose(co,ba,(0,0,0) if k=='parado' else (6,-3,0),(0,6,0),D=dict(m=(-2.1,-.5,.34),a=(0,-38,5),fora=34),E=dict(m=(1.5,-.3,.6),a=(0,0,0),fora=20))
    for k,q in K.items():q['trapos']=(14,0,0) if k=='anda' else (10,0,0) if k in('golpe','fim') else (-q['tronco'][0]*.8,0,0)
    grava('ceifador',{k:[(P,q,E2*1.2,(0,0,0))] for k,q in K.items()},extra=ex)
# ---------------------------------------------------------------- Pimp My Peon: um rosto por classe; chapéu que cobre a cabeça apaga o fogo
ROSTOS=dict(guerreiro=('bravo','serra'),arqueiro=('fenda','sorriso'),mago=('alto','labio'),invocador=('poco','grito'),ladino=('fino','sorriso'),sacerdote=('triste','labio'),guardiao=('fenda','grade'),engenheiro=('redondo','dentes'),bombardeiro=('redondo','grito'))
def veste(o,c):
    tapa={q[0] for q in o['c'].get('ch',[])}&{'elmo','capuz','pontudo','minerador','aviador'};o['c']['x']=rosto(*ROSTOS[c],None if tapa else (2.8,9),testa=not tapa);o['c']['chifre']=[('touro',CH_,.75,8)] if tapa else [('diabo',CH_,.8)]
    if o.get('tr')=='creme':o['mg']='pele'
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]:
        if n in DEM:faz_pessoa(n,DEM[n])
        elif n=='cao':faz_fera(n,CAO,None,E2*1.12)
        elif n=='cerbero':faz_fera(n,dict(P=cerbero()),None,E2*1.22,q={k:dict(v,pescD=(v['pesc'][0]+4,-34,14),caraD=(-26,-6,0),pescE=(v['pesc'][0]+4,34,-14),caraE=(-26,6,0)) for k,v in FER.items()})
        else:dict(ceifador=ceifador,brasas=rainha,lorde=lorde)[n]()
