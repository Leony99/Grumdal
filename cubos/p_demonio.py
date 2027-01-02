# construções dos Demônios em "Brasa viva": carvão rachado com fogo por dentro, chifres de ponta acesa e frisos de ouro
import sys
from p_obsidiana import *
CAR=ped(('#2d2628','#383033','#443a3d','#50454a'),'#171113');CARC=ped(('#4a4044','#574b50','#63565b','#706268'),'#241c1f')
CHA=man(('#2a2325','#342b2d','#3e3437','#493e41'),6);ROC=man(('#251f21','#31292b','#3e3437','#4c4145'),5);CHI=pix(('#33231f','#45312b','#574039','#694f46'));OUF='#d9a03a'
LAV=lambda X,Y,Z:np.stack([H(q) for q in('#d83404','#f2600c','#ff8a1e','#ffc247')])[np.clip((acaso(np.floor(X/2),np.floor(Y/2),np.floor(Z/2))*2.4+acaso(X,Y,Z)*1.4).astype(int),0,3)]
JAN=('#ff8a1e','#ffb52e','#ffe070');FE=met('ferro',10);SG=pix(('#8a1018','#b01a20','#d83030'))
cs_=np.cos;sn_=np.sin
def telb(z0,h):   # telha de carvão que acende na beirada
    t=tel(('#2c2527','#382f32','#443a3d','#52464a'))
    def f(X,Y,Z):
        k=np.clip(1-(Y-z0)/(h*.42),0,1)[...,None];return t(X,Y,Z)*(1-k*.86)+np.stack([H(q) for q in('#a8280a','#d8480c','#f2700f')])[(acaso(np.floor((X+Z)/4),np.floor(Y/4))*3).astype(int)]*k*.86
    return f
def telh(o,x,z,w,d,y,h,az=.3,p=1.25):   # quatro águas, pano do time e fio de brasa na borda
    o.b(x,z,w+3,d+3,y-2,3,CARC);o.pir(x,z,w,d,y,h,telb(y,h),p=p);o.b(x,z,w+1,d+1,y,1.6,LAV,LUZ);az and o.cruz(x,z,w,d,y+1.6,h-2,max(5,min(w,d)*az),p=p);o.b(x,z,5,5,y+h-3,4,OURO,METAL);return o
def moldura(o,x,z,w,d,y,h):
    for q in(-1,1):o.b(x+q*(w/2-1),z,2,d,y,h+.4,OUF);o.b(x,z+q*(d/2-1),w,2,y,h+.4,OUF)
    return o
def fogao(o,x,y,z,r,h):   # fogueira grande: língua central e outras em volta
    o.fogo(x,y,z,r*.68,h);[o.fogo(x+cs_(a)*r*.58,y,z+sn_(a)*r*.58,r*.46,h*(.46+.22*((i*2)%5)/4)) for i,a in enumerate(np.arange(5)*2*pi/5+.5)];return o
def chif(o,x,y,z,s,L=30,ab=14,r=4,zz=0,anel=1,aceso=1):   # chifre de carvão com anel de ouro e ponta em brasa
    P=[(x,y,z),(x+s*ab*.62,y+L*.12,z+zz*.2),(x+s*ab,y+L*.42,z+zz*.5),(x+s*ab*.94,y+L*.72,z+zz*.8),(x+s*ab*.6,y+L,z+zz)];traco(o.g,P,r,r*.28,CHI)
    if aceso:o.g.cap(P[3],P[4],r*.46,.5,'#ff8a1e',LUZ,var=0)
    if anel:o.g.elip(P[1],(r*.55,r*1.16,r*1.16),OURO,METAL,var=0)
    return o
def garra(o,x,z,h,r=5,fora=6,dentro=10,y=-1,ang=None):   # garra que abre embaixo e fecha em cima
    a=np.arctan2(z,x) if ang is None else ang;dx,dz=cs_(a),sn_(a);P=[(x,y,z),(x+dx*fora,y+h*.34,z+dz*fora),(x+dx*fora*.6,y+h*.68,z+dz*fora*.6),(x-dx*dentro,y+h,z-dz*dentro)]
    traco(o.g,P,r,r*.25,CHI);o.g.cap(P[2],P[3],r*.42,.5,'#ff8a1e',LUZ,var=0) if r>4 else 0;return o
def pira(o,x,z,h=10,r=5,y=0):   # braseiro de ferro
    o.c(x,z,r*.8,y,2,CARC);o.c(x,z,r*.36,y,h,FE,METAL);o.c(x,z,r*.55,y+h,4,CAR,r2=r+1);o.c(x,z,r+1.4,y+h+3.4,1.4,OUF,oco=2.4);o.c(x,z,r,y+h+3,1.6,LAV,LUZ);o.fogo(x,y+h+4,z,r*.85,r*2.9);return o
def fortim(o,x,z,r,y,h,ht=20,fogo=0,az=1):   # torre que afina, com coroa de chifres e telhado aceso ou fogo
    o.c(x,z,r+4,y-1 if y<2 else y,6,CARC,r2=r+2,p=4);o.c(x,z,r+1,y,h,CAR,r2=r-1.5,p=4);o.c(x,z,r+.6,y+h-9,3,AZP,p=4) if az else 0;o.c(x,z,r,y+h-2,5,CARC,r2=r+3.4,p=4);o.c(x,z,r+4,y+h+2,1.6,OUF,oco=2.4,p=4)
    [garra(o,x+a*(r+1),z+c*(r+1),ht*.95,2.8,2.4,1.5,y+h+2,np.arctan2(c,a)) for a in(-1,1) for c in(-1,1)]
    (o.c(x,z,r,y+h+3,1.5,LAV,LUZ,p=4),fogao(o,x,y+h+4,z,r,ht*1.35)) if fogo else telh(o,x,z,r*2,r*2,y+h+4,ht,.34)
    [(o.f(l,x+LADO[l][0]*(r-.6),y+h*.38,z+LADO[l][1]*(r-.6),-2,2,0,h*.28,-1,1.6,pix(JAN),LUZ),o.f(l,x+LADO[l][0]*(r-.6),y+h*.38-2,z+LADO[l][1]*(r-.6),-3.4,3.4,0,2,-1,2.6,CARC)) for l in 'ftde'];return o
def bocarra(o,x,z,w,h,y=0,n=4,f=7):   # portão em forma de boca: arco, dentes e fornalha lá dentro
    arco=lambda X,Y,e=0:(abs(X-x)<w/2+e)&(Y<y+h+e-((X-x)/(w/2))**2*h*.28)
    o.g.livre((x-w/2-5,y,z-4),(x+w/2+5,y+h+5,z+3),lambda X,Y,Z:arco(X,Y,4),CARC,var=0);o.g.livre((x-w/2-2,y,z-4),(x+w/2+2,y+h+2,z+4),lambda X,Y,Z:arco(X,Y,1.5)&(Z>z+1.5),OURO,METAL,var=0);o.g.livre((x-w/2,y,z-f),(x+w/2,y+h,z+5),lambda X,Y,Z:arco(X,Y),0,0,'-')
    o.g.livre((x-w/2,y,z-f-2),(x+w/2,y+h,z-f),lambda X,Y,Z:arco(X,Y),lambda X,Y,Z:mist('#c42c04','#ffd860',np.clip(1.1-np.hypot((X-x)/w*1.7,(Y-y)/h)+acaso(X,Y)*.3,0,1)),LUZ,var=0);o.b(x,z-f/2,w-1,f+2,y-.5,1.1,LAV,LUZ)
    for i in range(n):q=x-w/2+w*(i+.5)/n;t=y+h-((q-x)/(w/2))**2*h*.28;o.g.cap((q,t+1,z+.5),(q,t-h*.27,z+1),w/n*.36,.5,OSSO[2],var=0)
    for i in range(n-1):q=x-w/2+w*(i+1)/n;(abs(q-x)>w*.16) and o.g.cap((q,y-1,z+.5),(q,y+h*.2,z+1),w/n*.3,.5,OSSO[1],var=0)
    return o
def olhos(o,x,y,z,e=1,ab=7):   # olhos puxados e sobrancelha
    for s in(-1,1):
        for i in range(int(6*e)):a=x+s*(ab*e*.5+i);o.g.caixa((min(a,a+s),y+i*.45,z-2),(max(a,a+s),y+2.6*e+i*.62,z+1.4),JAN[2] if i<3*e else JAN[1],LUZ,var=0);o.g.caixa((min(a,a+s),y+2.6*e+i*.62,z-2),(max(a,a+s),y+2.6*e+i*.62+2.4*e,z+3),CARC,var=0)
    return o
def lavac(o,P,r=2.4):return racha(o,P,r)
def trinca(o,q=.57,k=17,lar=1.0):   # acende as rachaduras do carvão em todas as camadas
    for nome,g in o.K.items():
        F=g.f
        if not F.any():continue
        v=np.ones_like(F);v[1:-1,1:-1,1:-1]=F[2:,1:-1,1:-1]&F[:-2,1:-1,1:-1]&F[1:-1,2:,1:-1]&F[1:-1,:-2,1:-1]&F[1:-1,1:-1,2:]&F[1:-1,1:-1,:-2];I=np.argwhere(F&~v);C=g.c[tuple(I.T)];P=I+.5-g.o;m=(C.max(1)<.47)&(C.max(1)-C.min(1)<.066)&(g.t[tuple(I.T)]==0)&(P[:,1]>2.5);I,P=I[m],P[m]
        if not len(I):continue
        b=np.floor(P/k);D=[]
        for a in(-1,0,1):
            for c in(-1,0,1):
                for d in(-1,0,1):u=b+(a,c,d);p=(u+np.stack([acaso(u[:,0],u[:,1],u[:,2],i+1) for i in range(3)],1)*.8+.1)*k;D.append(np.linalg.norm(P-p,axis=1))
        D=np.sort(np.stack(D),0)[:2];zona=ruido(P[:,0]+40,P[:,1],P[:,2]+40,21.);m=((D[1]-D[0])<lar*(1+(zona-q)*1.5))&(zona>q);J=tuple(I[m].T);g.c[J]=LAV(*P[m].T);g.t[J]=LUZ
def chao(o,w,d):return o.chao(w,d,CHA)
def estand(o,x,z,h=30):o.b(x,z,3,3,0,h,FE,METAL);o.b(x,z,4,4,h,3,OURO,METAL);o.ban('f',x,h-23,z+1.6,11,20);return o
# ------------------------------------------------------------------------------------------------ construções
def sede(o):   # a cidadela é um demônio sentado: portão-boca, olhos, chifres e coroa de fogo
    chao(o.n(1),150,146);lavac(o,[(-60,40),(-38,30),(-14,44),(8,38),(36,50),(62,40)],3);lavac(o,[(0,26),(-2,44),(4,66)],3.4);o.c(0,-14,40,-1,9,CARC,r2=36,p=4);o.c(0,-14,34,0,38,CAR,r2=31,p=4);bocarra(o,0,20,26,24,n=5);olhos(o,0,28,17.4,1.5,8);telh(o,0,-14,70,64,38,24);[pira(o,s*27,40) for s in(-1,1)]
    o.n(2);[fortim(o,s*48,-36,10,0,50) for s in(-1,1)];[chif(o,s*27,26,10,s,30,16,5.4,8) for s in(-1,1)]
    o.n(3);o.c(0,-16,25,36,38,CAR,r2=22,p=4);o.c(0,-16,23,72,5,CARC,r2=27,p=4);o.c(0,-16,27.6,76,1.8,OUF,oco=2.4,p=4);[o.f('f',q*11,48,7,-3.4,3.4,0,16,-2,2,pix(JAN),LUZ) for q in(-1,1)];o.ban('f',0,46,8.6,12,24);[garra(o,a*26,-16+c*26,26,4.4,4,3,76,np.arctan2(c,a)) for a in(-1,1) for c in(-1,1)];o.n(3,4);telh(o,0,-16,48,48,78,24)
    o.n(4);[fortim(o,s*58,34,9.5,0,42) for s in(-1,1)];[(o.b(s*38,38,24,9,0,20,CAR),o.b(s*38,38,26,11,18,3,CARC),moldura(o,s*38,38,27,12,21,1.4)) for s in(-1,1)];[garra(o,s*x,40,17,3,2,2,20,np.pi/2) for s in(-1,1) for x in(32,43)];[chif(o,s*24,54,-8,s,40,20,5.6,4) for s in(-1,1)]
    o.n(5);o.c(0,-16,18,77,34,CAR,r2=15,p=4);o.c(0,-16,15,109,5,CARC,r2=20,p=4);o.c(0,-16,20.6,113,1.8,OUF,oco=2.4,p=4);olhos(o,0,92,.4,1.2,6);o.c(0,-16,15,114,2,LAV,LUZ,p=4);fogao(o,0,115,-16,13,44);[chif(o,s*16,100,-16,s,62,22,6,2) for s in(-1,1)];[garra(o,a*17,-16+c*17,24,3.6,3,2,113,np.arctan2(c,a)) for a in(-1,1) for c in(-1,1)];o.c(0,-16,19,84,3,AZP,p=4)
def garimpo(o):   # vulcão que cospe ouro
    chao(o.n(1),140,130);rochedo(o,ROC);o.veio(.93);bocarra(o,0,2,22,24,n=4,f=10);[chif(o,s*16,4,8,s,40,10,5,-4) for s in(-1,1)];lavac(o,[(0,10),(-4,26),(6,42),(0,60)],4);o.ouro(-34,38,0,9,9)
    o.n(2);[(o.c(x,z,9,0,6,CARC,oco=3),o.c(x,z,6.4,2,3,pix((OUROE,OURO,OUROC)),LUZ)) for x,z in((38,42),(-46,16))];o.ouro(28,54,0,7,7)
    o.n(3);o.c(46,2,15,0,26,CAR,r2=13,p=4);o.c(46,2,13,24,4,CARC,r2=16,p=4);o.f('f',46,0,16,-6,6,0,15,-2,1.4,LAV,LUZ);[o.f('f',46,0,16,a-1,a+1,0,16,0,2.4,FE,METAL) for a in(-6,0,6)];telh(o,46,2,32,32,28,18);pira(o,-22,30)
    o.n(4);[garra(o,-44+s*13,-10,74,5,6,11,-1,0 if s>0 else np.pi) for s in(-1,1)];corr(o,(-44,68,-10),(-44,32,-10),0,8);o.c(-44,-10,9,18,14,FE,METAL,r2=12);o.c(-44,-10,12.6,30,2,OURO,METAL,oco=2);o.c(-44,-10,10,30,2,LAV,LUZ);o.ban('f',0,31,8,12,18)
    o.n(5);o.rocha(4,-34,31,80,ROC,s0=44);o.veio(.8);o.c(4,-34,13,74,10,ROC,oco=4);o.c(4,-34,9,76,5,LAV,LUZ);fogao(o,4,80,-34,10,34);o.g.livre((-4,20,-30),(14,84,4),lambda X,Y,Z:(abs(X-4-sn_(Y*.15)*3)<3.2)&(Z>-22+(84-Y)*.03)&(Z<-18+(84-Y)*.34),LAV,LUZ,var=0);[garra(o,4+cs_(a)*15,-34+sn_(a)*15,30,4.6,7,-2,72,a) for a in(.5,2.6,3.9,5.4)];[garra(o,x,z,44,6,6,6) for x,z in((-64,-24),(66,-28))]
def lar(o):   # ninho de ovos de carvão, seguros por garras
    CAS=lambda X,Y,Z:np.where(((Y+sn_(X*.21+Z*.17)*4+sn_(X*.5-Z*.4)*1.3)%14<1.7)[...,None]&(acaso(np.floor(X/7),np.floor(Y/14),np.floor(Z/7))>.22)[...,None],LAV(X,Y,Z),man(('#2f2729','#3b3235','#473c40','#584b50'),3)(X,Y,Z))
    def ovo(x,z,r,h,y=0):o.g.livre((x-r-1,y,z-r-1),(x+r+1,y+h,z+r+1),lambda X,Y,Z:np.hypot(X-x,Z-z)<r*sn_(np.clip((Y-y+h*.18)/(h*1.18),0,1)*np.pi)**.62,CAS,var=0);o.g.t[(o.g.c[...,0]>.8)&(o.g.c[...,2]<.4)&(o.g.t==0)&o.g.f]=LUZ;return o
    def ninho(x,z,r,n,h,f=0):[garra(o,x+cs_(a)*r,z+sn_(a)*r,h,3.6,4,r*.25,-1,a) for a in np.arange(n)*2*pi/n+f]
    chao(o.n(1),130,126);ovo(0,-8,23,54);bocarra(o,0,13.5,16,17,n=3,f=8);ninho(0,-8,25,7,34,.45);o.c(0,-8,25,-1,5,CARC,oco=6);lavac(o,[(0,20),(8,36),(-6,56)],3)
    o.n(2);ovo(-42,16,14,34);ninho(-42,16,15,5,20,.3);ovo(42,22,12,28);ninho(42,22,13,5,17,.9)
    o.n(3);[garra(o,cs_(a)*32,-8+sn_(a)*32,74,7,7,15,-1,a) for a in(2.5,3.7,4.71,5.7,.64)];pira(o,-22,42);pira(o,22,44)
    o.n(4);ovo(-44,-32,16,44);ninho(-44,-32,17,5,26);ovo(44,-28,16,42);ninho(44,-28,17,5,26,.5);[estand(o,s*34,54) for s in(-1,1)]
    o.n(5);ovo(0,-10,18,50,48);o.c(0,-10,22,52,3,AZP);o.c(0,-10,23,50,2,OURO,METAL);olhos(o,0,70,7.6,1.3,6);o.c(0,-10,9,92,4,CARC,r2=12);o.c(0,-10,9,95,2,LAV,LUZ);fogao(o,0,96,-10,9,28);[chif(o,s*13,80,-10,s,40,14,4.6) for s in(-1,1)]
def loja(o):   # banca entre dois chifres; atrás, o cofre
    chao(o.n(1),130,120);[chif(o,s*27,0,-6,s,62,14,6,16) for s in(-1,1)];o.g.livre((-30,30,-32),(30,54,18),lambda X,Y,Z:abs(Y-(48-((X/30)**2)*-5-(Z+32)*.28))<1.6,lambda X,Y,Z:np.where((abs(X)<9)[...,None],pix(TA)(np.floor(X/2),0*Y,np.floor(Z/2)),np.where((abs(X)>27)[...,None],H('#ff8a1e'),pix(('#3a2d30','#4a3a3e','#54434a'))(np.floor(X/2),0*Y,np.floor(Z/2)))),var=0);[o.b(s*27,-28,4,4,0,50,FE,METAL) for s in(-1,1)]
    o.b(0,8,50,12,0,12,CAR);o.b(0,8,55,15,12,3,CARC);moldura(o,0,8,56,16,13,1);o.b(-12,8,14,9,15,2,'#e8d8b0');o.b(-12,8,10,1.4,17,.8,'#a02020');o.ouro(6,8,15,5,6);o.fogo(20,15,8,3,10)
    o.n(2);o.b(-46,26,22,16,0,10,CAR);moldura(o,-46,26,24,18,10,1.6);[(o.b(-53+i*7,26,4.4,4.4,11.6,7,c,LUZ),o.b(-53+i*7,26,5.4,5.4,18,2,ACOE,METAL)) for i,c in enumerate(('#ff5a1e','#ffb52e','#ff8a1e'))];pira(o,38,30)
    o.n(3);o.c(0,-44,26,0,44,CAR,r2=23,p=5);[o.b(x,-44,5,50,0,44,FE,METAL) for x in(-14,14)];o.c(0,-44,24,42,5,CARC,r2=27,p=5);o.c(0,-44,27.6,46,1.6,OUF,oco=2.4,p=5);telh(o,0,-44,50,48,48,22)
    o.n(4);fortim(o,-48,-36,9,0,50);corr(o,(-27,50,2),(27,50,2),8);[o.cav(q*13,35,4,1.4,'#ff8a2a',chif=0) for q in(-1,1)];o.ouro(40,46,0,10,10);lavac(o,[(-24,36),(0,46),(20,38)],2.4)
    o.n(5);fortim(o,48,-36,9,0,50);o.b(0,-44,5,5,68,26,OURO,METAL);o.b(0,-44,50,3,90,3,OURO,METAL)   # balança dos pactos
    for s in(-1,1):
        corr(o,(s*23,90,-44),(s*23,78-s*3,-44),0,4);o.c(s*23,-44,5,74-s*3,4,FE,METAL,r2=9);(o.fogo(23,76,-44,6,18) if s>0 else o.ouro(-23,-44,80,8,8))
    o.fogo(0,94,-44,4,14);[pira(o,s*54,50) for s in(-1,1)]
def quartel(o):   # o salão é um elmo fechado, com a visera acesa; na frente, o fosso
    chao(o.n(1),150,140);o.c(0,24,33,-1,9,CARC,oco=7);o.c(0,24,27,1,2.4,LAV,LUZ);[garra(o,cs_(a)*33,24+sn_(a)*33,20,3.6,4,3,6,a) for a in np.arange(.2,6.3,.7)]
    o.c(0,-38,31,-1,8,CARC,r2=29,p=3);o.c(0,-38,27,0,28,CAR,r2=28,p=3);o.cu(0,-38,28,28,26,met(('#3a3539','#474146','#565055','#6a6268'),9));o.b(0,-38,5,60,24,30,0,0,'-') if 0 else 0;o.c(0,-38,29.4,27,3,OURO,METAL,p=3);bocarra(o,0,-10.5,20,19,n=4,f=6);olhos(o,0,31,-10.6,1.7,6);o.b(0,-38,6,58,27,28,AZP,modo='pinta');[chif(o,s*25,34,-36,s,34,17,5.6,6) for s in(-1,1)]
    o.n(2);[garra(o,s*50,16,54,6,6,9,-1,0 if s>0 else np.pi) for s in(-1,1)];suporte(o,-56,48);[o.g.cap((x,2,z),(x+dx,16,z),2,1.6,OS,var=0) for x,z,dx in((-10,26,2),(12,20,-2),(2,36,1))]
    o.n(3);[fortim(o,s*50,-40,10,0,50) for s in(-1,1)];corr(o,(-38,46,16),(38,46,16),14);o.b(0,-38,4,50,53,9,pix(('#d83404','#ff7a18','#ffb52e')),LUZ)   # crista
    o.n(4);[estand(o,s*36,58) for s in(-1,1)];[pira(o,x,62) for x in(-18,18)];[chif(o,s*22,44,-44,s,44,15,4.8,-6) for s in(-1,1)];o.c(0,-38,22,0,1,CAR)
    o.n(5);o.c(0,-38,14,50,14,CAR,r2=12,p=4);o.c(0,-38,12,62,5,CARC,r2=17,p=4);o.c(0,-38,17.6,66,1.6,OUF,oco=2.4,p=4);o.c(0,-38,13,67,2,LAV,LUZ,p=4);fogao(o,0,68,-38,11,36);[garra(o,a*14,-38+c*14,22,3.4,3,2,66,np.arctan2(c,a)) for a in(-1,1) for c in(-1,1)];fogao(o,0,3,24,11,24);[garra(o,s*64,-6,72,7,8,12,-1,0 if s>0 else np.pi) for s in(-1,1)]
def arcano(o):   # costelas de carvão em volta do fogo sagrado
    chao(o.n(1),130,130);[o.c(0,-8,r,y,h,CAR if i%2==0 else CARC,p=2.6) for i,(r,y,h) in enumerate(((44,-1,7),(36,6,6)))];o.c(0,-8,36.8,11,1.4,OUF,oco=2.4,p=2.6);o.esc(0,27,24,4,3,5,CARC);[garra(o,cs_(a)*31,-8+sn_(a)*31,58,5.4,5,15,11,a) for a in np.arange(6)*pi/3+pi/6];o.c(0,-8,9,12,8,CARC,r2=13);o.c(0,-8,13.6,19,1.6,OUF,oco=2.4);o.c(0,-8,11.5,19,2,LAV,LUZ);fogao(o,0,20,-8,10,30)
    o.n(2);[pira(o,s*44,36,14,6) for s in(-1,1)];[o.runa('f',s*22,1,36.6 if 0 else 35,k,'#ff8a1e',e=1) for s,k in()]
    o.n(3);o.c(0,-8,20,64,4,CARC,r2=23);o.c(0,-8,23.6,67,1.8,OUF,oco=2.4);o.c(0,-8,21,66,4,AZP);[chif(o,cs_(a)*21,66,-8+sn_(a)*21,np.sign(cs_(a)),22,7,3.6,sn_(a)*6) for a in np.arange(6)*pi/3+pi/6];o.n(3,4);o.c(0,-8,20,69,24,telb(69,24),r2=1);o.fogo(0,92,-8,3,10)
    o.n(4);[fortim(o,s*50,-46,8,0,56) for s in(-1,1)];lavac(o,[(-58,22),(-48,42),(-20,58),(0,54),(24,60),(52,46)],3);[estand(o,s*27,44,28) for s in(-1,1)]
    o.n(5);o.c(0,-8,15,69,12,CAR,r2=11);o.c(0,-8,11,81,5,CARC,r2=17);o.c(0,-8,17.6,85,1.6,OUF,oco=2.4);o.c(0,-8,14,85,2,LAV,LUZ);fogao(o,0,87,-8,14,46);g=G(110,24,110,12);[chama(g,(cs_(a)*44,-7,sn_(a)*44),3.6,15) for a in np.arange(0,6.2,1.05)];o.solto['n5helice']=(g,(0,74,-8),None)
def arsenal(o):   # cratera com colunas de basalto e lava subindo
    chao(o.n(1),154,146);o.g.livre((-54,0,-44),(54,26,48),lambda X,Y,Z:(lambda q:(q<50-Y*.7-np.where(Z>18,Y*.35,0)-4*acaso(np.floor(X/5),np.floor(Y/5),np.floor(Z/5)))&(q>31+Y*.3))(np.hypot(X,(Z-2)*1.1))&(Y<np.where(Z>18,14,21)-3*acaso(np.floor(X/6),np.floor(Z/6))),ROC,var=0);o.c(0,2,33,0,3,LAV,LUZ);[o.rocha(x,z,8,10,ROC,s0=x) for x,z in((-14,-4),(12,10))];lavac(o,[(20,40),(26,54),(18,66)],3.6)
    o.n(2);[garra(o,cs_(a)*47,2+sn_(a)*43,50,6.4,7,11,-1,a) for a in(3.4,4.2,5.2,6.0)];pira(o,-60,42);pira(o,60,42)
    o.n(3);g=o.g   # o coração da cratera: colunas de basalto que a lava empurra para fora
    BAS=lambda X,Y,Z:ROC(X,Y,Z)*np.where(np.floor(Y+acaso(np.floor(X/7),np.floor(Z/7))*9)%11<1,.6,1.12)[...,None]
    for i,(x,z,h) in enumerate(((0,-8,50),(-11,-2,41),(11,-3,44),(-6,8,31),(7,9,27),(-20,8,24),(20,6,29),(-15,-14,37),(16,-15,39),(0,19,16),(-13,20,13),(15,20,17))):o.c(x,z,6.6,0,h,BAS,p=3.2);o.c(x,z,4.8,h,1.2,LAV,LUZ,p=3.2)
    for x,z,y0,y1 in((-3,-1.2,31,50),(-6,14.8,13,31),(7,15.8,3,27),(11,3.8,27,44)):o.b(x,z,3.4,2,y0,y1-y0,LAV,LUZ)
    fogao(o,0,51,-8,5,16)
    o.n(4);[fortim(o,s*52,-52,10,0,56) for s in(-1,1)];[estand(o,s*32,62) for s in(-1,1)]
    o.n(5);g=o.g   # a coluna do meio sobe, coroada, presa por correntes às garras
    BAS=lambda X,Y,Z:ROC(X,Y,Z)*np.where(np.floor(Y+acaso(np.floor(X/7),np.floor(Z/7))*9)%11<1,.6,1.12)[...,None];o.c(0,-8,9,48,26,BAS,p=3.2);[o.c(s*9,-10,5.4,40,24,BAS,p=3.2) for s in(-1,1)];o.c(0,-8,12,72,5,CARC,r2=14);o.c(0,-8,14.6,76,1.8,OUF,METAL,oco=3);o.c(0,-8,12.6,76,2,LAV,LUZ);fogao(o,0,78,-8,11,32);[o.b(x,.8,3.4,2.4,48,25,LAV,LUZ) for x in(-2,)];[chif(o,s*12,70,-8,s,38,15,4.4) for s in(-1,1)];joia_=o.b(0,1.4,7,2,64,7,'#ffe070',LUZ)
    [garra(o,cs_(a)*64,2+sn_(a)*56,66,7.4,7,14,-1,a) for a in(2.9,.24)];[corr(o,(s*13,-6,74),(s*50,12,58),9,12) for s in(-1,1)]
def colosso(o):   # o canil: três cabeças de cão, e a boca de cada uma é uma jaula
    def cabeca(x,w,h,zf):
        L=w/2;o.b(x,zf-10,w+6,24,0,h*.62,CAR);o.g.livre((x-L-4,h*.5,zf-24),(x+L+4,h+12,zf+4),lambda X,Y,Z:((X-x)/(L+3))**4+((Y-h*.78)/(h*.4))**4+((Z-zf+10)/14)**4<1,CHA,var=0);o.b(x,zf+6,w*.72,16,h*.62,h*.2,CHA);o.b(x,zf+14,w*.3,2,h*.74,h*.09,'#151012')   # focinho
        o.f('f',x,0,zf+2,-L+2,L-2,0,h*.6,-9,4,0,0,'-');o.f('f',x,0,zf-7,-L+2,L-2,0,h*.6,-1,1,LAV,LUZ);[o.g.cap((x+L*q,h*.62,zf+11),(x+L*q,h*.34,zf+12),2.2,.6,OSSO[2],var=0) for q in(-.58,.58)];[o.f('f',x,0,zf+1,a-.9,a+.9,0,h*.62,-1,1,FE,METAL) for a in np.linspace(-L+4,L-4,4)];olhos(o,x,h*.8,zf+3.6,w/26,5)
        for s in(-1,1):o.g.cap((x+s*L*.7,h+4,zf-10),(x+s*(L+3),h+22,zf-14),5,1,CHI,var=0);o.b(x+s*(L+1),zf-2,5,10,0,h*.2,CARC)
        o.b(x,zf-10,w+8,26,h*.18,4,FE,METAL) if 0 else 0
    chao(o.n(1),154,146);o.b(0,-34,112,40,0,30,CAR);o.b(0,-34,116,44,28,4,CARC);moldura(o,0,-34,117,45,31,1.6);cabeca(0,32,42,-4);[cabeca(s*41,25,33,-8) for s in(-1,1)]
    o.n(2);[pira(o,s*21,16) for s in(-1,1)];lavac(o,[(-54,24),(-22,34),(6,26),(30,38),(58,28)],2.8);[o.g.cap((x,2,z),(x+10,3,z+4),2,2,OS,var=0) for x,z in((-40,44),(28,50))]
    o.n(3);o.b(0,-36,84,34,32,16,CAR);o.b(0,-36,90,40,46,4,CARC);moldura(o,0,-36,91,41,49,1.6);[fortim(o,s*62,-40,10,0,58) for s in(-1,1)];[o.ban('f',s*28,0,0,1,1) for s in()];o.n(3,4);telh(o,0,-36,86,38,51,24)
    o.n(4);[garra(o,s*68,14,62,7,7,12,-1,0 if s>0 else np.pi) for s in(-1,1)];[estand(o,s*40,58) for s in(-1,1)];corr(o,(-50,54,-20),(-20,50,-8),5);corr(o,(50,54,-20),(20,50,-8),5)
    o.n(5);o.c(0,-36,22,50,30,CAR,r2=19,p=4);o.c(0,-36,19,78,5,CARC,r2=25,p=4);o.c(0,-36,25.6,82,1.8,OUF,oco=2.4,p=4);olhos(o,0,62,-15.6,1.6,7);o.c(0,-36,20.6,72,3,AZP,p=4);o.c(0,-36,19,83,2,LAV,LUZ,p=4);[o.fogo(q*12,84,-36,9 if q==0 else 6,38 if q==0 else 24) for q in(-1,0,1)];[chif(o,s*19,66,-36,s,46,20,6,4) for s in(-1,1)];[pira(o,s*60,58,14,6) for s in(-1,1)]
def nimbo_(o,x,y,z,r,n=9,L=14,e=3):   # auréola negra de aro de ouro e brasa, com raios de carvão
    g=o.g;g.livre((x-r-2,y-r-2,z-e),(x+r+2,y+r+2,z+e),lambda X,Y,Z:abs(np.hypot(X-x,Y-y)-r)<2,OURO,METAL,var=0);g.livre((x-r-2,y-r-2,z-e+.6),(x+r+2,y+r+2,z+e-.6),lambda X,Y,Z:abs(np.hypot(X-x,Y-y)-r+3.6)<1.8,LAV,LUZ,var=0)
    for a in np.linspace(-1.95,1.95,n):dx,dy=sn_(a),cs_(a);k=L*(1.3-abs(a)*.22);g.cap((x+dx*(r+1),y+dy*(r+1),z),(x+dx*(r+k),y+dy*(r+k),z),3,.7,CHI,var=0);g.elip((x+dx*r,y+dy*r,z+e-.6),(1.8,1.8,1.4),'#ffe070',LUZ,var=0)
    return o
def altarh(o):   # trono com auréola negra
    chao(o.n(1),130,130);[(o.c(0,0,r,y,6,CAR if i%2==0 else CARC,p=3),o.c(0,0,r+.8,y+4.6,1.4,OUF,oco=2.4,p=3)) for i,(r,y) in enumerate(((48,-1),(37,5)))];o.esc(0,35,22,3,3.6,5,CARC);o.b(0,-12,30,22,10,13,CAR);o.b(0,-21,34,8,10,48,CAR);[(o.b(s*17,-11,7,24,10,23,CARC),o.b(s*17,1,8,4,31,4,OURO,METAL),o.cav(s*17,28,1,1,'#ff8a2a',chif=0)) for s in(-1,1)];o.b(0,-10,24,18,23,2.6,AZP);o.b(0,-16.6,20,1.6,26,26,AZP);o.cav(0,56,-16,3,'#ff8a2a',chif=0)
    o.n(2);[pira(o,a*37,c*31,12,5,4) for a in(-1,1) for c in(-1,1)];[chif(o,s*15,50,-21,s,30,12,4.4) for s in(-1,1)]
    o.n(3);nimbo_(o,0,64,-25,27,9,16)
    o.n(4);lavac(o,[(-58,10),(-52,38),(-30,54),(-8,58)],3);lavac(o,[(58,10),(52,38),(30,54),(8,58)],3);[garra(o,s*52,-18,62,6.4,6,10,-1,0 if s>0 else np.pi) for s in(-1,1)];[estand(o,s*24,48) for s in(-1,1)]
    o.n(5);[garra(o,s*48,-42,96,8,8,18,-1,0 if s>0 else np.pi) for s in(-1,1)];o.c(0,-25,7,90,4,CARC,r2=11);o.c(0,-25,9,93,2,LAV,LUZ);fogao(o,0,94,-25,10,40);g=G(110,24,110,12);[chama(g,(cs_(a)*44,-7,sn_(a)*44),3.2,14) for a in np.arange(0,6.2,.785)];o.solto['n5helice']=(g,(0,46,-6),None)
def torre(o):   # quatro garras que seguram o fogo
    chao(o.n(1),80,80);o.c(0,0,20,-1,8,CARC,r2=18,p=4);o.c(0,0,15,0,48,CAR,r2=11.5,p=4);o.c(0,0,11,46,6,CARC,r2=18,p=4);o.c(0,0,18.8,51,1.8,OUF,oco=2.4,p=4);[garra(o,a*14,c*14,26,3.8,5,3,51,np.arctan2(c,a)) for a in(-1,1) for c in(-1,1)];o.c(0,0,14,52,2,LAV,LUZ,p=4);o.fogo(0,53,0,10,26);olhos(o,0,36,12.4,1,4);o.f('f',0,12,13.6,-3,3,0,14,-2,1.4,pix(JAN),LUZ)
    o.n(2);[o.f(l,LADO[l][0]*13.2,16,LADO[l][1]*13.2,-3,3,0,14,-2,1.4,pix(JAN),LUZ) for l in 'tde'];[pira(o,s*25,26,8,4) for s in(-1,1)];[chif(o,s*13,36,2,s,22,9,3.4) for s in(-1,1)]
    o.n(3);[garra(o,a*18,c*18,88,5.6,7,12,-1,np.arctan2(c,a)) for a in(-1,1) for c in(-1,1)];fogao(o,0,53,0,12,38);o.c(0,0,13.8,44,3,AZP,p=4)
    o.n(4);[fortim(o,s*31,-10,7,0,28,14) for s in(-1,1)];[estand(o,s*31,18,26) for s in(-1,1)]
    o.n(5);o.g.elip((0,98,0),(11,11,11),lambda X,Y,Z:mist('#f2600c','#ffe890',np.clip(1.25-np.sqrt(X*X+(Y-98)**2+Z*Z)/11*.9+acaso(np.floor(X/2),np.floor(Y/2),np.floor(Z/2))*.45,0,1)),LUZ,var=0);o.fogo(0,104,0,8,26);[garra(o,a*22,c*22,120,5.6,10,12,-1,np.arctan2(c,a)) for a in(-1,1) for c in(-1,1)];g=G(80,20,80,10);[g.elip((cs_(a)*29,0,sn_(a)*29),(4,4,4),ROC,var=0) for a in np.arange(0,6.2,1.05)];o.solto['n5helice']=(g,(0,96,0),None);lavac(o,[(-32,32),(0,36),(32,32)],2.4)
def altar(o):   # o sangue corre para as bacias
    chao(o.n(1),124,124);[(o.c(0,0,r,y,6.4,CAR if i%2==0 else CARC,p=4),o.c(0,0,r+.8,y+5,1.4,OUF,oco=2.4,p=4)) for i,(r,y) in enumerate(((40,-1),(30,5)))];o.esc(0,31,20,4,3,5,CARC);o.b(0,-4,36,20,11,15,CAR);o.b(0,-4,40,24,26,3,CARC);moldura(o,0,-4,41,25,27,1.2);o.b(0,-4,28,14,28.4,1.6,SG,CRISTAL);[o.b(x,8.6,3,1.6,14+i*3,14-i*3,SG,CRISTAL) for i,x in enumerate((-9,2,10))];o.b(0,-4,2,2,29,15,ACOC,METAL);o.b(0,-4,8,3,41,2.4,OURO,METAL);[chif(o,s*19,24,-4,s,26,10,3.8) for s in(-1,1)]
    o.n(2);[pira(o,a*31,c*31,16,5) for a in(-1,1) for c in(-1,1)]
    o.n(3);o.g.livre((-52,.6,-52),(52,2,52),lambda X,Y,Z:abs(np.hypot(X,Z)-50)<2.4,SG,LUZ);[garra(o,s*31,-36,74,6.4,7,16,-1,0 if s>0 else np.pi) for s in(-1,1)];corr(o,(-22,60,-36),(22,60,-36),3)
    o.n(4);[(o.c(s*49,14,8,0,12,CARC,r2=11),o.c(s*49,14,11.6,11,1.4,OUF,oco=2.4),o.c(s*49,14,9.4,11,2,SG,CRISTAL)) for s in(-1,1)];[estand(o,s*24,52) for s in(-1,1)];[fortim(o,s*49,-46,7.5,0,40,16) for s in(-1,1)]
    o.n(5);o.g.elip((-3.4,71,-4),(7,7,6),SG,LUZ,var=0);o.g.elip((3.4,71,-4),(7,7,6),SG,LUZ,var=0);o.g.cap((0,68,-4),(0,56,-4),8,1.5,SG,LUZ,var=0);[o.g.cap((a,76,-4),(a*1.8,84,-5),1.8,1.2,CHI,var=0) for a in(-3,3)];[garra(o,cs_(a)*55,sn_(a)*55,50,5.6,6,10,-1,a) for a in(2.7,.44)];g=G(80,24,80,12);[g.elip((cs_(a)*25,0,sn_(a)*25),(2.4,5,2.4),SG,LUZ) for a in np.arange(0,6.2,.785)];o.solto['n5helice']=(g,(0,66,-4),None)
def portal(o):   # anel de carvão com um redemoinho de fogo
    yc=46;FO=lambda X,Y,Z:np.stack([H(q) for q in('#7a1204','#d83404','#ff7a18','#ffc247','#fff0a0')])[np.clip((sn_(np.hypot(X,Y-yc)*.34+np.arctan2(Y-yc,X)*3)*1.3+2.9-np.hypot(X,Y-yc)*.05+acaso(X,Y)*.8).astype(int),0,4)]
    chao(o.n(1),130,120);o.b(0,0,76,36,-1,9,CARC);moldura(o,0,0,77,37,6.6,1.4);o.esc(0,18,32,3,3,6,CARC);o.g.livre((-36,8,-9),(36,84,9),lambda X,Y,Z:(lambda q:(q<36)&(q>25))(np.hypot(X,Y-yc)),CAR,var=0);o.g.livre((-37,8,-10),(37,84,10),lambda X,Y,Z:abs(np.hypot(X,Y-yc)-26.4)<1.3,OURO,METAL,var=0);o.g.livre((-25,8,-2),(25,72,2),lambda X,Y,Z:np.hypot(X,Y-yc)<25.4,FO,LUZ,var=0);[o.b(s*30,0,16,22,8,16,CAR) for s in(-1,1)];lavac(o,[(0,36),(-6,48),(8,60)],3.4)
    o.n(2);[pira(o,s*44,28) for s in(-1,1)];[o.g.cap((sn_(a)*35,yc+cs_(a)*35,0),(sn_(a)*52,yc+cs_(a)*52,0),4,.8,CHI,var=0) for a in(-1.35,-.9,.9,1.35)]
    o.n(3);o.cav(0,82,7,4,'#ffb52e',chif=0);[chif(o,s*12,80,0,s,44,20,5.6) for s in(-1,1)];[o.ban('f',s*31,8 if 0 else 2,18.6 if 0 else 11.4,11,20) for s in(-1,1)]
    o.n(4);[fortim(o,s*54,-28,9,0,48) for s in(-1,1)];corr(o,(-46,50,-16),(-30,62,0),4);corr(o,(46,50,-16),(30,62,0),4);[estand(o,s*52,46) for s in(-1,1)]
    o.n(5);o.c(0,0,6,92,5,CARC,r2=10);o.c(0,0,8,96,2,LAV,LUZ);fogao(o,0,97,0,9,32);[garra(o,s*42,-4,100,7,9,14,-1,0 if s>0 else np.pi) for s in(-1,1)];g=G(110,110,16,55);[chama(g,(cs_(a)*45,sn_(a)*45-5,0),3,11) for a in np.arange(0,6.2,.785)];o.solto['n5gira']=(g,(0,yc,16),None)
def muralha(o):
    o.n(1).b(0,0,48,15,0,5,CARC).b(0,0,48,12,5,18,CAR).b(0,0,48,15,23,4,CARC);[garra(o,x,0,14,3.4,0,0,26,pi/2) for x in(-18,-6,6,18)]
    o.n(2).b(0,0,48,16,21.6,1.6,LAV,LUZ)
    for x in(-17,17):o.n(3).c(x,0,8,0,32,CAR,r2=7,p=4);o.c(x,0,8.4,31,1.6,OUF,oco=2.4,p=4);garra(o.n(4),x,0,24,5,3,3,32,0 if x>0 else pi);o.n(5).f('f',x,9,7.4,-2,2,0,16,-2,1.4,pix(JAN),LUZ);o.f('t',x,9,-7.4,-2,2,0,16,-2,1.4,pix(JAN),LUZ)
    o.n(3);[o.ban(l,0,8,7 if l=='f' else -7,13,13) for l in 'ft'];corr(o.n(5),(-16,34,7),(16,34,7),7,8);o.fogo(0,27,0,4,13)
F=dict(sede=sede,garimpo=garimpo,lar=lar,loja=loja,quartel=quartel,arcano=arcano,arsenal=arsenal,colosso=colosso,altarh=altarh,torre=torre,altar=altar,portal=portal)
def com_brasa(f):return lambda o:(f(o),trinca(o))
F={k:com_brasa(f) for k,f in F.items()};muralha=com_brasa(muralha)
if __name__=='__main__':roda('demonio',F,sys.argv[1:])
