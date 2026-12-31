# construções dos demônios: obsidiana rachada, lava, espinhos, correntes e chifres
from p_elfo import *
OB=ped(('#3a2830','#46303a','#533a45','#614551'),'#ff6a1a' if 0 else '#1c1218');OBC=ped(('#6a4a50','#7a565c','#8a6268','#9a7076'),'#38242a');RC=man(('#3c2a2e','#4a3438','#583e42','#684a4e'),5);SAN=tel(('#6a1a20','#7f2228','#942c30','#a8383a'));LAV=lambda X,Y,Z:np.stack([H(q) for q in('#e8400c','#ff7a18','#ffb52e','#ffe070')])[np.clip((acaso(np.floor(X/3),np.floor(Y/3),np.floor(Z/3))*2.6+acaso(X,Y,Z)*1.2).astype(int),0,3)];PD=man(('#4a3034','#573a3c','#654446','#744f50'),6);ESP=pix(('#2a1a20','#382229','#4a2e35'));FG=('#ff7a18','#ffa52e','#ffd870')
D_=dict(base=OB,par=OB,quina=OBC,marco=OBC,luz=FG,cx='#24161c',pm=tab(('#3a1a1c','#4a2224','#5a2a2a','#6a3432'),4,1))
def racha(o,P,r=2.2):   # rachadura de lava no chão
    [o.g.livre((min(a[0],b[0])-r-2,.5,min(a[1],b[1])-r-2),(max(a[0],b[0])+r+2,2,max(a[1],b[1])+r+2),lambda X,Y,Z,a=a,b=b:(lambda t:np.hypot(X-a[0]-(b[0]-a[0])*t,Z-a[1]-(b[1]-a[1])*t)<r*(.6+.8*acaso(np.floor(X/3),np.floor(Z/3))))(np.clip(((X-a[0])*(b[0]-a[0])+(Z-a[1])*(b[1]-a[1]))/max(1,(b[0]-a[0])**2+(b[1]-a[1])**2),0,1)),LAV,LUZ,var=0) for a,b in zip(P,P[1:])];return o
def espinho(o,x,z,h,r=6,inc=0,y=-1,m=ESP,ang=None):   # espinho de rocha curvo
    a=np.arctan2(z,x) if ang is None else ang;dx,dz=np.cos(a),np.sin(a);n=9
    for i in range(n):t0,t1=i/n,(i+1)/n;f=lambda t:(x+dx*inc*t*t,y+h*t,z+dz*inc*t*t);o.g.cap(f(t0),f(t1),r*(1-t0*.9),r*(1-t1*.9),m,var=0)
    return o
def torrei(o,x,z,w,y,h,ht=22,luz=FG,az=1):   # torre de obsidiana com coroa de espinhos
    o.b(x,z,w+7,w+7,y-1 if y<2 else y,8,OB);o.b(x,z,w,w,y,h,OB);[o.b(x+a*(w/2-1.5),z+c*(w/2-1.5),5,5,y,h,OBC) for a in(-1,1) for c in(-1,1)];o.b(x,z,w+6,w+6,y+h-4,6,OBC);[espinho(o,x+a*(w/2),z+c*(w/2),ht*.8,3.4,-3 if 0 else 5,y+h+1,ang=np.arctan2(c,a)) for a in(-1,1) for c in(-1,1)];o.pir(x,z,w-1,w-1,y+h+2,ht,SAN,p=1.2);az and o.cruz(x,z,w-1,w-1,y+h+2,ht,max(4,w*.3),p=1.2)
    [o.f(l,x+LADO[l][0]*w/2,y+h*.4,z+LADO[l][1]*w/2,-2.5,2.5,0,h*.3,-1,1,pix(luz),LUZ) for l in 'ftde'];return o
def corr(o,a,b,cai=8,n=10):   # corrente pendurada
    [o.b(a[0]+(b[0]-a[0])*t,a[2]+(b[2]-a[2])*t,3 if i%2 else 1.6,1.6 if i%2 else 3,a[1]+(b[1]-a[1])*t-np.sin(t*np.pi)*cai-1.5,3.4,ACOE,METAL) for i,t in enumerate(np.linspace(0,1,n))];return o
def pira(o,x,z,h=10,r=5,y=0):o.c(x,z,r*.7,y,h,OBC,r2=r*.5);o.c(x,z,r*.6,y+h,4,OB,r2=r+1);o.c(x,z,r,y+h+3,1.4,LAV,LUZ);o.fogo(x,y+h+4,z,r*.8,r*2.8);return o
def sede(o):
    o.n(1).chao(150,146,PD);racha(o,[(-60,30),(-34,24),(-12,40),(14,34),(40,46),(64,36)],3);racha(o,[(-12,40),(-4,62)],2.4);o.casa(0,-14,54,44,0,34,D_,nj=2);o.pir(0,-14,64,54,34,26,SAN,p=1.2);o.cruz(0,-14,64,54,34,26,16,p=1.2);o.crn(0,56,-14,1.5);[espinho(o,s*40,4,44,8,-8) for s in(-1,1)];[pira(o,s*18,20) for s in(-1,1)];o.cav(0,30,10,2.4,'#ff8a2a')
    o.n(2);[torrei(o,s*46,-34,20,0,52) for s in(-1,1)];[o.ban('f',s*20,8,8.5,9,20) for s in(-1,1)]
    o.n(3);o.b(0,-16,46,36,34,38,OB);[o.b(a*21,-16+c*16,7,7,34,38,OBC) for a in(-1,1) for c in(-1,1)];o.b(0,-16,54,44,70,6,OBC);[espinho(o,a*26,-16+c*21,24,4.4,6,74,ang=np.arctan2(c,a)) for a in(-1,1) for c in(-1,1)];[o.f('f',q*13,46,2,-4,4,0,18,-1,1,pix(FG),LUZ) for q in(-1,1)];o.ban('f',0,44,2.5,12,24);o.n(3,4);o.pir(0,-16,46,36,76,24,SAN,p=1.2)
    o.n(4);[torrei(o,s*58,34,18,0,42) for s in(-1,1)];[o.b(s*37,40,26,8,0,20,OB) for s in(-1,1)];[espinho(o,s*x,44,18,3.4,5,18,ang=1.57) for s in(-1,1) for x in(30,40)];[(o.b(s*19,40,10,10,0,36,OBC),espinho(o,s*19,40,26,4.4,-10,36,ang=0 if s>0 else np.pi)) for s in(-1,1)];o.cav(0,34,44,3.4,'#ff8a2a');corr(o,(-16,38,42),(16,38,42),4)
    o.n(5);torrei(o,0,-16,30,76,34,40);[espinho(o,s*34,-40,110,9,-18,ang=0 if s>0 else np.pi) for s in(-1,1)];o.g.livre((-8,120,-24),(8,150,-8),lambda X,Y,Z:np.zeros_like(X)>1,LAV) if 0 else 0;o.bola(0,160,-16,7,'#ffb04a',LUZ);[traco(o.g,[(s*3,146,-16),(s*13,152,-16),(s*14,166,-16),(s*7,176,-16)],3,1,'#4a2e35') for s in(-1,1)];[o.f('f',x,0,45,-2,2,0,1,0,1,LAV,LUZ) for x in()];[pira(o,s*24,62,12,6) for s in(-1,1)];o.b(0,2.4,10,1.4,38,30,LAV,LUZ) if 0 else 0
def garimpo(o):
    o.n(1).chao(140,130,PD);rochedo(o,RC);o.veio(.93);o.f('f',0,0,2,-10,10,0,24,-1,1,LAV,LUZ);[espinho(o,s*15,12,40,5.4,-12,ang=0 if s>0 else np.pi) for s in(-1,1)];racha(o,[(0,10),(-4,26),(4,40),(0,60)],4);o.ouro(-34,38,0,8,8)
    o.n(2);[(o.c(x,z,9,0,6,RC,oco=3),o.c(x,z,6.4,2,3,pix(('#e8c020','#ffe050','#fff48a')),LUZ)) for x,z in((38,40),(-44,18))];o.cris(28,54,0,14,('#e8c020','#ffe050','#fff8a0'))
    o.n(3);o.b(46,4,26,26,0,24,OB);o.b(46,4,30,30,22,4,OBC);o.f('f',46,0,17,-7,7,0,15,-1,1,LAV,LUZ);o.pir(46,4,32,32,26,18,SAN);o.cruz(46,4,32,32,26,18,9);pira(o,-22,28)
    o.n(4);[espinho(o,-44+s*14,-10,70,6,-12,ang=0 if s>0 else np.pi) for s in(-1,1)];corr(o,(-44,62,-10),(-44,30,-10),0,8);o.c(-44,-10,9,16,14,met('ferro',9),METAL,r2=11);o.c(-44,-10,9.6,28,2.4,LAV,LUZ);o.ban('f',0,30,16,12,18)
    o.n(5);o.rocha(4,-34,30,84,RC,s0=44);o.veio(.76);o.c(4,-34,12,78,8,RC,oco=4);o.c(4,-34,9,79,4,LAV,LUZ);o.fogo(4,82,-34,8,22);racha(o,[(4,-6),(4,-4)],1) if 0 else o.g.livre((-2,20,-20),(12,84,2),lambda X,Y,Z:(abs(X-4-np.sin(Y*.15)*3)<2.6)&(Z>-20+(84-Y)*.05)&(Z<-19+(84-Y)*.34),LAV,LUZ,var=0);[espinho(o,x,z,44,7,8) for x,z in((-64,-24),(66,-28))];o.crn(4,40,14,2.2,'pelob' if 0 else 'osso')
def lar(o):
    CA=lambda X,Y,Z:np.where(((abs((Y+np.sin(X*.2+Z*.2)*4)%13)<1.8))[...,None],LAV(X,Y,Z),man(('#5a2a30','#6a3238','#7a3c40','#8c484a'),3)(X,Y,Z))
    def cas(x,z,r,h,y=0):o.g.livre((x-r-1,y,z-r-1),(x+r+1,y+h,z+r+1),lambda X,Y,Z:np.hypot(X-x,Z-z)<r*np.sin(np.clip((Y-y+h*.18)/(h*1.18),0,1)*np.pi)**.62,CA,var=0);o.g.t[(o.g.c[...,0]>.85)&(o.g.c[...,2]<.5)&o.g.f]=LUZ;[espinho(o,x+np.cos(a)*r*.9,z+np.sin(a)*r*.9,h*.5,3.4,-3,y,ang=a) for a in np.arange(.4,6.3,1.26)]
    o.n(1).chao(130,126,PD);cas(0,-8,22,52);o.f('f',0,0,14,-7,7,0,16,-8,2,'#1a0c0e',0,'-');o.f('f',0,0,7,-6,6,0,14,-1,1,LAV,LUZ);racha(o,[(0,16),(8,34),(-6,54)],2.6)
    o.n(2);cas(-40,14,14,34);cas(40,20,12,28)
    o.n(3);[espinho(o,np.cos(a)*30,-8+np.sin(a)*30,66,7,-14,ang=a) for a in(2.6,3.6,4.71,5.8,.55)];corr(o,(-24,46,-8),(24,46,-8),10) if 0 else 0;pira(o,-20,38);pira(o,22,40)
    o.n(4);cas(-44,-32,16,44);cas(44,-28,16,42);[o.ban('f',s*22,1,1,1,1) if 0 else None for s in(1,)];o.b(0,34,4,4,0,1,PD) if 0 else 0;[(o.b(s*30,52,3,3,0,30,ESP),o.ban('f',s*30,8,53.6,11,20)) for s in(-1,1)]
    o.n(5);cas(0,-10,17,46,48);o.bola(0,100,-10,7,'#ffb04a',LUZ);[traco(o.g,[(s*4,84,-10),(s*14,92,-10),(s*15,106,-10),(s*7,116,-10)],3.4,1,'#4a2e35') for s in(-1,1)];o.c(0,-10,20,52,4,AZP);[o.f('f',0,0,0,0,1,0,1,0,1,LAV) for _ in()];[espinho(o,x,z,36,6,8) for x,z in((-62,0),(62,0))]
def loja(o):
    o.n(1).chao(130,120,PD);[espinho(o,s*30,-12+c*14,50,5,-10,ang=0 if s>0 else np.pi) for s in(-1,1) for c in(-1,1)];[o.b(0,-28+q,56,2,46-q*.24,3,SAN) for q in range(0,42,2)];[o.b(0,-28+q,18,2,47.4-q*.24,3,AZP) for q in range(0,42,2)];o.b(0,8,48,11,0,12,OB);o.b(0,8,54,14,12,3,OBC);o.b(-10,8,14,9,15,2,'#e8d8b0');o.b(-10,8,10,1,17,.8,'#a02020');o.fogo(14,15,8,3,10);[o.c(20-i*0,8,2,15,5,c,CRISTAL) for i,c in ()]
    o.n(2);o.b(-44,24,22,18,0,10,OB);[(o.b(-51+i*7,24,4,4,10,7,c,LUZ),o.b(-51+i*7,24,5,5,17,2,ACOE,METAL)) for i,c in enumerate(('#ff5a3a','#b05aff','#5ac8ff'))];pira(o,36,28)
    o.n(3);o.casa(0,-44,50,24,0,40,D_,porta=0,nj=2);o.pir(0,-44,60,34,40,24,SAN,p=1.2);o.cav(0,46,-28,3,'#ff8a2a')
    o.n(4);torrei(o,-44,-36,18,0,50);corr(o,(-28,42,6),(28,42,6),8);[o.cav(q*14,28,6,1.4,'#ff8a2a',chif=0) for q in(-1,1)];o.ouro(38,46,0,9,9);racha(o,[(-20,40),(0,48),(20,38)],2.4)
    o.n(5);torrei(o,44,-36,18,0,50);o.crn(0,64,-44,2.4);o.g.livre((-20,.4,20),(20,1.8,60),lambda X,Y,Z:(abs(np.hypot(X,Z-40)-17)<1.2)|((np.hypot(X,Z-40)<17)&((abs(X)<1.2)|(abs(X*.5-(Z-40)*.87)<1.2)|(abs(X*.5+(Z-40)*.87)<1.2))),'#ff5a2a',LUZ);o.g.elip((0,14,40),(5,8,5),'#ffb04a',LUZ);[pira(o,s*52,50) for s in(-1,1)]
def quartel(o):
    o.n(1).chao(150,140,PD);o.c(0,20,34,0,8,OB,oco=7);o.c(0,20,28,1,2.4,LAV,LUZ);[espinho(o,np.cos(a)*33,20+np.sin(a)*33,22,4,-8,6,ang=a) for a in np.arange(.2,6.3,.7)];o.casa(0,-38,56,30,0,32,D_,nj=2);o.pir(0,-38,66,40,32,22,SAN,p=1.2);o.cruz(0,-38,66,40,32,22,14,p=1.2)
    o.n(2);[(espinho(o,s*46,16,52,6,-14,ang=0 if s>0 else np.pi)) for s in(-1,1)];suporte(o,-54,46);[o.g.cap((x,2,z),(x+dx,16,z),2,1.6,OS,var=0) for x,z,dx in((-10,24,2),(12,16,-2),(2,32,1))]
    o.n(3);[torrei(o,s*48,-38,20,0,50) for s in(-1,1)];corr(o,(-36,48,16),(36,48,16),14);[o.ban('f',s*19,8,-22.6,9,18) for s in(-1,1)]
    o.n(4);o.b(0,-40,38,24,34,28,OB);o.b(0,-40,44,30,60,5,OBC);[o.f('f',q*10,42,-28,-3,3,0,13,-1,1,pix(FG),LUZ) for q in(-1,1)];[espinho(o,a*20,-40+c*13,18,3.6,4,64,ang=np.arctan2(c,a)) for a in(-1,1) for c in(-1,1)];o.b(0,20,20,20,20,2,ACOE,METAL) if 0 else 0;[pira(o,x,58) for x in(-24,24)]
    o.n(5);o.pir(0,-40,36,22,65,28,SAN,p=1.2);o.crn(0,88,-40,2.4);o.cav(0,64,-24,4,'#ff8a2a');[espinho(o,s*62,-6,74,8,-16,ang=0 if s>0 else np.pi) for s in(-1,1)];o.fogo(0,3,20,10,20)
def arcano(o):
    o.n(1).chao(130,130,PD);[o.b(0,-10,w,w,y,6,OB if i%2==0 else OBC) for i,(w,y) in enumerate(((84,0),(68,6)))];o.esc(0,24,24,4,3,5,OBC);[(o.b(a*24,-10+c*24,9,9,12,36,OBC),) for a in(-1,1) for c in(-1,1)];o.b(0,-10,64,64,48,6,OB);[espinho(o,a*30,-10+c*30,18,4,5,52,ang=np.arctan2(c,a)) for a in(-1,1) for c in(-1,1)];o.c(0,-10,12,12,6,OB);o.c(0,-10,9,17,2,LAV,LUZ);o.fogo(0,18,-10,9,28)
    o.n(2);[pira(o,s*42,34,14,6) for s in(-1,1)];o.cav(0,46,23,2.6,'#ff8a2a')
    o.n(3);o.pir(0,-10,60,60,54,26,SAN,p=1.2);o.cruz(0,-10,60,60,54,26,14,p=1.2);[o.ban('f',s*24,16,-1,1,1) if 0 else None for s in(1,)];[o.ban('f',s*24,18,19,9,24) for s in(-1,1)]
    o.n(4);[torrei(o,s*50,-46,16,0,58) for s in(-1,1)];racha(o,[(-56,20),(-46,40),(-20,56),(0,52),(24,58),(50,44)],3)
    o.n(5);o.c(0,-10,12,76,14,OB,r2=9);o.c(0,-10,9,90,5,OBC,r2=14);o.c(0,-10,12,93.6,1.6,LAV,LUZ);o.fogo(0,95,-10,11,34);g=G(100,24,100,12);[chama(g,(np.cos(a)*40,-7,np.sin(a)*40),3.4,14) for a in np.arange(0,6.2,1.05)];o.solto['n5helice']=(g,(0,72,-10),None)
def arsenal(o):
    o.n(1).chao(154,146,PD);o.g.livre((-52,0,-42),(52,24,46),lambda X,Y,Z:(lambda q:(q<49-Y*.7-4*acaso(np.floor(X/5),np.floor(Y/5),np.floor(Z/5)))&(q>31+(20-Y)*.0+Y*.3))(np.hypot(X,(Z-2)*1.1))&(Y<20-3*acaso(np.floor(X/6),np.floor(Z/6))),RC,var=0);o.c(0,2,33,0,3,LAV,LUZ);[o.rocha(x,z,8,10,ROCHA if 0 else RC,s0=x) for x,z in((-14,-4),(12,10))]
    o.n(2);[espinho(o,np.cos(a)*46,2+np.sin(a)*42,48,7,-10,ang=a) for a in(3.4,4.2,5.2,6.0)];pira(o,-60,40);pira(o,60,40)
    o.n(3)   # infernal caído
    IN=lambda X,Y,Z:np.where((acaso(np.floor(X/4),np.floor(Y/4),np.floor(Z/4))>.74)[...,None],LAV(X,Y,Z),RC(X,Y,Z));o.g.livre((-16,3,-14),(16,44,14),lambda X,Y,Z:((X/13)**2+((Y-20)/14)**2+(Z/11)**2<1)|((X/7)**2+((Y-37)/7)**2+((Z-3)/7)**2<1),IN,var=0);[(o.g.cap((s*13,28,0),(s*23,18,8),5.4,5,IN,var=0),o.g.cap((s*23,18,8),(s*21,5,14),5.4,7,IN,var=0)) for s in(-1,1)];[o.b(s*3,10.5,2.4,2,37,2.4,'#ffe070',LUZ) for s in(-1,1)];o.fogo(0,42,2,6,14);o.g.t[(o.g.c[...,0]>.85)&(o.g.c[...,2]<.5)&o.g.f]=LUZ
    o.n(4);torrei(o,-50,-50,20,0,58);torrei(o,50,-50,20,0,58);corr(o,(-40,54,-44),(-10,26,-4),6);corr(o,(40,54,-44),(10,26,-4),6);[(o.b(s*30,60,3,3,0,28,ESP),o.ban('f',s*30,7,61.6,11,18)) for s in(-1,1)]
    o.n(5)   # meteoro caindo
    o.g.livre((-46,70,-34),(-10,106,2),lambda X,Y,Z:np.hypot(np.hypot(X+28,Y-88),Z+16)<11+2.4*acaso(np.floor(X/4),np.floor(Y/4),np.floor(Z/4)),IN,var=0) if 0 else 0;g=G(60,90,60,30);g.livre((-12,-12,-12),(12,12,12),lambda X,Y,Z:np.sqrt(X*X+Y*Y+Z*Z)<9+2.4*acaso(np.floor(X/4),np.floor(Y/4),np.floor(Z/4)),IN,var=0);[g.livre((0,0,-20),(26,56,8),lambda X,Y,Z:(lambda t:np.hypot(X-t*.34,Z+t*.24)<8*(1-t/50)*(.6+.7*acaso(np.floor(X/2),np.floor(Y/3),np.floor(Z/2))))(Y),LAV,LUZ,'novo' if 0 else '+',var=0)];g.t[(g.c[...,0]>.85)&(g.c[...,2]<.5)&g.f]=LUZ;o.solto['n5']=None;del o.solto['n5'];o.solto['n5meteoro']=(g,(0,96,-6),None);[espinho(o,np.cos(a)*64,2+np.sin(a)*56,62,8,-16,ang=a) for a in(2.9,.24)]
def colosso(o):
    o.n(1).chao(154,146,PD);o.b(0,-30,104,46,0,46,OB);[o.b(a*50,-30+c*21,9,9,0,46,OBC) for a in(-1,1) for c in(-1,1)];o.b(0,-30,112,54,44,6,OBC)
    for q in(-1,0,1):x=q*33;o.f('f',x,0,-7,-12,12,0,30,-14,3,'#140a0c',0,'-');o.f('f',x,0,-18,-11,11,0,28,-1,1,LAV if q==0 else pix(('#5a1a14','#7a2418','#9a3020')),LUZ);[o.f('f',x,0,-7,a,b,0,30,-1,3,OBC) for a,b in((-15,-12),(12,15))];[o.b(x+k,-6,2,2,18,12,OS) for k in(-9,-4,1,6)];[o.b(x+k,-6,2,2,0,6,OS) for k in(-7,-2,3,8)]
    o.n(2);[(pira(o,s*17,8)) for s in(-1,1)];racha(o,[(-50,20),(-20,30),(6,22),(30,34),(56,24)],2.6);[o.g.cap((x,2,z),(x+10,3,z+4),2,2,OS,var=0) for x,z in((-40,40),(28,46))]
    o.n(3)   # cão do abismo na coleira
    CP=pix(('#5a2a2c','#6a3434','#7c4040'));o.g.elip((0,16,30),(9,9,14),CP,var=0);[o.b(a*7,30+c*10,5,6,0,14,CP) for a in(-1,1) for c in(-1,1)]
    for q in(-1,0,1):o.b(q*10,46+(q==0)*4,8,9,18+(q==0)*4,9,CP);o.b(q*10,52+(q==0)*4,5,6,18+(q==0)*4,5,CP);[o.b(q*10+s*2.2,50.6+(q==0)*4,1.6,1,23+(q==0)*4,2,'#ffd23a',LUZ) for s in(-1,1)];[o.b(q*10+s*3,44+(q==0)*4,2,3,27+(q==0)*4,4,CP) for s in(-1,1)]
    o.b(0,38,22,3,16,4,AZP);corr(o,(6,20,38),(33,20,-4),10)
    o.n(4);[torrei(o,s*60,-36,22,0,64) for s in(-1,1)];[o.ban('f',s*17,34,-2,1,1) if 0 else None for s in(1,)];[espinho(o,x,-8,24,4.4,8,48,ang=1.57) for x in(-34,0,34)]
    o.n(5);o.b(0,-34,54,34,50,28,OB);o.b(0,-34,60,40,76,5,OBC);o.pir(0,-34,52,32,81,28,SAN,p=1.2);o.cruz(0,-34,52,32,81,28,14,p=1.2);[(o.cav(q*17,56,-14,3,'#ff8a2a')) for q in(-1,0,1)];o.crn(0,104,-34,2.4);[pira(o,s*56,56,14,6) for s in(-1,1)];[espinho(o,s*70,10,80,8,-18,ang=0 if s>0 else np.pi) for s in(-1,1)]
def altarh(o):
    o.n(1).chao(130,130,PD);[o.c(0,0,r,y,5,OB if i%2==0 else OBC,p=3) for i,(r,y) in enumerate(((46,0),(36,5)))];o.esc(0,34,22,3,3,5,OBC);o.b(0,-12,28,22,10,14,OB);o.b(0,-20,32,8,10,50,OB);[o.b(s*15,-10,6,22,10,24,OBC) for s in(-1,1)];o.b(0,-8,22,18,24,2.4,'#8a1f2a');o.cav(0,48,-15,3,'#ff8a2a')
    o.n(2);[pira(o,a*36,c*30,12,5,4) for a in(-1,1) for c in(-1,1)]
    o.n(3);[espinho(o,s*x,-26,h,7,-10,8,ang=0 if s>0 else np.pi) for s in(-1,1) for x,h in((20,72),(32,56),(43,40))];o.b(0,-24,22,5,58,26,OB);o.b(0,-24,14,2,60,20,AZP) if 0 else 0;o.ban('f',0,20,-15.5,1,1) if 0 else 0
    o.n(4);racha(o,[(-56,10),(-50,36),(-30,50),(-8,56)],3);racha(o,[(56,10),(50,36),(30,50),(8,56)],3);[(o.b(s*50,-12,12,12,0,18,OB),o.cav(s*50,18,-10,2.6,'#ff8a2a')) for s in(-1,1)];[o.ban('f',s*27,18,-20,11,26) for s in(-1,1)] if 0 else [(o.b(s*22,44,3,3,0,30,ESP),o.ban('f',s*22,8,45.6,11,20)) for s in(-1,1)]
    o.n(5);o.crn(0,80,-24,3,ab=8,al=16);o.fogo(0,82,-24,8,26);o.bola(0,42,-15,0.1,LAV) if 0 else 0;g=G(100,24,100,12);[chama(g,(np.cos(a)*42,-7,np.sin(a)*42),3,13) for a in np.arange(0,6.2,.785)];o.solto['n5helice']=(g,(0,50,-8),None);[espinho(o,s*58,-40,86,9,-20,ang=0 if s>0 else np.pi) for s in(-1,1)]
def torre(o):
    o.n(1).chao(80,80,PD);o.b(0,0,36,36,0,8,OB);o.b(0,0,26,26,8,42,OB);[o.b(a*12,c*12,5,5,8,42,OBC) for a in(-1,1) for c in(-1,1)];o.b(0,0,34,34,48,6,OBC);[espinho(o,a*16,c*16,20,3.6,5,52,ang=np.arctan2(c,a)) for a in(-1,1) for c in(-1,1)];o.c(0,0,12,54,3,LAV,LUZ);o.fogo(0,56,0,8,20);o.f('f',0,18,13,-3,3,0,16,-1,1,pix(FG),LUZ)
    o.n(2);[o.f(l,LADO[l][0]*13,18,LADO[l][1]*13,-3,3,0,16,-1,1,pix(FG),LUZ) for l in 'tde'];o.cav(0,36,14,2.2,'#ff8a2a');[pira(o,s*22,24,8,4) for s in(-1,1)]
    o.n(3);[espinho(o,a*17,c*17,84,6,-10,ang=np.arctan2(c,a)) for a in(-1,1) for c in(-1,1)];o.fogo(0,56,0,11,32);[o.ban('f',s*10,10,14,1,1) if 0 else None for s in(1,)]
    o.n(4);[(torrei(o,s*30,-8,14,0,28,16),) for s in(-1,1)];[(o.b(s*30,14,3,3,0,26,ESP),o.ban('f',s*30,6,15.6,9,18)) for s in(-1,1)]
    o.n(5);[espinho(o,a*20,c*20,112,5,-14,40 if 0 else 0,ang=np.arctan2(c,a)) for a in(-1,1) for c in(-1,1)];o.bola(0,104,0,9,'#ffc050',LUZ);g=G(80,20,80,10);[g.elip((np.cos(a)*26,0,np.sin(a)*26),(4,4,4),RC,var=0) for a in np.arange(0,6.2,1.05)];[g.b(0) for _ in()];o.solto['n5helice']=(g,(0,98,0),None);racha(o,[(-30,30),(0,34),(30,30)],2.4)
def altar(o):
    SG=pix(('#8a1018','#b01a20','#d83030'));o.n(1).chao(124,124,PD);[o.b(0,0,w,w,y,6,OB if i%2==0 else OBC) for i,(w,y) in enumerate(((78,0),(58,6)))];o.esc(0,29,20,4,3,5,OBC);o.b(0,-4,34,20,12,14,OB);o.b(0,-4,38,24,26,3,OBC);o.b(0,-4,26,14,28,1.6,SG,CRISTAL);[o.b(x,8.4,3,1.4,14+i*3,14-i*3,SG,CRISTAL) for i,x in enumerate((-9,2,10))];o.b(0,-4,2,2,29,14,ACOC,METAL);o.b(0,-4,8,3,40,2.4,OURO,METAL)
    o.n(2);[(o.b(a*30,c*30,9,9,0,26,OBC),o.fogo(a*30,26,c*30,4,13)) for a in(-1,1) for c in(-1,1)]
    o.n(3);o.g.livre((-50,.6,-50),(50,2,50),lambda X,Y,Z:(abs(np.hypot(X,Z)-50)<2.4)&(np.maximum(abs(X),abs(Z))>40),SG,LUZ);[espinho(o,s*30,-34,64,7,-12,ang=0 if s>0 else np.pi) for s in(-1,1)];o.cav(0,54,-32,4,'#ff4a3a');corr(o,(-20,58,-34),(20,58,-34),3)
    o.n(4);[(o.c(s*48,12,8,0,12,OB,r2=10),o.c(s*48,12,8,10.6,2,SG,CRISTAL)) for s in(-1,1)];[(o.b(s*22,50,3,3,0,28,ESP),o.ban('f',s*22,7,51.6,11,18)) for s in(-1,1)];[torrei(o,s*48,-44,14,0,40,18) for s in(-1,1)]
    o.n(5);o.bola(0,66,-4,9,'#ff4a3a',LUZ);[traco(o.g,[(0,46,-34),(s*16,62,-20),(s*16,78,-8),(s*7,86,-4)],3.6,1.2,'#4a2e35') for s in(-1,1)];g=G(80,24,80,12);[g.elip((np.cos(a)*24,0,np.sin(a)*24),(2.4,5,2.4),SG,LUZ) for a in np.arange(0,6.2,.785)];o.solto['n5helice']=(g,(0,62,-4),None);[espinho(o,np.cos(a)*54,np.sin(a)*54,40,6,-10,ang=a) for a in(2.7,.44)]
def portal(o):
    PT=lambda X,Y,Z:np.stack([H(q) for q in('#7a1ad0','#b040ff','#e08aff','#ffd0ff')])[np.clip((np.sin(np.hypot(X,Y-36)*.42+np.arctan2(Y-36,X)*2)*1.3+1.6+acaso(X,Y)*.9).astype(int),0,3)]
    o.n(1).chao(130,120,PD);o.b(0,0,72,34,0,6,OB);o.esc(0,17,30,2,3,6,OBC);[(o.b(s*26,0,14,18,6,44,OB),o.b(s*26,0,16,20,20,5,OBC)) for s in(-1,1)];o.b(0,0,70,20,50,12,OB);o.b(0,0,74,22,60,4,OBC);o.g.livre((-19,6,-2),(19,50,2),lambda X,Y,Z:Y<50,PT,LUZ,var=0);racha(o,[(0,34),(-6,46),(8,58)],3)
    o.n(2);o.cav(0,48,12,3.4,'#e08aff');[pira(o,s*40,24) for s in(-1,1)]
    o.n(3);[espinho(o,s*36,-2,92,8,-20,ang=0 if s>0 else np.pi) for s in(-1,1)];[o.ban('f',s*26,12,10,10,28) for s in(-1,1)]
    o.n(4);[torrei(o,s*52,-26,18,0,48) for s in(-1,1)];corr(o,(-26,58,11),(26,58,11),6);[o.cris(x,z,0,20,('#7a1ad0','#b040ff','#ffd0ff'),s0=x) for x,z in((-50,40),(50,40))]
    o.n(5);o.crn(0,70,0,3.2,ab=9,al=16);o.bola(0,90,0,8,'#d070ff',LUZ);g=G(80,80,16,40);[g.elip((np.cos(a)*32,np.sin(a)*32,0),(3,3,3),'#e08aff',LUZ) for a in np.arange(0,6.2,.785)];o.solto['n5gira']=(g,(0,32,14),None) if 0 else (g,(0,90,0),None);[pira(o,s*24,50,12,6) for s in(-1,1)]
F=dict(sede=sede,garimpo=garimpo,lar=lar,loja=loja,quartel=quartel,arcano=arcano,arsenal=arsenal,colosso=colosso,altarh=altarh,torre=torre,altar=altar,portal=portal)
if __name__=='__main__':roda('demonio',F,sys.argv[1:])
