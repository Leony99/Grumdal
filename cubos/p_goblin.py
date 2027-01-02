# construções dos goblins: sucata remendada, tudo torto, canos, engrenagens, lâmpadas e foguetes
from p_obsidiana import *
SC=[('#8a4a28','#9c5630','#b0663a'),('#6a7278','#7a8288','#8c949a'),('#a87a34','#b98a40','#ca9c50'),('#7a5634','#8a6440','#9a724c'),('#5a7a5a','#6a8a68','#7c9c78')]
def suc(k=13,s=0,cs=None):   # chapas remendadas de várias cores, com rebites e ferrugem
    C=np.stack([np.stack([H(q) for q in c]) for c in(cs or SC)])
    def f(X,Y,Z):
        U=np.floor(X+Z);r=np.floor((Y+s)/k);kk=k*(1+.6*acaso(r,s,2));u=np.floor((U+acaso(r,s)*k)/kk);n=(acaso(u,r,s+5)*len(C)).astype(int);c=C[n,np.clip((acaso(X,Y,Z)*3).astype(int),0,2)];a=(U+acaso(r,s)*k)-u*kk;b=(Y+s)-r*k
        c=np.where(((a<1)|(b<1))[...,None],c*.5,c);c=np.where((((a<3)&(a>=2))&((b<3)&(b>=2))|((a>kk-3)&(a<=kk-2))&((b>k-3)&(b<=k-2)))[...,None],c*1.5,c);return np.where(((acaso(np.floor(U/2),np.floor(Y/3),s)>.93)&(n!=0))[...,None],H('#9a5026'),c)
    return f
SUC=suc();SUA=suc(12,3,[SC[0],SC[1],('#2350a8','#2b62cf','#3f78e0'),('#2350a8','#2b62cf','#3f78e0'),SC[2]]);ENF=met('cobre',8);TB=tab(('#6a4a2c','#7c5834','#8e673e','#a0764a'),5,1);LIXO=man(('#5a5038','#6a5e42','#7a6d4e','#8a7c5a'));BUL=('#ffe04a','#ff6a5a','#6aff8a','#5ac8ff');OL=lambda s=0:np.array(BUL)[s%4]
G_=dict(base=TB,par=SUC,quina=VIGA,marco=VIGA,luz=('#c8f04a','#dcff6a','#f0ffa0'),cx='#3a2a1a')
def tort(o,x,z,w,d,y,h,m,g=6,t=0,modo='+',ax='z'):   # caixa inclinada
    a=np.radians(g);R=max(w,d,h)*.75+4
    def den(X,Y,Z):
        u,v=((X-x) if ax=='z' else (Z-z)),Y-y-h/2;p,q=u*np.cos(a)+v*np.sin(a),-u*np.sin(a)+v*np.cos(a);return (abs(p)<(w if ax=='z' else d)/2)&(abs(q)<h/2)&(abs((Z-z) if ax=='z' else (X-x))<(d if ax=='z' else w)/2)
    o.g.livre((x-R,y-6,z-R),(x+R,y+h+8,z+R),den,m,t,modo,var=0);return o
def cano(o,P,r=2.6,m=None):traco(o.g,P,r,r,m or PAL['cobre'][2],METAL);[o.g.elip(p,(r+1.2,)*3,PAL['cobre'][3],METAL,var=0) for p in P[1:-1]];return o
def lamps(o,a,b,n=7,cai=6):   # varal de lâmpadas
    for i,t in enumerate(np.linspace(0,1,n)):
        p=[a[j]+(b[j]-a[j])*t for j in range(3)];p[1]-=np.sin(t*np.pi)*cai;o.g.elip((p[0],p[1]-2,p[2]),(2,2.4,2),OL(i),LUZ)
        if i<n-1:q=[a[j]+(b[j]-a[j])*(t+1/(n-1)) for j in range(3)];q[1]-=np.sin((t+1/(n-1))*np.pi)*cai;o.g.cap(p,q,.7,.7,'#2a2420',var=0)
    return o
def fog(o,x,z,y=0,k=1.,c='vermelho'):   # foguete
    q=pix(T4(c));o.c(x,z,5*k,y+4*k,20*k,lambda X,Y,Z:np.where((np.floor((Y-y)/(5*k))%2<1)[...,None],q(X,Y,Z),pix(CREME)(X,Y,Z)));o.c(x,z,5*k,y+24*k,10*k,q,r2=.6);[o.b(x+a*6*k,z+b*6*k,(5 if a else 1.6)*k,(5 if b else 1.6)*k,y,11*k,q) for a,b in((1,0),(-1,0),(0,1),(0,-1))];o.c(x,z,3*k,y+1,4*k,ACOE,METAL);o.b(x,z+5*k,4*k,1.4,y+15*k,4*k,'#8ae0ff',LUZ);return o
def engr(r,n,c=(ACOE,ACO,ACOC),e=3):
    g=G(int(r*2+14),int(r*2+14),12,int(r+7));g.livre((-r-5,-r-5,-e),(r+5,r+5,e),lambda X,Y,Z:(lambda q,a:(q<r+3*(np.cos(a*n)>0))&(q>r*.35))(np.hypot(X,Y),np.arctan2(Y,X)),pix(c),METAL,var=0);return g
def barraco(o,x,z,w,d,y,h,g=4,m=None,jan=1,porta=0,s=0):   # andar torto com teto de chapa
    tort(o,x,z,w,d,y,h,m or suc(12,s),g);[tort(o,x+a*(w/2-1),z+d/2,4,4,y,h,VIGA,g) for a in(-1,1)];tort(o,x,z,w+9,d+9,y+h-1,4,SUA,g*1.4)
    if jan:o.jan('f',x+w*.2*(1 if s%2 else -1),y+h*.36,z+d/2,8,9,G_['luz'],cx='#3a2a1a')
    if porta:o.porta('f',x-w*.18,y,z+d/2,11,min(20,h-5),marco=VIGA,arco=0,m=TB)
    return o
def sede(o):
    o.n(1).chao(150,144,LIXO);barraco(o,0,-14,58,44,0,34,2,porta=1,s=1);tort(o,20,-14,16,20,36,14,ENF,-6,METAL);cano(o,[(-20,34,-24),(-20,54,-24),(-34,54,-24),(-34,64,-24)]);o.ban('f',14,1,1,1,1) if 0 else 0;o.caixote(-46,26);o.barril(44,24);lamps(o,(-34,40,14),(34,42,14))
    o.n(2);barraco(o,-46,-16,28,34,0,48,-5,s=4);o.c(48,-20,14,0,34,suc(10,7));o.cu(48,-20,15,34,12,ENF,METAL);cano(o,[(48,46,-20),(48,58,-20),(30,58,-20)])
    o.n(3);barraco(o,-4,-16,46,36,40,28,-4,s=2);barraco(o,-46,-18,22,26,54,20,7,s=5);o.solto['n3gira']=(engr(11,9,(OUROE,OURO,OUROC)),(20,54,6),None);o.ban('f',-18,44,5,11,20)
    o.n(4);barraco(o,4,-18,34,30,74,24,6,s=3);[(o.b(s*60,40,10,10,0,26,suc(8,s+9)),o.b(s*60,40,14,14,26,4,VIGAH),o.c(s*60,40,4,30,8,OL(s+1),LUZ)) for s in(-1,1)];o.pali(-52,50,-20,54,18);o.pali(20,54,52,50,18);cano(o,[(28,20,10),(38,20,14),(38,70,2),(24,78,-8)],3)
    o.n(5);fog(o,2,-18,104,1.35);[o.g.cap((2+s*12,98,-18),(2+s*8,128,-18),1.4,1.4,ACOE,METAL,var=0) for s in(-1,1)];o.solto['n5gira']=(engr(8,7,(ACOE,ACO,ACOC)),(6,64,6),None);barraco(o,48,-20,22,24,50,20,-6,s=8);lamps(o,(-46,78,0),(6,100,2),8);lamps(o,(6,100,2),(52,74,0),8);o.mastro(-46,-18,78,20,16)
def garimpo(o):
    o.n(1).chao(140,130,LIXO);rochedo(o,man(('#6a5a44','#7a6850','#8a775c','#9a876a'),4));o.veio(.92);tort(o,-14,12,5,7,0,32,VIGA,6);tort(o,14,12,5,7,0,30,VIGA,-8);tort(o,0,12,42,8,28,6,VIGAH,4);o.tri(0,4,58);o.carrinho(0,44);o.des('f',0,37,14,["#..#","####",".##."],{'#':('#e04030',0)},2)
    o.n(2);[tort(o,-34+i*5,22,4,4,0,46+i*3,VIGA,8-i*5) for i in range(3)];o.caixote(34,40);o.barril(46,30);o.barril(34,52,0,4.5,11,'vermelho')
    o.n(3);barraco(o,46,0,28,26,0,26,-4,porta=1,s=2);o.c(-44,40,10,0,8,suc(6,4));o.ouro(-44,40,6,9,8)
    o.n(4);o.solto['n4gira']=(engr(13,10,(OUROE,OURO,OUROC)),(-26,54,12),None);[tort(o,-26+s*10,4,4,4,0,60,VIGA,-s*8) for s in(-1,1)];cano(o,[(30,30,-6),(20,52,-10),(-10,60,-12),(-26,54,4)],3);lamps(o,(-16,34,18),(16,36,18),5,3);o.ban('f',46,2,1,1,1) if 0 else 0
    o.n(5);o.rocha(4,-34,28,80,man(('#6a5a44','#7a6850','#8a775c','#9a876a'),4),s0=44);o.veio(.74);[tort(o,4+s*16,-6,5,5,30,52,VIGA,s*10) for s in(-1,1)];barraco(o,4,-22,30,24,76,18,5,s=6);fog(o,60,46,0,.9);o.mastro(4,-22,98,18,14);o.ouro(-20,54,0,9,9)
def lar(o):
    o.n(1).chao(120,116,LIXO);barraco(o,0,-6,48,38,0,28,-3,porta=1,s=3);o.b(-30,24,14,8,0,6,VIGAH);o.barril(34,16);cano(o,[(16,28,-14),(16,40,-14),(24,40,-14)],2.4)
    o.n(2);o.b(-40,-10,22,26,0,20,suc(9,2));tort(o,-40,-10,28,32,19,4,SUA,8);o.g.cap((-20,30,34),(32,32,34),.7,.7,'#2a2420',var=0);[o.b(x,34,7,1.4,20,11,c) for x,c in((-12,'#d84a3a'),(0,'#e8d8a0'),(12,'#4aa060'))];[o.b(x,34,3,3,0,32,VIGA) for x in(-20,32)]
    o.n(3);barraco(o,6,-8,42,34,34,24,6,s=2);[o.b(-26,20-i*2.4,9,3,i*4,2.4,VIGAH) for i in range(9)]
    o.n(4);barraco(o,40,-22,26,26,0,40,-6,s=6);o.c(-44,-36,10,0,40,VIGA,r2=8) if 0 else [tort(o,-44+a*9,-36+c*9,3,3,0,42,VIGA,-a*6) for a in(-1,1) for c in(-1,1)];o.c(-44,-36,13,40,18,suc(7,8));o.c(-44,-36,14,58,8,SUA,r2=2);cano(o,[(-34,46,-30),(-20,46,-26),(-14,50,-20)],2.4);lamps(o,(-16,58,12),(28,60,12),6,4)
    o.n(5);barraco(o,-4,-10,36,30,64,22,-7,s=5);o.ban('f',-6,38,10,12,18);o.solto['n5gira']=(engr(8,7,(ACOE,ACO,ACOC)),(38,30,-8),None);cano(o,[(8,88,-16),(8,106,-16),(-4,106,-16)],3);o.b(-4,-4,16,10,92,2,ACO,METAL);o.c(-4,-4,1.4,90,14,ACOE,METAL);g=G(40,12,40,6);g.caixa((-16,-1,-2.4),(16,1,2.4),'#d84a3a');g.caixa((-2.4,-1,-16),(2.4,1,16),'#e8d8a0');g.caixa((-2,-2,-2),(2,2,2),ACOE,METAL);o.solto['n5helice']=(g,(-4,106,-4),None);o.mato(42,40,6,8)
def loja(o):
    PR=pix(('#2a2438','#342d46','#3f3754'));o.n(1).chao(130,120,LIXO);o.b(0,-16,52,34,0,30,suc(11,5));o.f('f',0,14,1,-20,20,0,14,-3,1,'#140f18',0,'-');[o.b(0,-34+q,62,2,38-q*.24,3,lis(TA,('#3a3450','#463f60'),6)) for q in range(0,48,2)];o.b(0,8,50,9,0,13,TB);[o.b(x,9,6,4,13,h,c,t) for x,h,c,t in((-16,7,'#c8a030',METAL),(-5,10,'#5a3aa0',CRISTAL),(6,6,'#d84a3a',0),(16,9,'#3aa070',CRISTAL))];o.lamp('f',-29,16,2,'#b05aff')
    o.n(2);[tort(o,-46,26,24,16,0,12,TB,3)];[o.b(-52+i*6,26,4,4,12,6+i*2,c,CRISTAL) for i,c in enumerate(('#6aff8a','#b05aff','#ff6a5a'))];o.caixote(40,22);o.caixote(42,20,8,11);o.barril(50,34,0,4.5,11,'vermelho')
    o.n(3);barraco(o,4,-20,44,32,38,24,5,s=7);lamps(o,(-30,40,18),(32,40,18),8,5)
    o.n(4);barraco(o,-46,-18,26,28,0,36,-6,s=2);o.b(46,-14,24,30,0,26,PR);tort(o,46,-14,30,36,26,4,SUA,-7);o.f('f',46,8,1,-6,6,0,10,-1,1,'#b05aff',LUZ);o.des('f',4,64,-2,[".###.","#.#..",".###.","..#.#",".###."],{'#':('#ffe04a',LUZ)},2.4)
    o.n(5);barraco(o,-2,-22,32,26,66,22,-6,s=9);o.b(-2,-8,30,3,92,14,PR);[o.b(-2+s*17,-8,3,4,64,46,VIGA) for s in(-1,1)];o.des('f',-2,94,-6,["..#####..",".#.....#.","#..###..#","#..###..#",".#.....#.","..#####.."],{'#':('#ff5ad0',LUZ)},2);o.ouro(26,40,0,9,9);o.carrinho(-24,46);[o.poste(x,52,24,c) for x,c in((-54,'#b05aff'),(56,'#6aff8a'))];o.mastro(-46,-18,40,24,16)
def quartel(o):
    o.n(1).chao(150,134,LIXO);barraco(o,0,-18,74,40,0,28,2,porta=1,s=4);suporte(o,48,16);o.pali(-62,40,-30,46,16)
    o.n(2);barraco(o,-24,-20,34,32,33,20,-6,s=2);boneco(o,-46,20);boneco(o,-10,40);cano(o,[(28,30,-20),(28,44,-20),(38,44,-20)],2.6)
    o.n(3);barraco(o,18,-20,36,34,33,26,5,s=5);barraco(o,-54,-24,26,28,0,38,-5,s=8);lamps(o,(-40,36,6),(40,36,6),9,5)
    o.n(4);o.solto['n4gira']=(engr(10,8),(2,64,4),None);[o.b(56+a*10,-22+c*10,4,4,0,50,VIGA) for a in(-1,1) for c in(-1,1)];o.b(56,-22,30,30,48,5,SUA);o.pir(56,-22,34,34,74,14,SUA);[o.b(56+a*12,-22+c*12,3,3,52,24,VIGA) for a in(-1,1) for c in(-1,1)];o.pali(62,34,26,54,18);o.ban('f',18,38,-1,12,18)
    o.n(5);barraco(o,-22,-22,30,28,58,22,7,s=3);barraco(o,16,-22,28,26,64,20,-6,s=6);fog(o,-54,-24,42,.9);o.cav(0,36,8,3,'#c8f04a');[(o.b(s*22,58,9,9,0,20,suc(7,3+s)),o.fogo(s*22,20,58,4,13,FV)) for s in(-1,1)];o.mastro(16,-22,88,20,16)
def arcano(o):
    VG=('#3adc5a','#7af08a','#c8ffc0');o.n(1).chao(130,126,LIXO);barraco(o,-14,-16,48,38,0,30,-3,porta=1,s=6);o.c(36,18,13,0,14,ACOE,METAL,r2=15);o.c(36,18,13,12.6,2,pix(VG),LUZ);[o.bola(36+a,17,18+b,2.6,VG[1],LUZ) for a,b in((-5,3),(5,-4),(1,7))];o.fogueira(36,18,7)
    o.n(2);[(o.c(x,z,5,0,12,c,CRISTAL),o.c(x,z,2.4,12,5,'#d8e8e8',CRISTAL),o.c(x,z,3,17,2,VIGA)) for x,z,c in((-46,24,'#6aff8a'),(-36,34,'#ff6ad0'),(-50,38,'#ffb03a'))];cano(o,[(10,24,2),(24,24,8),(34,30,18),(36,20,18)],2.4,PAL['aco'][2])
    o.n(3);o.c(-14,-16,18,33,6,ENF,METAL);o.g.elip((-14,52,-16),(17,17,17),lambda X,Y,Z:np.where((Y<54+np.sin(X*.4))[...,None],pix(VG)(X,Y,Z),H('#bfe8d8')),CRISTAL,var=0);[o.b(-14+a*12.5,-16+c*12.5,3,3,36,32,PAL['cobre'][2],METAL) for a in(-1,1) for c in(-1,1)]
    o.n(4);barraco(o,42,-26,30,30,0,44,5,s=3);o.f('f',42,24,-10,-6,6,0,12,-1,1,pix(VG),LUZ);cano(o,[(0,56,-16),(18,62,-18),(34,56,-20)],3);cano(o,[(-28,60,-20),(-44,60,-24),(-44,2,-24)],3);o.ban('f',-14,8,1,1,1) if 0 else 0;o.g.livre((-60,0,-36),(-30,2,-12),lambda X,Y,Z:np.hypot(X+46,Z+24)<12-3*acaso(np.floor(X/3),np.floor(Z/3)),pix(VG),LUZ,var=0)
    o.n(5);o.c(-14,-16,8,68,10,ENF,METAL,r2=6);o.c(-14,-16,10,78,4,DO,METAL);[o.bola(-14+a,y,-16+b,r,VG[2 if r<4 else 1],LUZ) for a,y,b,r in((0,88,0,5),(6,98,3,4),(-5,106,-2,3.4),(3,114,0,2.6))];o.c(42,-26,10,48,20,SUC);o.c(42,-26,13,68,14,SUA,r2=1);g=G(100,20,100,10);[g.elip((np.cos(a)*30,2*np.sin(a*3),np.sin(a)*30),(3,3,3),VG[1],LUZ) for a in np.arange(0,6.2,1.05)];o.solto['n5helice']=(g,(-14,52,-16),None);o.mastro(42,-26,80,18,14);lamps(o,(-36,34,6),(12,34,6),6,4)
def arsenal(o):
    o.n(1).chao(150,140,LIXO);barraco(o,-22,-22,62,42,0,34,2,s=9);o.f('f',-28,0,-1,-13,13,0,26,-10,4,'#17110c',0,'-');o.caixote(20,8);o.g.livre((26,0,20),(62,6,56),lambda X,Y,Z:Y<5*acaso(np.floor(X/4),np.floor(Z/4))*(1-np.hypot(X-44,Z-38)/20),SUC,METAL,var=0)
    o.n(2)   # motor de hélice em teste na bancada
    [o.b(44+s*11,38,5,24,0,10,VIGA) for s in(-1,1)];o.b(44,38,32,28,10,3,TB);o.g.cap((44,22,28),(44,22,46),8.4,7,SUA,METAL,var=0);[o.g.cap((44+np.cos(a)*6,22+np.sin(a)*6,38),(44+np.cos(a)*13,22+np.sin(a)*13,38),2.8,2.8,pix((ACOE,ACO,ACOC)),METAL,var=0) for a in np.arange(.5,6.5,1.256)];o.g.cap((44,22,46),(44,22,52),2.4,2.4,ACOC,METAL,var=0);cano(o,[(38,22,28),(34,22,20),(34,36,20)],2)
    g=G(56,56,12,28);[g.livre((-22,-22,-2),(22,22,2),lambda X,Y,Z,a=a:(lambda u,v:(abs(v)<2.6+abs(u)*.05)&(abs(u)<20)&(abs(Z-v*.35)<1.1))(X*np.cos(a)+Y*np.sin(a),Y*np.cos(a)-X*np.sin(a)),lambda X,Y,Z:np.where((np.hypot(X,Y)>15)[...,None],H('#d84a3a'),TB(X,Y,Z)),var=0) for a in(0,np.pi/2)];g.elip((0,0,1),(4,4,4),OURO,METAL,var=0);o.solto['n2gira']=(g,(44,22,53),None);o.barril(62,54,0,4.5,10,'vermelho')
    o.n(3);o.solto['n3gira']=(engr(14,11,(OUROE,OURO,OUROC)),(-24,48,2),None);barraco(o,-26,-24,44,34,38,24,-5,s=1);cano(o,[(6,30,-10),(16,30,-6),(16,60,-14),(-4,66,-20)],3)
    o.n(4);barraco(o,42,-32,32,32,0,46,5,s=5);[fog(o,x,z,0,k) for x,z,k in((-58,26,1),(-46,36,.8))];o.ban('f',42,20,-15,12,20);lamps(o,(-50,38,6),(10,40,6),8,5)
    o.n(5);barraco(o,-22,-24,32,28,67,20,6,s=7);o.b(20,-38,6,6,0,104,VIGA);tort(o,34,-28,66,6,100,6,VIGAH,5);[o.b(56,q,1.6,1.6,64,42,'#2a2420') for q in(-24,)];o.c(56,-24,8,52,12,ENF,METAL);cano(o,[(-34,88,-30),(-34,106,-30),(-44,106,-30)],3.4);o.fogo(-44,106,-30,4,14,FV);o.solto['n5gira']=(engr(9,8),(2,52,-2),None)
def colosso(o):
    BR=pix((ACOE,ACO,ACO,ACOC));o.n(1).chao(156,146,LIXO);o.b(0,-34,100,40,0,48,suc(14,6));tort(o,0,-34,112,50,47,5,SUA,2);o.f('f',0,0,-14,-26,26,0,40,-30,4,'#140f0a',0,'-');[tort(o,s*29,-13,5,6,0,44,VIGA,s*3) for s in(-1,1)];o.b(0,-13,66,6,40,5,VIGAH);[o.b(q*16,16,5,50,-.5,2.4,TB) for q in(-1,1)];lamps(o,(-30,38,-8),(30,38,-8),7,5)
    o.n(2)   # bancada com o motor da broca
    [tort(o,s*12,10,7,34,0,13,VIGA,s*2) for s in(-1,1)];o.b(0,10,34,36,12,3,TB);o.b(0,8,24,24,15,6,met('ferro',8),METAL);o.c(0,8,11,20,11,ENF,METAL);o.cu(0,8,11,31,6,SUA,METAL);[o.b(x,20.6,4,2,24,4,'#ffe04a',LUZ) for x in(-5,5)];cano(o,[(-10,24,2),(-18,24,2),(-18,46,0),(-12,52,0)],2.4);cano(o,[(10,26,2),(17,26,0),(17,40,-4)],2.2);o.b(17,-4,7,7,40,3,OURO,METAL)
    o.n(3);g=G(40,40,60,20);g.livre((-15,-15,-4),(15,15,32),lambda X,Y,Z:(np.hypot(X,Y)<13.5*(1-(Z+2)/34)+.6)&(Z>-3),lambda X,Y,Z:np.where((np.sin(np.arctan2(Y,X)*2+Z*.55)>.2)[...,None],pix((ACO,ACOC))(X,Y,Z),pix((OUROE,OURO))(X,Y,Z)),METAL,var=0);o.solto['n3gira']=(g,(0,22,34),None);o.g.cap((0,22,20),(0,22,33),9,13.5,met('ferro',7),METAL,var=0);[tort(o,s*13,31,5,5,0,20,VIGA,-s*4) for s in(-1,1)];barraco(o,-56,-20,26,34,0,40,-4,s=4)
    o.n(4);barraco(o,56,-26,28,34,0,56,5,s=8);o.barril(-50,24,0,5,12,'vermelho');o.barril(-38,30,0,5,12,'vermelho');[fog(o,52,30,0,1)];o.ban('f',56,26,-8,13,24);o.solto['n4gira2']=(engr(15,11,(OUROE,OURO,OUROC)),(-32,58,-12),None)
    o.n(5);barraco(o,4,-36,56,34,52,26,-4,s=2);barraco(o,10,-36,34,26,82,20,6,s=5);cano(o,[(-20,78,-40),(-20,104,-40),(-34,104,-40)],4);o.fogo(-34,104,-40,5,16);o.c(56,-26,9,60,22,ENF,METAL);o.c(56,-26,11,82,5,DO,METAL);o.fogo(56,87,-26,5,16);o.des('f',-4,58,-16,["#...#","##.##","#.#.#","#...#"],{'#':('#ffe04a',LUZ)},3) if 0 else o.cav(-6,56,-14,4,'#c8f04a');o.mastro(10,-36,104,22,18)
def altarh(o):
    CT=lis('vermelho',('#a82028','#c03038'),6);o.n(1).chao(140,120,LIXO);o.b(0,-8,92,52,0,10,TB);o.b(0,-8,96,56,9,3,VIGAH);[o.b(q*18,21,5,3,3,5,OL(q+2),LUZ) for q in(-2,-1,0,1,2)];o.esc(-34,20,16,3,4,5,VIGAH);[o.b(s*44,-30,5,5,12,46,VIGA) for s in(-1,1)];o.b(0,-32,86,3,14,40,CT);o.b(0,-6,3,3,12,16,ACOE,METAL);o.g.elip((0,30,-6),(3,3.4,3),'#2a2a30',METAL)
    o.n(2);o.b(0,-30,96,8,56,8,SUC);lamps(o,(-46,56,-24),(46,56,-24),11,3);[(o.b(s*38,-14,14,12,12,20,'#2a2630'),o.f('f',s*38,16,-8,-5,5,0,12,-1,1,'#55505e'),o.f('f',s*38,19,-8,-2,2,0,4,-1,1.8,'#c8c0d0')) for s in(-1,1)]
    o.n(3);g=G(60,60,12,30);g.livre((-22,-22,-2),(22,22,2),lambda X,Y,Z:(lambda r,a:r<10+10*(np.abs(((a/(2*np.pi/5)+.25)%1)-.5)*2)**1.3)(np.hypot(X,Y),np.arctan2(Y,X)),pix(('#ffd23a','#ffe06a','#fff0a0')),LUZ,var=0);o.solto['n3']=(g,(0,80,-28),None);del o.solto['n3'];o.solto['n3estrela']=(g,(0,80,-28),None);[(o.b(s*52,8,5,5,0,50,VIGA),o.g.cap((s*52,52,8),(s*44,46,16),5,6.4,'#3a3640',METAL,var=0),o.g.cap((s*44,46,16),(s*43,45,17),5.6,5.6,'#fff0b0',LUZ,var=0)) for s in(-1,1)]
    o.n(4);barraco(o,-56,-34,26,26,0,40,-5,s=4);barraco(o,56,-34,26,26,0,40,5,s=7);[o.b(x,z,9,7,0,8,VIGAH) for x,z in((-18,46),(0,50),(18,46))];o.ban('f',-24,16,-30,12,26);o.ban('f',24,16,-30,12,26);o.b(0,24,20,26,9,2.6,'#c03038') if 0 else 0
    o.n(5);[o.b(s*46,-30,8,8,64,30,suc(7,5)) for s in(-1,1)];tort(o,0,-30,104,8,92,9,SUA,3);[fog(o,s*58,30,0,1.1) for s in(-1,1)];lamps(o,(-46,96,-24),(46,98,-24),11,-4);[o.b(q*7,-24,4,1.6,58.5,4,OL(q+3),LUZ) for q in range(-5,6)];[o.fogo(s*46,94,-30,4,14) for s in(-1,1)];o.c(0,-6,9,12,4,DO,METAL);o.mastro(-56,-34,44,24,14)
def torre(o):
    o.n(1).chao(80,80,LIXO);[tort(o,a*13,c*13,5,5,0,48,VIGA,-a*4) for a in(-1,1) for c in(-1,1)];tort(o,0,0,34,34,20,4,VIGAH,3);barraco(o,0,0,30,30,40,14,-4,jan=0,s=2);fog(o,0,0,56,.8)
    o.n(2);o.b(0,0,28,28,0,20,suc(9,4));o.porta('f',0,0,14,11,16,marco=VIGA,arco=0,m=TB);[fog(o,s*9,6,56,.62) for s in(-1,1)]
    o.n(3);[(tort(o,s*24,0,14,20,34,14,SUA,s*8),fog(o,s*25,0,49,.7)) for s in(-1,1)];o.solto['n3gira']=(engr(8,7,(OUROE,OURO,OUROC)),(0,32,18),None);cano(o,[(12,12,14),(22,12,16),(22,30,12)],2.4)
    o.n(4);barraco(o,0,-24,26,20,0,64,4,s=6,jan=0);fog(o,0,-24,70,1);[fog(o,s*9,-8,56,.62) for s in(-1,1)];lamps(o,(-16,56,16),(16,56,16),5,3);o.ban('f',0,38,16,1,1) if 0 else 0
    o.n(5);[o.b(a*20,c*20-4,3,3,54,46,VIGA) for a in(-1,1) for c in(-1,1)];tort(o,0,-4,50,50,99,5,SUA,-4);fog(o,0,-4,106,1.2);[(o.b(s*30,26,3,3,0,28,VIGA),o.ban('f',s*30,8,27.6,10,18)) for s in(-1,1)];[fog(o,s*32,-20,0,.9) for s in(-1,1)]
def sucata(o):
    def pilha(x,z,r,h,s):o.g.livre((x-r,0,z-r),(x+r,h+4,z+r),lambda X,Y,Z:Y<h*(1-np.hypot(X-x,Z-z)/r)**.8*(.6+.7*acaso(np.floor(X/5)+s,np.floor(Z/5),np.floor(Y/6))),suc(6,s),METAL,var=0)
    o.n(1).chao(140,130,LIXO);pilha(-6,-14,34,32,1);o.barril(34,20,0,5,12);o.barril(28,34,0,5,12,'vermelho');[o.g.elip((x,3.5,z),(7,3.4,7),'#2a2622',var=.05) for x,z in((-40,30),(-26,42))];o.g.elip((-40,9,30),(7,3,7),'#322d28',var=.05)
    o.n(2);pilha(38,-22,26,26,5);o.b(-46,-8,20,16,0,12,suc(8,2),METAL);[o.f(l,-46+LADO[l][0]*10,0,-8+q,-4,4,0,8,0,2,'#2a2622') for l in'de' for q in(-5,5)]
    o.n(3)   # guindaste de ímã
    o.b(46,18,18,18,0,12,suc(7,3));o.b(46,18,8,8,12,58,VIGA);o.g.cap((46,64,18),(2,84,2),3,2.4,VIGA,var=0);o.b(2,2,1.6,1.6,56,28,'#2a2420');o.g.livre((-9,42,-7),(13,57,11),lambda X,Y,Z:(abs(Z-2)<4)&(((np.hypot(X-2,Y-51)<10)&(np.hypot(X-2,Y-51)>4.4)&(Y>48))|((abs(abs(X-2)-7)<2.8)&(Y<=49))),lambda X,Y,Z:np.where((Y<46)[...,None],H(ACOC),H('#d8342c')),METAL,var=.04);[o.b(2+a,2+b,4,4,37+c,4,ACO,METAL) for a,b,c in((-6,0,0),(7,1,-3),(-3,2,-5))]
    o.n(4);barraco(o,-44,-40,32,28,0,30,-4,porta=1,s=6);o.ban('f',-36,8,1,1,1) if 0 else 0;o.pali(-62,54,-20,60,16);[tort(o,x,60,5,5,0,30,VIGA,g) for x,g in((-14,4),(16,-5))];tort(o,1,60,44,6,28,9,SUA,3);lamps(o,(-14,28,63),(16,28,63),5,2)
    o.n(5);pilha(-4,-22,40,58,8);o.solto['n5gira']=(engr(14,10,(OUROE,OURO,OUROC)),(-14,40,14),None);barraco(o,-44,-40,24,22,34,18,6,s=3);fog(o,30,-26,20,1);o.ouro(10,38,0,9,9);o.mastro(-4,-22,56,30,18);o.crn(1,38,62,1.4)
def minado(o):
    def mina(x,z,c='#ff4a3a',r=6):o.g.elip((x,2.4,z),(r,3.6,r),'#3a3e46',METAL,var=.06);o.c(x,z,2,5,2.4,c,LUZ);[o.g.cap((x+np.cos(a)*r*.7,3,z+np.sin(a)*r*.7),(x+np.cos(a)*(r+2.4),4.4,z+np.sin(a)*(r+2.4)),1,.8,ACO,METAL,var=0) for a in np.arange(0,6.2,1.05)]
    def placa(x,z):o.b(x,z,3,3,0,20,VIGA);tort(o,x,z+2,17,2,15,12,TB,4);o.des('f',x,17,z+3.4,["#.#",".#.","#.#"],{'#':('#c02a20',0)},2.4)
    o.n(1).chao(130,120,man(('#8a7044','#9a7e4e','#aa8c5a','#ba9a68')));[mina(x,z) for x,z in((-30,-20),(20,-8),(-6,24))];placa(38,34)
    o.n(2);[mina(x,z) for x,z in((-44,18),(42,-30))];o.cerca(-60,52,-10,52,12);placa(-46,44);[o.g.livre((x-9,0,z-9),(x+9,4,z+9),lambda X,Y,Z,x=x,z=z:(abs(np.hypot(X-x,Z-z)-7)<2.4)&(Y<3),man(('#4a3a24','#58462e','#665238')),var=0) for x,z in((2,-34),)]
    o.n(3);barraco(o,-40,-44,30,24,0,28,4,porta=1,s=3);[o.barril(x,z,0,5,12,'vermelho') for x,z in((-16,-46),(-6,-50))];[mina(x,z,'#ffb03a',7) for x,z in((30,16),)];o.barril(16,46,0,5,12,'vermelho')
    o.n(4);[tort(o,44+a*9,-40+c*9,3,3,0,46,VIGA,-a*5) for a in(-1,1) for c in(-1,1)];barraco(o,44,-40,26,26,44,14,-4,jan=0,s=5);o.g.cap((44,52,-28),(44,49,-20),5,6,'#3a3640',METAL,var=0);o.b(44,-19,9,1.4,45,8,'#fff0b0',LUZ);o.cerca(10,52,60,52,12);o.cerca(62,-20,62,50,12);lamps(o,(-26,30,-32),(32,48,-32),8,8);o.ban('f',-34,8,1,1,1) if 0 else 0
    o.n(5)   # a grande bomba
    o.g.elip((-2,20,2),(17,17,17),lambda X,Y,Z:np.where((abs(Y-20)<3)[...,None],AZP(X,Y,Z),pix(('#2a2e36','#343942','#404650'))(X,Y,Z)),METAL,var=0);o.c(-2,2,5,35,5,ACO,METAL);traco(o.g,[(-2,40,2),(2,48,2),(10,50,4)],1.4,1.2,'#c9ad74');o.fogo(11,48,4,3,10);o.cav(-2,16,19,2.6,'#ff5a3a');[tort(o,-2+s*16,2,5,30,0,10,VIGAH,s*20) for s in(-1,1)];[(o.b(x,56,3,3,0,28,VIGA),o.ban('f',x,8,57.6,11,18)) for x in(-22,20)];fog(o,60,34,0,1) if 0 else 0;o.mastro(44,-40,62,22,16)
F=dict(sede=sede,garimpo=garimpo,lar=lar,loja=loja,quartel=quartel,arcano=arcano,arsenal=arsenal,colosso=colosso,altarh=altarh,torre=torre,sucata=sucata,minado=minado)
if __name__=='__main__':roda('goblin',F,sys.argv[1:])
