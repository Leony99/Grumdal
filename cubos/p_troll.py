# construções dos trolls: palha, madeira pintada, totens, máscaras, serpentes e selva
from p_goblin import *
PAL_=pal();MT=tro(0,('#5a3a22','#6c482a','#7e5633','#90643c'));MTH=tro(1,('#5a3a22','#6c482a','#7e5633','#90643c'));SEL=man(('#4a7a3a','#588a40','#68994a','#7aaa56'));ARE=man(('#a88a58','#b89a66','#c8aa74','#d6ba86'));TMP=ped(('#6a7a66','#788874','#869682','#95a490'),'#3f4c3e');TMC=ped(('#a8a07a','#b8b088','#c8c098','#d6cea8'),'#6e6848');VOD=('#b05aff','#d49aff','#f2dcff');SER=man(('#2a8a5a','#349c68','#40b078','#5cc68e'),3);PINT=[('#d8402c','#e85a3c'),('#2759b4','#3f78e0'),('#e8b030','#f6c850'),('#ece4cc','#fbf6e6')];TN=tab(('#5a3a22','#6c482a','#7e5633','#90643c'),6,1)
T_=dict(base=MT,par=TN,quina=MT,marco=MTH,luz=('#ffb23e','#ffc65a','#ffe08a'),cx='#3a2414')
def telha_palha(o,x,z,w,d,y,h,p=1.5,az=1,topo=0):   # telhado alto de palha com barra pintada
    o.pir(x,z,w,d,y,h,PAL_,k=3,p=p,topo=topo)
    for i in range(0,3):o.b(x,z,w-i*0,d,y-3+i,1,PAL_)
    for a in np.arange(-w/2+2,w/2,4):[o.b(x+a,z+s*(d/2-1),2,2,y-6-((a*7)%3),6,PAL_) for s in(-1,1)]
    for a in np.arange(-d/2+2,d/2,4):[o.b(x+s*(w/2-1),z+a,2,2,y-6-((a*5)%3),6,PAL_) for s in(-1,1)]
    if az:
        for t in(.16,.5):
            i=int(h*t);u=(1-i/h)**p*(1-topo)+topo;o.b(x,z,w*u+2,d*u+2,y+i,4,AZP)
    return o
def mascara(o,x,y,z,k=1.,c=0,luz=None):   # máscara tribal na frente
    q=lambda a,b,w,h,m,t=0,p=2:o.f('f',x,y,z,(a-w/2)*k,(a+w/2)*k,b*k,(b+h)*k,-1,p*k*.5,m,t);A,B,C,D=[pix(v) for v in PINT];A,B,C,D=[(A,B,C,D)[(i+c)%4] for i in range(4)]
    q(0,0,14,18,B);q(0,2,16,13,B);q(0,18,10,3,A);q(-6,18,3,6,C);q(6,18,3,6,C);q(0,20,3,7,A);[q(s*4,10,4,3.4,luz or '#1a100a',LUZ if luz else 0,3) for s in(-1,1)];[q(s*4,14,5,1.6,A,0,3.4) for s in(-1,1)];q(0,6,3,7,A,0,4);q(0,2,9,3,'#1a100a',0,3);[q(s*3,1.4,1.6,4,PAL['osso'][3],0,4) for s in(-1,1)];[q(s*7,5,1.6,4,C,0,2.6) for s in(-1,1)];return o
def totem(o,x,z,n=3,w=13,y=0,luz=None,c=0,asas=0):   # tronco com caras pintadas
    for i in range(n):yy=y+i*20;o.b(x,z,w,w,yy,20,MT);o.b(x,z,w+2,w+2,yy+17,3,pix(PINT[(i+c)%4]));mascara(o,x,yy+1,z+w/2,.72,c+i,luz)
    if asas:[o.b(x+s*(w/2+7),z,14,3,y+n*20-14,5,pix(PINT[c%4])) for s in(-1,1)];[o.b(x+s*(w/2+11),z,6,3,y+n*20-19,5,pix(PINT[(c+2)%4])) for s in(-1,1)]
    return o
def palma(o,x,z,h=44,s=0,r=20):   # palmeira
    P=[(x+np.sin(t*1.3+s)*4*t,h*t,z+np.cos(t+s)*3*t) for t in np.linspace(0,1,6)];traco(o.g,P,2.8,1.9,'#8a6a42');q=P[-1]
    for i in range(7):a=i*.9+s;[o.g.cap((q[0]+np.cos(a)*r*t,q[1]+2+np.sin(t*np.pi*.9)*7-t*t*10,q[2]+np.sin(a)*r*t),(q[0]+np.cos(a)*r*(t+.2),q[1]+2+np.sin((t+.2)*np.pi*.9)*7-(t+.2)**2*10,q[2]+np.sin(a)*r*(t+.2)),2.6*(1.1-t),2.6*(.95-t),fol(('#2f7a30','#3c8c38','#4ca044','#62b454')),var=0) for t in np.arange(0,.9,.2)]
    [o.bola(q[0]+a,q[1]-1,q[2]+b,2,pix(('#7a5030','#8a5c38'))) for a,b in((2,2),(-2,1),(0,-2))];return o
def samb(o,x,z,r=7,h=9):[o.g.cap((x,0,z),(x+np.cos(a)*r,h*(.6+.4*((i*3)%4)/3),z+np.sin(a)*r),1.6,.8,fol(('#2f7a30','#3c8c38','#4ca044','#62b454')),var=0) for i,a in enumerate(np.arange(0,6.2,.8))];return o
def cob(o,P,r=5,cab=1,luz='#ffd23a',cor=None):   # serpente de pedra ou viva; a cabeça olha para a frente
    m=cor or SER;n=len(P);[o.g.cap(P[i],P[i+1],r*(.55+.45*(i+1)/n),r*(.55+.45*(i+2)/n),m,var=0) for i in range(n-1)]
    if cab:x,y,z=P[-1];k=r/5;o.g.elip((x,y,z+3*k),(6.4*k,4.6*k,8*k),m,var=0);[o.b(x+s*3.6*k,z+7*k,2*k,2*k,y+1.6*k,2.4*k,luz,LUZ) for s in(-1,1)];[o.c(x+s*3*k,z+9*k,1*k,y-6*k,5*k,OS,r2=1*k) for s in(-1,1)];o.b(x,z+12*k,1.6*k,6*k,y-2*k,1,'#d8302c');[o.g.livre((x-11*k,y-14*k,z-3*k),(x+11*k,y+8*k,z+1*k),lambda X,Y,Z:((X-x)/(11*k))**2+((Y-y+3*k)/(11*k))**2<1,lambda X,Y,Z:np.where((abs(np.hypot((X-x)/k,(Y-y+3*k)/k)-7.5)<1.3)[...,None],AZP(X,Y,Z),m(X,Y,Z)),var=0)]
    return o
def enrosca(o,cx,cz,y0,h,R,r=6,voltas=1.5,luz='#ffd23a',a0=.4):   # serpente enrolada num telhado em bico
    P=[]
    for t in np.linspace(0,1,22):y=y0+3+h*.82*t;k=(1-(y-y0)/h)**1.35*R+r*.7;a=a0-t*voltas*2*np.pi;P.append((cx+np.cos(a)*k,y,cz+np.sin(a)*k))
    x,y,z=P[-1];P+=[(cx+4,y+8,cz-3),(cx+3,y+16,cz-4),(cx,y+22,cz+2)];return cob(o,P,r,1,luz)
def palaf(o,x,z,w,d,y,h,ht,porta=1,az=1,m=TN):   # cabana sobre estacas
    if y>4:[o.b(x+a*(w/2-2),z+c*(d/2-2),4,4,0,y,MT) for a in(-1,1) for c in(-1,1)];o.b(x,z,w+8,d+8,y-3,4,MTH)
    o.b(x,z,w,d,y,h,m);[o.b(x+a*(w/2-1),z+c*(d/2-1),4,4,y,h,MT) for a in(-1,1) for c in(-1,1)];telha_palha(o,x,z,w+16,d+16,y+h,ht,az=az);[o.jan(l,x+LADO[l][0]*w/2,y+h*.3,z+LADO[l][1]*d/2,8,9,T_['luz'],cx='#3a2414',cruz=0) for l in 'de']
    if porta:o.f('f',x,y,z+d/2,-5.5,5.5,0,h*.74,-1,1,pix(T_['luz']),LUZ);[o.f('f',x,y,z+d/2,a,b,0,h*.74+2,-1,2,MTH) for a,b in((-8,-5.5),(5.5,8))];o.f('f',x,y+h*.74,z+d/2,-8,8,0,3,-1,2.4,AZP)
    return o
def pocha(o,x,z,h=22,cs=None):o.b(x,z,3,3,0,h,MT);o.c(x,z,4,h,3,TMC);o.fogo(x,h+3,z,3.4,11,cs);return o
def sede(o):
    o.n(1).chao(154,146,ARE);[o.b(0,-10,w,w*.86,y,7,TMP if i%2==0 else TMC) for i,(w,y) in enumerate(((92,0),(76,7)))];o.esc(0,30,24,5,3,4,TMC);palaf(o,0,-12,46,36,14,24,34);[totem(o,s*34,24,2,11,0,c=1+s) for s in(-1,1)]
    o.n(2);palma(o,-58,-40,52,0);palma(o,60,-34,46,2);[pocha(o,s*20,46) for s in(-1,1)];[palaf(o,s*52,-8,20,20,8,16,20,az=0) for s in(-1,1)]
    o.n(3);o.b(0,-14,34,28,46,22,TN);[o.b(a*16,-14+c*13,4,4,46,22,MT) for a in(-1,1) for c in(-1,1)];mascara(o,0,47,0.5,1.05,1,'#ffd23a');telha_palha(o,0,-14,50,42,68,32)
    o.n(4);[totem(o,s*50,44,3,14,0,'#ffb23e',2+s,1) for s in(-1,1)];o.b(0,46,90,7,46,6,MTH) if 0 else 0;[o.ban('f',s*22,18,9,1,1) if 0 else None for s in(1,)];[samb(o,x,z) for x,z in((-64,14),(64,20),(-30,58))]
    o.n(5)   # a grande serpente no alto
    enrosca(o,0,-14,68,32,27,6.4);[o.cris(x,z,0,20,('#3fd8b0','#8cf0d4','#e0fff4'),s0=x) for x,z in((-66,58),(66,60))]
def garimpo(o):
    o.n(1).chao(140,130,ARE);M=man(('#6a6a52','#7a7a60','#8a8a6e','#9a9a7e'),4);rochedo(o,M,66,50);o.veio(.92)
    # máscara gigante na entrada
    o.b(0,8,40,8,24,24,pix(PINT[1]));o.b(0,8,46,8,26,14,pix(PINT[1]));[(o.b(s*10,12,10,2,34,7,'#1a100a'),o.b(s*10,12.6,4,2,35,4,'#ffd23a',LUZ),o.b(s*10,12.6,13,3,42,4,pix(PINT[0]))) for s in(-1,1)];o.b(0,13,7,4,28,14,pix(PINT[2]));[o.c(s*9,13,2.6,16,10,OS,r2=2.6) for s in(-1,1)];o.b(0,8,30,8,48,5,pix(PINT[0]));[o.b(q*8,8,4,4,53,9-abs(q)*2,pix(PINT[(q+4)%4])) for q in(-2,-1,0,1,2)];o.tri(0,14,60);o.carrinho(0,44)
    o.n(2);[pocha(o,s*24,24) for s in(-1,1)];o.ouro(34,48,0,9,9);samb(o,-36,46);samb(o,48,20)
    o.n(3);palaf(o,48,-8,24,24,8,18,24);palma(o,-54,-6,48,1);o.saco(-30,56,0,5);o.saco(-38,54,0,4)
    o.n(4);[totem(o,s*36,6,2,11,0,c=s+1) for s in(-1,1)] if 0 else totem(o,-38,20,3,12,0,'#ffb23e',2);[o.b(20+a*0,30,1,1,0,1,MT) for a in()];o.g.cap((26,0,30),(22,50,20),2.6,2.2,MT,var=0);o.g.cap((22,48,20),(40,56,34),2.2,1.8,MT,var=0);o.b(40,34,1.4,1.4,24,30,'#c9ad74');o.c(40,34,8,16,9,PAL_,oco=2);o.ouro(40,34,20,7,6)
    o.n(5);o.rocha(4,-36,30,82,M,s0=44);o.veio(.74);mascara(o,4,66,-16,1.3,2,'#ffd23a');[pocha(o,x,58) for x in(-16,18)];[o.g.cap((x,60,-16),(x*1.1,14,-2+abs(x)*.1),1.6,1,fol(),var=0) for x in(-24,26,-32)]
def lar(o):
    o.n(1).chao(120,116,lambda X,Y,Z:np.where((np.hypot((X-20)/40,(Z-26)/22)<1+.2*acaso(np.floor(X/4),np.floor(Z/4)))[...,None],pix(('#3a90b8','#48a4c8','#5cb6d6'))(X,Y,Z),ARE(X,Y,Z)));palaf(o,0,-8,34,30,18,22,30);[o.b(0,14+i*3,12,3,12-i*4,2,MTH) for i in range(4)];samb(o,-40,30)
    o.n(2);palma(o,-46,-30,46,0);o.b(24,34,8,22,1,4,MTH);o.b(24,34,5,18,3,3,'#3a2414');o.g.cap((30,3,30),(36,16,38),.9,.9,'#c9a060',var=0);[o.b(-28+a,24,2,2,0,18,MT) for a in(0,16)];o.b(-20,24,20,2,16,2,MTH);[o.b(-26+i*5,24,3,1.6,9,7,'#5aa0b8') for i in range(3)]
    o.n(3);palaf(o,44,-22,24,24,26,18,24);[o.b(20+i*3,-14,2.4,7,19+i*.9,2,MTH) for i in range(5)];[o.lamp('f',x,24,9) for x in(-12,12)]
    o.n(4);palaf(o,-44,0,22,22,12,18,22);totem(o,38,16,2,11,0,c=2);pocha(o,-14,42);samb(o,50,42)
    o.n(5);o.b(0,-10,24,22,60,18,TN);[o.b(a*11,-10+c*10,4,4,58,20,MT) for a in(-1,1) for c in(-1,1)];mascara(o,0,59,1.5,.9,1,'#ffd23a');telha_palha(o,0,-10,40,38,78,28);palma(o,54,-44,56,2);[o.fogo(x,y,z,2.6,8) for x,y,z in()];o.mastro(0,-10,104,18,16)
def loja(o):
    o.n(1).chao(130,120,ARE);[o.b(a*26,-10+c*14,4,4,0,30,MT) for a in(-1,1) for c in(-1,1)];telha_palha(o,0,-10,70,46,32,26,p=1.2);o.b(0,6,50,10,0,12,TN);o.b(0,6,54,13,11,2,MTH);[(o.b(x,8,5,4,13,5,c),o.b(x,8,3.4,3.4,18,4,PAL['couroclaro'][3])) for x,c in((-18,'#d8402c'),(-8,'#2b62cf'),(2,'#e8b030'))];o.b(16,7,6,5,13,7,'#6aff8a',CRISTAL);mascara(o,0,34,16,.7,0)
    o.n(2);[o.b(-50+a,24,3,3,0,28,MT) for a in(-14,14)];o.b(-50,24,34,3,26,3,MTH);[mascara(o,-50+q*10,8+abs(q)*0,25,.62,q+1) for q in(-1,0,1)];samb(o,40,34)
    o.n(3);totem(o,46,4,2,12,0,VOD[1],3,1);o.c(28,38,9,0,9,ACOE,METAL,r2=11);o.c(28,38,9,8,2,pix(VOD),LUZ);[o.bola(28+a,12,38+b,2,VOD[1],LUZ) for a,b in((3,2),(-4,-1))]
    o.n(4);palaf(o,-44,-26,24,24,10,20,26);palma(o,50,-36,50,2);[o.cav(q*18,28,16,1.3,VOD[1],chif=0) for q in(-1,1)];pocha(o,-24,48,20,(VOD[0],VOD[1],VOD[1],VOD[2]))
    o.n(5);o.b(0,-14,30,24,56,18,TN);telha_palha(o,0,-14,46,40,74,28);mascara(o,0,55,-1.5,1.1,1,VOD[1]);[o.g.elip((x,y,z),(2.6,3.4,2.6),VOD[1],LUZ) for x,y,z in((-30,26,14),(30,26,14),(-15,24,15),(15,24,15))];cob(o,[(-34,0,44),(-46,3,52),(-40,4,62),(-26,6,58),(-24,16,54),(-24,22,54)],3.6)
def quartel(o):
    o.n(1).chao(150,136,ARE);palaf(o,0,-20,64,36,4,26,36);suporte(o,-48,28);o.pali(44,40,68,20,18)
    o.n(2);boneco(o,46,30);boneco(o,30,46);[pocha(o,s*20,20) for s in(-1,1)];mascara(o,0,34,4,1,0)
    o.n(3);[totem(o,s*46,-6,3,13,0,'#ffb23e',s+1,1) for s in(-1,1)];samb(o,-60,46)
    o.n(4);palaf(o,-52,-38,22,22,30,18,24);palma(o,58,-40,52,2);[o.pali(-70,10,-70,54,20),o.pali(-70,56,-28,60,20)];[o.cav(x,22,62,1.8) for x in(-58,-38)]
    o.n(5);o.b(0,-22,36,26,52,22,TN);[o.b(a*17,-22+c*12,4,4,50,24,MT) for a in(-1,1) for c in(-1,1)];[o.jan('f',q*11,58,-9,8,10,T_['luz'],cx='#3a2414',cruz=0) for q in(-1,1)];telha_palha(o,0,-22,54,44,74,34);[o.g.cap((s*30,0,58),(s*10,40,56),2,1.6,MT,var=0) for s in(-1,1)];[o.b(s*9.5,57,5,3,36,12,ACOC,METAL) for s in(-1,1)];o.mastro(0,-22,106,22,16);o.ban('f',0,54,-8.5,1,1) if 0 else 0
def arcano(o):
    o.n(1).chao(136,130,SEL);[o.b(0,-12,w,w,y,8,TMP if i%2==0 else TMC) for i,(w,y) in enumerate(((88,0),(70,8),(52,16)))];o.esc(0,14,20,8,3,4,TMC);palaf(o,0,-12,32,30,24,20,28)
    o.n(2);[cob(o,[(s*30,8,24),(s*38,10,30),(s*36,14,36),(s*30,24,36),(s*30,32,36)],4.4,cor=TMC,luz='#6affc0') for s in(-1,1)]
    o.n(3);[(o.b(a*36,-12+c*36,10,10,8,28,TMP),o.fogo(a*36,36,-12+c*36,4,13,FV)) for a in(-1,1) for c in(-1,1)]
    o.n(4);palma(o,-58,-44,50,0);palma(o,58,-40,46,2);[samb(o,x,z) for x,z in((-56,30),(56,34),(-30,58))];mascara(o,0,46,5,1.1,1,'#6affc0');o.c(0,52,9,0,4,TMC,oco=2);o.c(0,52,7,2,1.6,'#6affc0',LUZ)
    o.n(5);enrosca(o,0,-12,44,28,26,6,1.4,'#6affc0');g=G(110,16,110,8);[g.elip((np.cos(a)*44,0,np.sin(a)*44),(3,4,3),'#8affd0',LUZ) for a in np.arange(0,6.2,1.05)];o.solto['n5helice']=(g,(0,72,-12),None)
def arsenal(o):
    o.n(1).chao(150,140,ARE);o.c(0,-20,36,0,24,TN);[o.b(np.cos(a)*35,-20+np.sin(a)*35,4,4,0,26,MT) for a in np.arange(0,6.2,.52)];o.f('f',0,0,15,-9,9,0,20,-5,3,'#1a100a',0,'-');o.f('f',0,0,11,-8,8,0,18,-1,1,pix(T_['luz']),LUZ)
    for i in range(0,40,3):o.c(0,-20,46*(1-i/42)**1.2+1,24+i,3,PAL_)
    o.c(0,-20,37,30,4,AZP);o.b(-44,34,34,9,0,9,MT);o.b(-44,34,2,11,3,8,'#c8a878')
    o.n(2);totem(o,44,28,2,14,0,'#ffb23e',0);o.b(34,46,6,3,0,5,PAL['couroclaro'][2]);o.g.cap((56,0,40),(52,30,32),1.4,1.4,MT,var=0)
    o.n(3);totem(o,-48,8,3,15,0,'#ffb23e',1,1);[(o.b(-34+a,54,3,3,0,14,MT)) for a in(-14,14)];o.b(-34,54,34,12,12,13,MT);mascara(o,-34,13,60,.6,2)
    o.n(4);palaf(o,54,-36,24,24,12,20,26);palma(o,-58,-44,52,0);[pocha(o,s*16,28) for s in(-1,1)];samb(o,64,10)
    o.n(5);totem(o,0,-20,3,22,62,'#ffd23a',2,1);[o.b(s*20,-20,14,5,104,20,pix(PINT[1])) for s in(-1,1)];[o.b(s*30,-20,8,5,110,20,pix(PINT[0])) for s in(-1,1)];o.fogo(0,122,-20,6,18);[totem(o,s*22,50,1,12,0,'#ffb23e',s+2) for s in(-1,1)]
def colosso(o):
    OV=lambda c:lambda X,Y,Z:np.where((acaso(np.floor(X/3),np.floor(Y/3),np.floor(Z/3))>.8)[...,None],pix(PINT[c])(X,Y,Z),pix(('#dcd0a8','#e8deba','#f4ecd0'))(X,Y,Z))
    o.n(1).chao(154,146,ARE);[o.g.cap((np.cos(a)*36,3+(i%3)*2.5,4+np.sin(a)*32),(np.cos(a+.34)*36,5+(i%2)*3,4+np.sin(a+.34)*32),4,3.4,(PAL_ if i%2 else MT),var=0) for i,a in enumerate(np.arange(0,6.3,.17))];o.c(0,4,32,0,3,PAL_,zx=.9);o.g.elip((-10,17,0),(12,16,12),OV(1),var=0);o.g.elip((14,14,10),(10,13,10),OV(0),var=0)
    o.n(2);o.g.elip((8,14,-14),(10,13,10),OV(2),var=0);palma(o,-58,-36,54,0,24);palma(o,60,-30,48,2,22);samb(o,-54,40);samb(o,54,44)
    o.n(3);CQ=OV(1);zig=lambda X,Z,c,q:3*abs(((np.arctan2(Z-q,X-c)*3.2)%2)-1)   # casca aberta, a tampa caída e o cocho de folhas
    o.g.livre((30,0,30),(56,18,56),lambda X,Y,Z:(lambda e,i:(e<1)&(i>1)&(Y<9+2*zig(X,Z,43,43)))(((X-43)/12)**2+((Y-11)/13)**2+((Z-43)/12)**2,((X-43)/10)**2+((Y-11)/11)**2+((Z-43)/10)**2),CQ,var=0);o.c(43,43,9,1,2,pix(('#e8c050','#f4d878')));o.g.livre((56,0,20),(80,12,44),lambda X,Y,Z:(lambda e,i:(e<1)&(i>1)&(Y<6+2*zig(X,Z,66,33)))(((X-66)/9)**2+((Y-7)/9)**2+((Z-33)/9)**2,((X-66)/7.4)**2+((Y-7)/7.4)**2+((Z-33)/7.4)**2),CQ,var=0)
    o.b(22,56,26,10,0,7,MTH);o.b(22,56,22,6,4,3.4,0,0,'-');[o.g.elip((14+i*5.4,7.4,56),(4,2.6,3.4),fol(('#3c8c38','#4ca044','#62b454','#7ac86a')),var=0) for i in range(4)];[o.g.cap((-34+i*4,1.6,48+i*5),(-26+i*4,2,46+i*5),1.3,1.3,PAL['osso'][2],var=0) for i in range(2)]
    o.n(4);[totem(o,s*48,-44,3,14,0,'#ffb23e',s+1,1) for s in(-1,1)];o.b(0,-46,98,6,50,5,MTH);o.b(0,-46,84,3,18,32,TN);mascara(o,0,18,-44,1.5,1,'#ffd23a');[pocha(o,x,z) for x,z in((-46,30),(-20,54))]
    o.n(5);telha_palha(o,0,-46,112,30,64,30,p=1.1);[traco(o.g,[(s*30,58,-34),(s*46,70,-20),(s*50,92,-14)],6,1.4,PAL['osso'][3]) for s in(-1,1)];traco(o.g,[(0,58,-32),(0,66,-18),(0,82,-12)],5,1.4,PAL['osso'][3]);[(o.b(s*30-6,60,3,3,0,28,MT),o.ban('f',s*30-6,8,61.6,11,18)) for s in(-1,)];o.mastro(0,-46,92,26,20)
def altarh(o):
    o.n(1).chao(130,126,ARE);[o.c(0,0,r,y,6,TMP if i%2==0 else TMC,p=4) for i,(r,y) in enumerate(((44,0),(34,6)))];o.esc(0,33,20,4,3,5,TMC);o.b(0,-4,24,16,12,12,TMC);o.b(0,-4,28,20,24,3,MTH);mascara(o,0,27,-1,1.3,1,'#ffd23a')
    o.n(2);[totem(o,s*36,-24,2,12,4,'#ffb23e',s+1) for s in(-1,1)];[pocha(o,s*30,34) for s in(-1,1)]
    o.n(3);[(mascara(o,s*22,30,-22,1.1,s+2,'#ffd23a'),o.b(s*22,-25,4,4,8,30,MT)) for s in(-1,1)];o.b(0,-26,4,4,8,60,MT);mascara(o,0,62,-23,1.6,0,'#ffd23a');[o.g.cap((-1+s*6,86,-26),(s*22,106,-28),2,1.4,pix(PINT[(s+2)%4]),var=0) for s in(-1,1)]
    o.n(4);palma(o,-58,-30,48,0);palma(o,58,-28,44,2);[samb(o,x,z) for x,z in((-54,30),(54,28))];[(o.b(s*22,50,3,3,0,28,MT),o.ban('f',s*22,8,51.6,11,18)) for s in(-1,1)]
    o.n(5);[o.g.cap((s*(6+i*6),84-i*3,-28),(s*(12+i*13),116-i*8,-30),3,1.6,pix(PINT[(i+(s>0))%4]),var=0) for s in(-1,1) for i in range(4)];o.g.cap((0,88,-28),(0,124,-30),3.4,1.8,pix(PINT[2]),var=0);g=G(110,30,110,15);[(g.livre((np.cos(a)*42-6,-8,np.sin(a)*42-2),(np.cos(a)*42+6,8,np.sin(a)*42+2),lambda X,Y,Z,a=a:(abs(X-np.cos(a)*42)<5-(Y<-3)*2)&(abs(Z-np.sin(a)*42)<1.4),pix(PINT[i%4]),var=0),[g.caixa((np.cos(a)*42+s*2-1,0,np.sin(a)*42-2),(np.cos(a)*42+s*2+1,2.4,np.sin(a)*42+2.4),'#ffd23a',LUZ) for s in(-1,1)]) for i,a in enumerate(np.arange(0,6.2,1.05))];o.solto['n5helice']=(g,(0,54,-4),None)
def torre(o):
    o.n(1).chao(80,80,ARE);totem(o,0,0,2,20,0,'#ffb23e',1);cob(o,[(0,40,-6),(-6,46,-4),(-2,54,0),(0,58,4)],6.4);[o.fogo(0,0,0,.1,.1) for _ in()];samb(o,-24,18)
    o.n(2);[o.b(s*20,0,20,5,28,7,pix(PINT[1])) for s in(-1,1)];[o.b(s*26,0,8,5,21,7,pix(PINT[2])) for s in(-1,1)];[pocha(o,s*22,24,18) for s in(-1,1)]
    o.n(3);cob(o,[(16,0,6),(18,8,-10),(4,16,-17),(-14,22,-12),(-16,30,8),(0,36,16),(14,40,8)],4.4,0);o.b(0,0,34,34,-1,6,TMP)
    o.n(4);[(totem(o,s*28,-8,1,12,0,'#ffb23e',s+2),o.fogo(s*28,20,-8,4,13,FV)) for s in(-1,1)];[(o.b(s*30,14,3,3,0,28,MT),o.ban('f',s*30,8,15.6,10,18)) for s in(-1,1)]
    o.n(5);[o.b(a*18,c*18-4,4,4,5,78,MT) for a in(-1,1) for c in(-1,1)];telha_palha(o,0,-4,56,56,84,30,p=1.4);mascara(o,0,82,25,1.05,1,'#ffd23a');o.mastro(0,-4,112,20,14);[o.cris(x,z,0,18,('#3fd8b0','#8cf0d4','#e0fff4'),s0=x) for x,z in((-30,-26),(30,-26))]
def cabana(o):
    VF=(VOD[0],VOD[1],VOD[1],VOD[2]);o.n(1).chao(126,120,SEL)
    def cb(x,z,r,y,h,ht,az=1):
        o.c(x,z,r,y,h,TN);[o.b(x+np.cos(a)*r,z+np.sin(a)*r,3.4,3.4,y,h,MT) for a in np.arange(.39,6.4,.785)]
        for i in range(0,ht,3):o.c(x,z,(r+9)*(1-i/ht)**1.25+1,y+h+i,3,PAL_)
        az and o.c(x,z,(r+9)*(1-ht*.2/ht)**1.25+2,y+h+int(ht*.2),4,AZP)
    cb(0,-12,24,0,24,36);o.f('f',0,0,12,-6,6,0,17,-3,1.6,pix(VOD),LUZ);o.f('f',0,17,12,-9,9,0,3,-3,3,MTH);o.fogueira(28,34,5,cs=VF);o.cav(0,26,16,1.8,VOD[1])
    o.n(2);[(o.b(x,z,2.4,2.4,0,24,MT),o.cav(x,24,z+1,1.4,VOD[1],chif=0)) for x,z in((-30,30),(-14,42),(48,18))];samb(o,-46,8)
    o.n(3);cb(-42,-24,14,8,18,24,0);o.b(-42,-24,32,32,5,3,MTH);[o.b(-42+a*12,-24+c*12,3,3,0,6,MT) for a in(-1,1) for c in(-1,1)];[o.g.elip((np.cos(a)*32,30,-12+np.sin(a)*32),(2.4,4,2.4),VOD[1],LUZ) for a in(.5,1.2,1.95,2.65)]
    o.n(4);totem(o,46,-14,3,13,0,VOD[1],2,1);palma(o,-54,-50,54,0);[(o.c(x,z,4,0,7,c),o.c(x,z,2.4,7,3,PAL['couroclaro'][3])) for x,z,c in((-40,40,'#d8402c'),(-46,32,'#2b62cf'),(-34,48,'#e8b030'))]
    o.n(5);cb(0,-12,13,54,16,26);o.cav(0,60,3,3,VOD[1]);o.bola(0,104,-12,5,VOD[1],LUZ);g=G(100,24,100,12);[caveira(g,np.cos(a)*36,-4,np.sin(a)*36,1.3,0,VOD[1]) for a in np.arange(0,6.2,1.26)];o.solto['n5helice']=(g,(0,72,-12),None);[(o.b(x,54,3,3,0,28,MT),o.ban('f',x,8,55.6,11,18)) for x in(-12,14)]
def fogueira(o):
    o.n(1).chao(124,120,ARE);o.c(0,0,18,0,5,TMP,oco=5);[o.g.cap((np.cos(a)*13,2,np.sin(a)*13),(np.cos(a)*2,18,np.sin(a)*2),2.4,2,MT,var=0) for a in np.arange(0,6.2,.785)];o.fogo(0,4,0,9,26);[o.b(np.cos(a)*36,np.sin(a)*34,18,7,0,6,MT) for a in(.8,2.35)]
    o.n(2);[totem(o,s*38,-18,2,12,0,'#ffb23e',s+1) for s in(-1,1)];samb(o,-52,14)
    def tb(x,z):o.c(x,z,8,0,13,TN);o.c(x,z,8.6,2,3,AZP);o.c(x,z,9,11,3,pix(('#e4cfaa','#efdcbc')))
    o.n(3);tb(-34,40);tb(34,40);o.b(0,-40,5,5,0,60,MT);mascara(o,0,40,-37,1.8,1,'#ffd23a');[o.b(s*14,-40,4,4,0,44,MT) for s in(-1,1)]
    o.n(4);[totem(o,s*22,-42,3,13,0,'#ffb23e',s+3,1) for s in(-1,1)];palma(o,-56,-40,50,0);palma(o,56,-42,46,2);[pocha(o,s*50,18) for s in(-1,1)]
    o.n(5);o.fogo(0,8,0,15,52);g=G(120,16,120,8);[chama(g,(np.cos(a)*46,-6,np.sin(a)*46),3,11) for a in np.arange(0,6.2,1.05)];o.solto['n5helice']=(g,(0,48,0),None);[o.g.cap((s_*(6+i*6),76-i*3,-41),(s_*(12+i*12),106-i*8,-43),3,1.6,pix(PINT[(i+(s_>0))%4]),var=0) for s_ in(-1,1) for i in range(3)];[(o.b(s*16,54,3,3,0,28,MT),o.ban('f',s*16,8,55.6,11,18)) for s in(-1,1)]
F=dict(sede=sede,garimpo=garimpo,lar=lar,loja=loja,quartel=quartel,arcano=arcano,arsenal=arsenal,colosso=colosso,altarh=altarh,torre=torre,cabana=cabana,fogueira=fogueira)
if __name__=='__main__':roda('troll',F,sys.argv[1:])
