# construções dos humanos: pedra clara, madeira, reboco e telha azul
from obra import *
H_=dict(base=PEDRA,par=REB,viga=VIGAH,quina=VIGA)
HP=dict(base=PEDRA,par=PEDRA,quina=CLARA)
CALC=piso()
def telhado(o,x,z,w,d,y,h,ax='x'):o.duas(x,z,w+10,d+10,y,h,TELHA,REB,ax);o.beiral(x,z,w+10,d+10,y,h,ax);return o
def chamine(o,x,z,y,h):o.b(x,z,10,10,y,h,PEDRA);o.b(x,z,13,13,y+h-3,4,CLARA);o.b(x,z,6,6,y+h,2,'#1a1614');return o
def sede(o):
    o.n(1).chao(150,140,CALC);o.casa(0,-6,64,52,0,36,H_);o.esc(0,21,26);o.ban('f',-22,8,21,12,22);o.ban('f',22,8,21,12,22)
    o.n(1,2);telhado(o,0,-6,64,52,36,32);chamine(o,20,-18,40,34);o.jan('f',0,42,24,10,10)
    o.n(2).torre(-46,-24,28,0,62);o.ban('f',-46,26,-9,12,26);o.b(46,-14,28,38,0,24,PEDRA);o.ame(46,-14,30,40,24,CLARA);o.jan('f',46,8,5,10,11);o.barril(38,12);o.barril(48,14)
    o.n(3).b(0,-6,68,56,34,5,CLARA);o.b(0,-6,60,48,38,34,PEDRA);[o.b(a*28,-6+c*22,9,9,38,34,CLARA) for a in(-1,1) for c in(-1,1)];o.b(0,-6,68,56,70,6,CLARA);o.ame(0,-6,68,56,76)
    [o.jan('f',p,46,18,12,16,arco=1) for p in(-16,16)];o.ban('f',0,42,18,16,28);[o.jan(l,s*30,46,-6,12,16,arco=1) for l,s in(('d',1),('e',-1))];o.torre(48,-26,26,24,60)
    o.n(3,4).b(0,-6,40,32,76,14,PEDRA);o.pir(0,-6,46,38,90,34,TELHA);o.b(0,-6,3,3,122,8,OURO,METAL)
    o.n(4);[o.torre(s*58,48,24,0,46) for s in(-1,1)];[o.b(s*34,50,28,10,0,24,PEDRA) for s in(-1,1)];[o.ame(s*34,50,28,10,24,CLARA,6,6) for s in(-1,1)];o.b(0,50,40,14,0,36,PEDRA);o.b(0,50,44,18,34,5,CLARA);o.ame(0,50,44,18,39,CLARA,6,6)
    o.f('f',0,0,57,-11,11,0,26,-20,4,'#1a120c',0,'-');[o.b(a,50,2,2,8,20,ACOE,METAL) for a in(-8,-4,0,4,8)];o.ban('f',-16,8,57,9,20);o.ban('f',16,8,57,9,20);[o.toc('f',s*24,14,55) for s in(-1,1)]
    [o.b(s*62,12,8,54,0,20,PEDRA) for s in(-1,1)];[o.ame(s*62,12,8,54,20,CLARA,6,6) for s in(-1,1)]
    o.n(5).torre(0,-6,36,72,44,PEDRA,CLARA,TELHA,48);o.ban('f',0,86,12,14,26);[o.redonda(a*27,-6+c*21,7,72,26,CLARA,TELHA,22) for a in(-1,1) for c in(-1,1)];[o.mastro(s*58,48,86,18,16) for s in(-1,1)];o.b(0,59,44,1.4,30,3,OURO,METAL);[o.b(s*20,64,8,8,0,8,CLARA) for s in(-1,1)];[o.fogo(s*20,8,64,4,11) for s in(-1,1)]
def rochedo(o,m,w=62,h=46,z=-22,s0=0):   # morro com boca de mina, comum às minas
    o.rocha(0,z,w*.62,h,m,s0=s0);o.rocha(-w*.42,z+4,w*.34,h*.66,m,s0=s0+7);o.rocha(w*.44,z+6,w*.32,h*.55,m,s0=s0+13);o.b(0,z+w*.42,26,46,0,28,'#0d0b0a',0,'-');return o
def garimpo(o):
    o.n(1).chao(130,130,TERRA);rochedo(o,ROCHA);o.veio(.93);o.b(0,-4,22,4,0,24,'#0d0b0a');[o.b(s*13,12,6,8,0,28,VIGA) for s in(-1,1)];o.b(0,12,38,9,27,6,VIGAH);[o.b(s*12,0,5,5,0,26,VIGA) for s in(-1,1)];o.tri(0,2,58);o.lamp('f',-13,14,16);o.carrinho(0,40)
    o.n(2);[o.rocha(x,z,r,r,ROCHA,s0=x) for x,z,r in((-44,18,12),(44,14,11))];o.veio(.8);o.caixote(-30,40);o.caixote(-28,52,9);o.barril(28,34);o.ouro(32,48,0,8,8);o.lamp('f',13,14,16);o.ban('f',0,33,16,14,16)
    o.n(3);[o.b(40+a*13,38+c*13,5,5,0,30,VIGA) for a in(-1,1) for c in(-1,1)];o.duas(40,38,42,38,30,18,TELHA,TAB,'z');o.beiral(40,38,42,38,30,18,'z');o.ouro(40,38,0,14,14);o.saco(26,56,0,5);o.saco(34,60,0,4)
    o.n(4);[o.g.cap((-44+a*12,0,-8+c*12),(-44+a*4,62,-8+c*4),2.6,2.2,VIGA,var=0) for a in(-1,1) for c in(-1,1)];o.b(-44,-8,20,20,58,4,TAB);[o.b(-44,-8,28-q*4,3,y,3,VIGAH) for q,y in((0,20),(1,40))];o.pir(-44,-8,26,26,66,16,TELHA);[o.b(-44+a*9,-8+c*9,3,3,60,8,VIGA) for a in(-1,1) for c in(-1,1)];g=G(40,40,16,20);disco(g,(0,0,0),12,2,('madeira',)) if 0 else g.livre((-13,-13,-2),(13,13,2),lambda X,Y,Z:((np.hypot(X,Y)<12)&(np.hypot(X,Y)>9))|((np.hypot(X,Y)<10)&((abs(X)<1.4)|(abs(Y)<1.4))),TAB,var=0);o.solto['n4gira']=(g,(-44,48,6),None);o.b(-44,8,2,2,4,42,'#c9ad74')
    o.n(5);o.rocha(6,-30,26,70,ROCHA,s0=40);o.veio(.72);[o.g.cap((x,y,z),(x*1.25,y+16,z+6),4.5,2,pix((OURO,OUROC,OURO,OUROE)),METAL,var=0) for x,y,z in((-10,48,-16),(14,54,-14),(4,66,-24),(22,40,-8))];[o.poste(s*22,58) for s in(-1,1)];o.mastro(-44,-8,80,20,18);o.ouro(-40,36,0,13,16);o.ban('f',-24,6,20,10,20)
def lar(o):
    o.n(1).chao(140,130,TERRA);o.casa(-24,-18,46,38,0,26,H_,nj=1);telhado(o,-24,-18,46,38,26,28);chamine(o,-10,-30,30,30);o.cerca(8,8,58,8);o.cerca(58,8,58,56);o.cerca(8,56,58,56)
    for i in range(3):o.b(33,18+i*13,42,7,0,2,TERRA);[(o.b(x,18+i*13,2,2,2,7,pal(('#7a9a34','#90b040','#b0c050','#d0c860'))),o.b(x,18+i*13,3,3,8,4,'#e8c050')) for x in range(14,54,5)]
    o.n(2);[o.bola(x,8,z,(9,8,8),PALHA) for x,z in((-46,26),(-32,34))];o.poco=o.c(-6,30,9,0,10,CLARA,oco=3);o.c(-6,30,6,6,1.5,'#3a7ac0');[o.b(-6+s*8,30,3,3,8,18,VIGA) for s in(-1,1)];o.duas(-6,30,26,16,25,9,TELHA,TAB);o.barril(4,-2)
    o.n(3);o.b(34,-30,46,38,0,30,tab(('#8a2f24','#9c3a2c','#ab4534','#b8523e'),6,1));[o.b(34+a*22,-30+c*18,5,5,0,30,'#ece2cc') for a in(-1,1) for c in(-1,1)];o.duas(34,-30,56,46,30,26,TELHA,tab(('#8a2f24','#9c3a2c','#ab4534','#b8523e'),6,1),'z');o.beiral(34,-30,56,46,30,26,'z',m=lambda X,Y,Z:np.broadcast_to(H('#ece2cc'),X.shape+(3,)).copy());o.porta('f',34,0,-11,20,22,marco='#ece2cc',arco=0,fer=0);o.f('f',34,36,-7,-5,5,0,9,-2,1,'#2a1a10')
    o.n(4);o.c(-58,-24,13,0,58,CLARA);[o.c(-58,-24,14,y,3,VIGAH) for y in(14,34,54)];o.c(-58,-24,16,58,24,TELHA,r2=1);o.jan('f',-58,30,-11,8,10);[o.saco(x,z,0,5) for x,z in((-52,4),(-42,8),(-47,14))];[o.arv(x,z,44,14) for x,z in((62,-6),)];o.bola(-50,24,36,(8,7,7),PALHA)
    o.n(5);o.c(-24,-52,15,0,52,PEDRA,r2=11);o.c(-24,-52,14,52,14,TELHA,r2=2);o.ban('f',-46,0,20,1,1) if 0 else 0;g=G(110,110,12,55)
    for a in range(4):
        d=a*np.pi/2+.4;u=np.array((np.cos(d),np.sin(d)));v=np.array((-u[1],u[0]));g.livre((-52,-52,-2),(52,52,2),lambda X,Y,Z,u=u,v=v:(lambda p,q:((p>0)&(p<50)&(abs(q)<1.6)&(abs(Z)<2))|((p>12)&(p<50)&(q>0)&(q<11)&(abs(Z)<1)))(X*u[0]+Y*u[1],X*v[0]+Y*v[1]),lambda X,Y,Z,u=u,v=v:np.where(((abs(X*v[0]+Y*v[1])<1.6)|(np.floor((X*u[0]+Y*u[1]))%9<1))[...,None],H('#5a3820'),pix(CREME)(X,Y,Z)),var=0)
    g.elip((0,0,2),(4,4,3),OURO,METAL);o.b(-24,-40,4,12,70,4,VIGAH);o.solto['n5gira']=(g,(-24,72,-33),None);o.b(-24,-46,22,22,62,8,CLARA);o.pir(-24,-46,26,26,70,20,TELHA);o.mastro(34,-30,54,16,14);[o.mato(x,z,5,5,flor='#ff7a9a') for x,z in((-52,52),(-14,52),(-4,14))]
def banca(o,x,z,w,d,h,pano=TOLDO,bal=TAB):   # barraca com toldo
    [o.b(x+a*(w/2-2),z+c*(d/2-2),4,4,0,h-(5 if c>0 else 0),VIGA) for a in(-1,1) for c in(-1,1)];[o.b(x,z-d/2+q,w+6,2,h+6-q*.4,3,pano) for q in range(-2,int(d)+5,2)];[o.f('f',x,h-7,z+d/2+4,a,a+4,0,5+(k%2)*2,0,1.5,pano) for k,a in enumerate(range(-int(w/2)-3,int(w/2)+2,4))];o.b(x,z+d/2-6,w-6,9,0,11,bal);o.b(x,z+d/2-6,w-2,12,11,2,VIGAH);return o
def frutas(o,x,z,y,cs,n=4,k=3.6):[o.bola(x+(i%n-(n-1)/2)*k*1.7,y+k*.5,z+(i//n)*k*1.5,k*.75,pix((c,c))) for i,c in enumerate(cs)]
def loja(o):
    o.n(1).chao(140,120,CALC);banca(o,0,-4,60,34,34);frutas(o,-18,6,13,['#d83a2c']*3+['#e8a030']*3,3);frutas(o,2,6,13,['#6ab040']*3+['#8ac850']*3,3);frutas(o,20,6,13,['#e8c84a']*3+['#c86a2c']*3,3);o.caixote(-36,20);o.saco(36,18,0,5)
    o.n(2);banca(o,-48,24,32,28,28,lis('#c8402c',CREME,5));[o.b(-56+i*8,33,5,5,11,8+i%2*3,c,METAL if i==1 else 0) for i,c in enumerate(('#4a8ac0',OURO,'#a05ab0'))];o.barril(-26,30);o.poste(30,40);o.caixote(44,30);o.caixote(44,30,8,11)
    o.n(3);o.casa(0,-38,66,34,0,34,H_,porta=0);telhado(o,0,-38,66,34,34,26);o.jan('f',-18,40,-16,1,1) if 0 else 0;o.ban('f',0,40,-18,14,18)
    o.n(4);banca(o,48,-2,30,40,30,lis('#e0a02c',CREME,5));[o.b(40+i*7,12,5,3,11,10,c) for i,c in enumerate(('#c8402c','#3a7ac0','#5aa04a'))];o.b(0,52,24,14,0,3,CLARA);o.c(0,52,8,3,8,CLARA,oco=2);o.c(0,52,6,7,2,'#4a9ae0');o.b(0,52,4,4,3,16,CLARA);o.bola(0,20,52,3,'#bfe4ff',CRISTAL);[o.cerca(s*64,30,s*64,56) for s in(-1,1)] if 0 else 0
    o.n(5);o.torre(-46,-38,26,0,60);o.b(46,-40,26,30,0,46,REB);o.b(46,-40,29,33,42,4,VIGAH);[o.b(46+a*12,-40+c*14,5,5,0,44,VIGA) for a in(-1,1) for c in(-1,1)];o.jan('f',46,22,-25,12,14);o.pir(46,-40,36,40,46,26,TELHA);o.ban('f',-46,24,-24,12,24);o.ouro(20,30,0,9,9);[o.b(q,-20,1.5,1.5,30+abs(q)*.1,3,c,LUZ) for q,c in zip(range(-60,64,8),('#ffd860','#ff8a5a','#8ad8ff')*6)]
def alvo(o,x,z,h=26):
    o.b(x-6,z,3,3,0,h-8,VIGA);o.b(x+6,z,3,3,0,h-8,VIGA);o.g.livre((x-9,h-20,z+1),(x+9,h,z+5),lambda X,Y,Z:np.hypot(X-x,Y-h+9)<9,lambda X,Y,Z:np.where((np.floor(np.hypot(X-x,Y-h+9)/3)%2<1)[...,None],H('#d8402c'),H('#efe6d0')),var=.04);return o
def boneco(o,x,z):o.b(x,z,3,3,0,26,VIGA);o.b(x,z,18,3,17,3,VIGAH);o.b(x,z,9,7,10,12,PALHA);o.b(x,z,7,7,23,7,pix(('#c9ad74','#d6bc86')));return o
def pecas(o,x,z,v='#7a5230',k=1.):   # oficina: roda em obra, toras, tábuas e ferragens
    g=o.g;g.livre((x-17*k,0,z+6),(x+9*k,28*k,z+10),lambda X,Y,Z:(lambda r,a:((r>9*k)&(r<13*k))|((r<10*k)&(abs(np.sin(a*3))*r<1.5)))(np.hypot(X-x+4*k,Y-13*k),np.arctan2(Y-13*k,X-x+4*k)),VIGAH,var=0);g.elip((x-4*k,13*k,z+8),(3.4*k,3.4*k,3),ACO,METAL);[g.cap((x-4*k+np.cos(a)*11*k,13*k+np.sin(a)*11*k,z+6),(x-4*k+np.cos(a)*11*k,13*k+np.sin(a)*11*k,z+10.4),1,1,ACOC,METAL,var=0) for a in np.arange(.5,6.5,1.047)]
    [g.cap((x+13*k+a*7,3.4+b*6,z-16),(x+13*k+a*7,3.4+b*6,z+14),3.4,3.4,v) for a,b in((0,0),(1,0),(.5,1))];[g.cap((x+13*k+a*7,3.4+b*6,z+14),(x+13*k+a*7,3.4+b*6,z+14.6),2.6,2.6,'#d0a468',var=.08) for a,b in((0,0),(1,0),(.5,1))]
    [o.b(x-8*k+s*9,z-8,4,12,0,10,VIGA) for s in(-1,1)];o.b(x-8*k,z-8,26,14,10,3,TAB);o.b(x-14*k,z-8,8,4,13,4,ACO,METAL);g.cap((x-14*k,15,z-6),(x-2*k,15,z-5),1.1,1.1,'#8a5a30');[o.b(x-2*k+i*4,z-11,2.4,2.4,13,2.4,OURO if i%2 else ACOC,METAL) for i in range(3)];return o
def suporte(o,x,z,n=4):o.b(x,z,n*6+4,3,14,3,VIGAH);[o.b(x+s*(n*3+1),z,3,5,0,17,VIGA) for s in(-1,1)];[(o.b(x-n*3+3+i*6,z+2,1.6,1.6,2,24,'#7a5230'),o.b(x-n*3+3+i*6,z+2,3,1.6,24,6,ACOC,METAL)) for i in range(n)];return o
def quartel(o):
    o.n(1).chao(150,130,TERRA);o.casa(-14,-18,72,44,0,32,H_);telhado(o,-14,-18,72,44,32,30);o.ban('f',-38,6,4,12,22);o.ban('f',10,6,4,12,22);suporte(o,44,8);alvo(o,-52,34)
    o.n(2);boneco(o,-26,40);boneco(o,-4,44);o.cerca(-66,56,20,56);[o.toc('f',s*13-14,16,5) for s in(-1,1)];o.caixote(30,24);o.caixote(33,37,9)
    o.n(3);o.torre(46,-24,32,0,56);o.ban('f',46,24,-7,14,26)
    o.n(4);o.b(-58,-20,24,44,0,24,PEDRA);o.ame(-58,-20,26,46,24,CLARA,6,6);o.b(18,52,60,8,0,16,PEDRA) if 0 else 0;alvo(o,-56,44) if 0 else 0;suporte(o,48,34);o.pali(-70,-44,-70,2,20);o.mastro(-58,-20,24,34,18);o.fogueira(30,42) if 0 else 0
    o.n(5);o.b(-14,-18,44,32,44,24,PEDRA);[o.b(-14+a*19,-18+c*13,7,7,44,24,CLARA) for a in(-1,1) for c in(-1,1)];o.b(-14,-18,50,38,66,5,CLARA);o.ame(-14,-18,50,38,71,CLARA,6,6);o.jan('f',-26,50,-2,9,12,arco=1);o.jan('f',-2,50,-2,9,12,arco=1);o.ban('f',-14,44,-1,11,22);o.pir(-14,-18,40,28,71,28,TELHA);[(o.b(s*16-14,20,8,8,0,12,CLARA),o.fogo(s*16-14,12,20,4,12)) for s in(-1,1)];o.mastro(46,-24,104,14,16)
AZL=('#5ac8ff','#9ae4ff','#dcf6ff')
def arcano(o):
    o.n(1).chao(130,130,piso(('#92959a','#9fa2a6','#abadaf','#b5b6b7'),'#6b6e74'));o.b(0,0,84,84,0,4,CLARA);o.b(0,0,72,72,4,4,PEDRA);o.casa(0,-10,48,44,8,34,dict(base=CLARA,par=CLARA,quina=PEDRA,luz=AZL),nj=1);o.pir(0,-10,60,56,42,30,TELHA,p=1.35);o.cris(0,-10,68,22,n=1);o.esc(0,12,22,3,3,4,y=5) if 0 else 0;o.ban('f',-17,14,12,10,22);o.ban('f',17,14,12,10,22)
    o.n(2);[(o.b(s*36,36,10,10,4,10,CLARA),o.cris(s*36,36,14,18,s0=s)) for s in(-1,1)]
    o.n(3);[(o.c(s*36,-10,8,4,40,CLARA),o.c(s*36,-10,10,40,5,PEDRA),o.c(s*36,-10,11,45,26,TELHA,r2=1),o.jan('f',s*36,22,-2,6,12,AZL,cruz=0)) for s in(-1,1)];o.des('f',0,30,13,["..#..",".###.","#####",".###.","..#.."],{'#':('#8fe0ff',LUZ)},2)
    o.n(4);[(o.c(s*46,30,4,4,44,CLARA),o.c(s*46,30,6,48,3,OURO,METAL),o.bola(s*46,57,30,5,'#a8ecff',LUZ)) for s in(-1,1)];o.c(0,46,16,0,6,CLARA,oco=3);o.c(0,46,13,3,2.4,'#7ad8ff',LUZ);o.bola(0,16,46,3,'#dcf6ff',LUZ);o.b(0,46,3,3,4,10,CLARA)
    o.n(5);g=G(70,20,70,10);g.livre((-32,-2,-32),(32,2,32),lambda X,Y,Z:(abs(np.hypot(X,Z)-28)<2)&(abs(Y)<1.5),OUROC,METAL)
    for i in range(6):a=i*np.pi/3;g.elip((np.cos(a)*28,0,np.sin(a)*28),(3.4,5,3.4),'#9ae8ff',LUZ)
    o.solto['n5helice']=(g,(0,86,-10),None);o.bola(0,98,-10,7,'#c8f2ff',LUZ);[o.cris(x,z,0,26,s0=x) for x,z in((-54,-20),(54,-20))];o.redonda(0,-44,15,4,72,CLARA,TELHA,34,luz=AZL)
def arsenal(o):
    o.n(1).chao(150,140,TERRA);o.b(-20,-20,70,48,0,34,TABV);[o.b(-20+a*34,-20+c*23,7,7,0,34,VIGA) for a in(-1,0,1) for c in(-1,1)];o.b(-20,-20,76,54,-1,6,PEDRA);telhado(o,-20,-20,70,48,34,28);o.porta('f',-34,0,4,24,28,marco=VIGA,arco=0);o.jan('f',4,12,4,13,14);chamine(o,4,-32,36,36);o.caixote(34,6);o.b(30,26,24,6,0,4,TAB)
    o.n(2);pecas(o,34,34);[o.bola(x,5,z,5,ROCHA) for x,z in((58,52),(60,40),(52,58))]
    o.n(3);o.b(-20,-20,22,8,60,20,VIGA) if 0 else 0;o.torre(42,-34,28,0,46,teto=TELHA);g=G(40,40,10,20);g.livre((-16,-16,-3),(16,16,3),lambda X,Y,Z:(lambda r,a:(r<12+2.6*(np.cos(a*9)>0))&(r>5))(np.hypot(X,Y),np.arctan2(Y,X)),pix((OUROE,OURO,OURO,OUROC)),METAL,var=0);o.solto['n3gira']=(g,(-20,48,10),None);o.ban('f',-54,8,4,10,22) if 0 else o.ban('f',-14,10,4.5,8,20)
    o.n(4)   # poleiro dos grifos
    o.c(-58,24,11,0,40,PEDRA);o.c(-58,24,15,38,4,CLARA);[o.g.cap((-58+np.cos(a)*13,43+i%2*2,24+np.sin(a)*13),(-58+np.cos(a+.9)*13,44,24+np.sin(a+.9)*13),2.4,2,PALHA,var=0) for i,a in enumerate(np.arange(0,6.3,.5))];[o.bola(x,47,z,(3.5,4.5,3.5),pix(('#f2ead2','#e0cfa0'))) for x,z in((-61,23),(-55,27))];o.ban('f',-58,10,35,10,22);o.b(-20,-20,24,16,54,12,TABV) if 0 else 0
    o.n(5);o.b(-20,-20,34,28,48,26,REB);[o.b(-20+a*15,-20+c*12,5,5,48,26,VIGA) for a in(-1,1) for c in(-1,1)];o.b(-20,-20,38,32,71,4,VIGAH);o.jan('f',-20,53,-6,14,13);o.pir(-20,-20,44,38,75,26,TELHA);o.mastro(-20,-20,99,16,16);chamine(o,-46,-30,36,48);[o.b(-6+i*0,42+i*7,22,4,0,4+i,TAB) for i in range(2)];[o.lamp('f',x,18,4) for x in(-52,-16)];g2=G(30,30,10,15);g2.livre((-12,-12,-3),(12,12,3),lambda X,Y,Z:(lambda r,a:(r<8+2.4*(np.cos(a*7)>0))&(r>3))(np.hypot(X,Y),np.arctan2(Y,X)),pix((ACOE,ACO,ACOC)),METAL,var=0);o.solto['n5gira']=(g2,(-1,56,10),None)
def colosso(o):
    o.n(1).chao(150,150,CALC);o.b(-30,-30,70,56,0,44,PEDRA);[o.b(-30+a*33,-30+c*26,9,9,0,44,CLARA) for a in(-1,1) for c in(-1,1)];o.b(-30,-30,78,64,42,5,CLARA);o.ame(-30,-30,78,64,47);o.f('f',-30,0,-2,-14,14,0,30,-16,3,'#140c08',0,'-');o.f('f',-30,0,-14,-13,13,0,22,-1,1,BRASA,LUZ);o.f('f',-30,30,-2,-18,18,0,5,-1,3,CLARA);[o.f('f',-30,0,-2,a,b,0,30,-1,3,CLARA) for a,b in((-18,-14),(14,18))];chamine(o,-50,-44,44,44)
    o.b(18,18,12,16,0,8,ACOE,METAL);o.b(18,18,10,24,8,5,ACO,METAL)   # bigorna
    o.n(2);o.b(40,-26,56,56,0,6,CLARA);o.b(40,-26,34,24,6,8,ACOE,METAL);o.b(40,-26,20,16,14,9,ACOE,METAL);o.b(40,-26,40,24,23,10,pix((ACOE,ACO,ACO,ACOC)),METAL);o.b(40,-26,41,25,31,2,OURO,METAL);o.g.cap((22,28,-26),(8,31,-26),6,2,ACO,METAL,var=0);o.runa('f',40,15,-17.6,'T','#7ae0ff',e=1.2);chamine(o,-10,-44,44,36);[o.barril(-60+i*11,12) for i in range(2)];o.ban('f',-58,12,-2,10,26)   # bigorna gigante
    o.n(3);M=met('aco',9);g=o.g   # o elmo do Titã na bigorna, e o guindaste
    g.livre((26,33,-39),(54,58,-12),lambda X,Y,Z:np.where(Y<46,(abs(X-40)<11.5)&(abs(Z+26)<11.5)&(abs(X-40)+abs(Z+26)<20),((X-40)/12)**2+((Z+26)/12)**2+((Y-46)/11)**2<1),M,METAL,var=0);o.b(40,-14.6,15,2,43,4,'#10141a');o.b(40,-14.4,11,2,44,2,'#7ae0ff',LUZ);o.b(40,-14,3,3,33,11,OURO,METAL);o.b(40,-26,25,25,48,2.4,OURO,METAL);o.b(40,-26,3,22,54,5,OURO,METAL);[o.b(40+s*12.4,-26,3,8,40,9,OURO,METAL) for s in(-1,1)];[o.b(40+s*30,-46,4,4,6,84,VIGA) for s in(-1,1)];o.b(40,-46,66,5,88,5,VIGAH)
    o.n(4)   # escudo do Titã pronto, no cavalete ao lado da fornalha
    o.g.livre((-74,2,32),(-42,44,46),lambda X,Y,Z:(abs(X+58)<np.where(Y>20,13,13*np.sqrt(np.clip((Y-3)/17,0,1))))&(Y<41)&(abs(Z-39-(22-Y)*.14)<1.8),lambda X,Y,Z:np.where(((abs(X+58)>10.4)|(Y>37)|(abs(X+58)<1.5)|(abs(Y-26)<1.5))[...,None],H(OURO),AZP(X,Y,Z)),METAL,var=0);o.bola(-58,26,40.6,3.4,'#9aeaff',LUZ);[o.g.cap((-58+s*9,0,26),(-58+s*6,34,36),1.8,1.6,VIGA,var=0) for s in(-1,1)];o.fogueira(-30,24);o.mastro(-62,-54,47,30,18);[(o.b(40+s*29,-46,8,8,6,6,ACOE,METAL),o.g.cap((40+s*30,70,-46),(40+s*16,88,-46),2,2,VIGA,var=0)) for s in(-1,1)]
    o.n(5);o.b(40,-36,6,24,84,5,VIGAH);[o.b(40,-26,2.6,2.6,y,3,ACOE if y%2 else ACOC,METAL) for y in range(72,86)];o.b(40,-26,7,5,68,5,OURO,METAL)
    o.b(56,40,26,17,0,15,pix((ACOE,ACO,ACOC)),METAL);[o.b(56+s*12,40,4,18.6,-.4,16.2,OURO,METAL) for s in(-1,1)];o.runa('f',56,4,49,'X','#7ae0ff',e=1.3);o.b(56,40,5,5,15,42,VIGA);[o.b(56,40,7,7,y,2.6,OURO,METAL) for y in(16,34,55)]   # martelo de forja de pé
    o.b(-30,-30,44,34,47,22,PEDRA);o.b(-30,-30,50,40,68,5,CLARA);o.pir(-30,-30,46,36,73,30,TELHA);o.f('f',-30,52,-13,-10,10,0,12,-1,1,BRASA,LUZ);[(o.b(s*22-30,8,9,9,0,10,CLARA),o.fogo(s*22-30,10,8,4,13)) for s in(-1,1)]
def altarh(o):
    o.n(1).chao(130,130,CALC);[o.b(0,0,w,w,y,5,CLARA if i%2==0 else PEDRA) for i,(w,y) in enumerate(((96,0),(78,5),(60,10)))];o.esc(0,28,22,4,4,5) ;o.b(0,-10,30,18,15,12,CLARA);o.b(0,-10,34,22,26,3,OURO,METAL);o.b(0,-10,3,5,29,28,ACOC,METAL);o.b(0,-10,17,5,50,4,OURO,METAL);o.b(0,-10,4,5,54,8,'#80502c');o.bola(0,64,-10,3,OUROC,METAL)
    o.n(2);[(o.b(s*36,s2*36,12,12,5,8,CLARA),o.b(s*36,s2*36,8,8,13,26,CLARA),o.b(s*36,s2*36,12,12,39,4,OURO,METAL)) for s in(-1,1) for s2 in(-1,1)];[o.fogo(s*36,43,36,3.5,11) for s in(-1,1)]
    o.n(3);[(o.b(s*36,-36,8,8,43,22,CLARA),o.ban('f',s*36,14,-31,11,34)) for s in(-1,1)];o.b(0,-36,84,10,64,6,CLARA);o.b(0,-36,88,12,70,3,OURO,METAL);o.b(0,-36,64,3,15,50,PEDRA)
    o.n(3,4).b(0,-36,30,8,73,6,OURO,METAL);[o.b(q*12,-36,6,8,79,8,OUROC,METAL) for q in(-1,0,1)];o.b(0,-31.5,5,2,74,4,RUB,CRISTAL)
    o.n(4)   # dois reis de pedra
    for s in(-1,1):o.b(s*46,20,18,18,0,12,PEDRA);o.b(s*46,20,13,10,12,18,CLARA);o.b(s*46,20,15,11,28,8,CLARA);o.b(s*46,21,9,9,36,9,CLARA);o.b(s*46,21,11,11,45,3,OURO,METAL);[o.b(s*46+q*4,25,3,3,48,3,OURO,METAL) for q in(-1,0,1)];o.b(s*46,29,3,3,8,28,ACOC,METAL);o.b(s*46,28,10,4,26,4,CLARA)
    o.n(5);o.pir(0,-36,92,22,73,16,TELHA);o.bola(0,94,-36,6,'#ffe27a',LUZ);g=G(50,14,50,7);[g.elip((np.cos(a)*20,0,np.sin(a)*20),(2.6,4,2.6),'#ffe27a',LUZ) for a in np.arange(0,6.2,1.05)];o.solto['n5helice']=(g,(0,72,-10),None)
def torre(o):
    o.n(1).chao(80,80,CALC);o.b(0,0,44,44,0,10,PEDRA);o.b(0,0,34,34,8,46,PEDRA);[o.b(a*14,c*14,9,9,8,46,CLARA) for a in(-1,1) for c in(-1,1)];o.b(0,0,44,44,50,5,CLARA);o.ame(0,0,44,44,55,CLARA,6,7);o.porta('f',0,8,17,12,18);o.ban('f',0,30,17,12,18)
    o.n(2);[o.f(l,LADO[l][0]*17,26,LADO[l][1]*17,-2,2,0,12,-1,.7,'#14151a') for l in 'tde'];o.b(0,0,4,30,60,4,VIGA);o.b(0,6,26,4,60,3,VIGA);o.b(0,14,2,14,63,2,ACOC,METAL);o.b(0,0,10,10,55,6,TAB);[o.toc('f',s*12,16,17) for s in(-1,1)]
    o.n(3);[o.b(a*17,c*17,4,4,55,26,VIGA) for a in(-1,1) for c in(-1,1)];o.pir(0,0,52,52,80,34,TELHA);o.b(0,0,52,52,78,3,VIGAH);o.b(0,0,3,3,112,8,OURO,METAL)
    o.n(4);[(o.b(s*28,0,18,26,0,26,PEDRA),o.ame(s*28,0,20,28,26,CLARA,6,6)) for s in(-1,1)];[o.jan(l,LADO[l][0]*17,34,LADO[l][1]*17,8,12) for l in 'de'];[o.ban('f',s*28,4,13,9,18) for s in(-1,1)]
    o.n(5);[o.redonda(s*22,-20,7,40,34,CLARA,TELHA,26) for s in(-1,1)];o.mastro(0,0,112,24,20);[(o.b(s*20,30,9,9,0,10,CLARA),o.fogo(s*20,10,30,4,12)) for s in(-1,1)];o.b(0,0,46,46,51,1.6,OURO,METAL)
def capela(o):
    VIT=('#ff9a4a','#ffd45a','#8ad0ff');o.n(1).chao(130,130,CALC);S=dict(base=CLARA,par=CLARA,quina=PEDRA,luz=VIT,jt=(9,18));o.casa(0,-12,40,68,0,36,S,nj=3,pos='de',porta=0);o.porta('f',0,0,22,18,26);o.duas(0,-12,52,80,36,34,TELHA,CLARA,'z');o.beiral(0,-12,52,80,36,34,'z',m=CLARA)
    o.c(0,24,9,44,2,'#fff') if 0 else o.g.livre((-9,40,21),(9,58,29),lambda X,Y,Z:np.hypot(X,Y-49)<8,lambda X,Y,Z:np.stack([H(q) for q in VIT])[(np.floor((np.arctan2(Y-49,X)+3.15)/1.05).astype(int))%3],LUZ,var=0);o.b(0,24,3,3,66,14,OURO,METAL);o.b(0,24,11,3,73,3,OURO,METAL)
    o.n(2);[o.arv(s*42,34,38,10,1) for s in(-1,1)];[o.b(s*24,z,8,10,0,24,CLARA) for s in(-1,1) for z in(-38,-12,12)];[o.lamp('f',s*15,16,23) for s in(-1,1)]
    o.n(3);o.torre(0,-52,30,0,74,CLARA,PEDRA,TELHA,40,luz=VIT)
    o.n(4);[(o.b(s*34,-14,30,30,0,26,CLARA),o.pir(s*34,-14,38,38,26,22,TELHA),o.jan('f',s*34,6,1,9,14,VIT,arco=1)) for s in(-1,1)];o.ban('f',-14,28,23,1,1) if 0 else [o.ban('f',s*34,0,17,1,1) if 0 else None for s in(-1,1)]
    o.n(5);[o.torre(s*24,20,16,0,56,CLARA,PEDRA,TELHA,28,am=0,luz=VIT) for s in(-1,1)];[o.ban('f',s*24,20,29,9,24) for s in(-1,1)];o.b(0,-52,3,3,132,14,OURO,METAL);o.b(0,-52,12,3,139,3,OURO,METAL);[(o.b(x,z,8,8,0,14,CLARA),o.b(x,z,12,6,12,8,CLARA)) for x,z in((-52,44),(52,44))];o.c(0,48,10,0,3,CLARA);o.bola(0,8,48,4,'#ffe9a0',LUZ)
def forja(o):
    o.n(1).chao(140,130,CALC);o.casa(-20,-20,54,44,0,30,HP,nj=1);telhado(o,-20,-20,54,44,30,26);chamine(o,-38,-34,30,44);[o.b(24+a*0,-20+c*20,5,5,0,26,VIGA) for a in(1,) for c in(-1,1)];o.b(18,-20,34,50,26,3,TAB);o.b(16,-20,22,30,0,9,PEDRA);o.b(16,-20,16,24,8,2.4,BRASA,LUZ);o.b(30,14,8,12,0,8,VIGA);o.b(30,14,8,18,8,5,ACO,METAL)
    o.n(2);suporte(o,-40,18);o.barril(10,22);o.c(10,22,3.4,10,1.6,'#4a8ac0');o.caixote(50,-4);o.b(50,14,12,8,0,5,met('aco',5),METAL);o.ban('f',-20,8,2,1,1) if 0 else o.lamp('f',-6,14,2)
    o.n(3);o.b(54,-26,38,40,0,34,PEDRA);o.b(54,-26,42,44,32,4,CLARA);o.f('f',54,0,-6,-11,11,0,18,-10,3,'#140c08',0,'-');o.f('f',54,0,-13,-10,10,0,13,-1,1,BRASA,LUZ);o.pir(54,-26,46,48,36,26,TELHA);chamine(o,62,-40,40,38);o.ban('f',-20,34,8,12,18)
    o.n(4);[(o.b(-52+i*18,50,12,8,0,5,VIGA),o.b(-52+i*18,50,3,3,5,9,VIGA),o.b(-52+i*18,50,12,8,14,14,met(c,6),METAL),o.b(-52+i*18,50,18,9,24,4,met(c,6),METAL)) for i,c in enumerate(('aco','ouro','acoesc'))];o.carrinho(24,46,ouro=0);o.b(24,46,8,12,11,5,'#3a3430')
    o.n(5);o.torre(-58,-26,24,0,60);o.b(0,-20,1,1,0,1,'#000') if 0 else 0;o.mastro(-20,-20,56,26,18);[(o.b(x,34,8,8,0,10,CLARA),o.fogo(x,10,34,4,12)) for x in(-14,46)];o.f('f',54,20,-6,-9,9,0,9,-1,1.6,OURO,METAL)
F=dict(sede=sede,garimpo=garimpo,lar=lar,loja=loja,quartel=quartel,arcano=arcano,arsenal=arsenal,colosso=colosso,altarh=altarh,torre=torre,capela=capela,forja=forja)
if __name__=='__main__':roda('humano',F,sys.argv[1:])
