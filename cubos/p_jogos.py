# construções que só existem nos jogos. te_ = Troll and Elves; pm_ = Pimp My Peon: python p_jogos.py [nomes]
import sys,time
from p_elfo import *
import p_elfo
GELO=('#58b8e8','#8ad8f8','#c0f0ff','#eefcff');FGE=fol(('#4aa0d8','#6abce8','#90d6f6','#c4eefe'));CGE=cas(('#5a6e88','#6c829c','#8096b0','#98aec6'));ROX=('#7a34b8','#9448d4','#ae64ea','#c88af6');VEN=('#58c83a','#7ee052','#a8f47c','#dcffc0');ACI=('#c8b81e','#e6d83a','#f6f06a','#fffcc0');RAI=('#ffc21e','#ffe05a','#fff2a0','#ffffe4')
def verde(s):return lambda X,Y,Z:np.where((acaso(np.floor(X/3),np.floor(Y/3),np.floor(Z/3))>.8)[...,None],H(s),fol()(X,Y,Z))
def anel(o,r,y,n,f):[f(np.cos(a)*r,y,np.sin(a)*r,i) for i,a in enumerate(np.arange(0,6.28,6.2832/n))]
def chaod(o,m=GRA):o.chao(80,80,m)
# ---- torres: três camadas do tipo, e as duas do ramo por cima
def guardia(o):
    chaod(o);tronco(o,0,0,56,14,11);rosto(o,0,42,13,.72);[galho(o,[(s*9,44,0),(s*22,52,2),(s*26,64,6)],5) for s in(-1,1)];o.copa(0,68,-4,20,FLR);o.bola(26,69,6,7,ROCHA)
    o.n(2);[o.copa(x,y,z,r,FLR) for x,y,z,r in((-14,74,-6,13),(12,80,-8,14))];o.bola(-27,68,6,6,ROCHA);[cogu(o,x,z,h,5) for x,z,h in((-26,20,9),(-20,27,6))]
    o.n(3);o.c(0,0,22,20,3,MCL,oco=10);[o.b(np.cos(a)*20,np.sin(a)*20,2,2,23,6,BET) for a in np.arange(0,6.2,.6)];o.c(0,0,22,28,1.6,BET,oco=2.4);[o.rocha(x,z,6,7) for x,z in((24,24),(30,14),(-28,-20))]
def espinheiro(o):
    guardia(o);ESP='#e8d8b0';o.n(4);[traco(o.g,[(np.cos(a)*12,12+i*5,np.sin(a)*12),(np.cos(a+.2)*20,16+i*5,np.sin(a+.2)*20),(np.cos(a+.3)*29,24+i*5,np.sin(a+.3)*29)],3,.5,ESP) for i,a in enumerate(np.arange(0,12,1.35))];[o.copa(x,y,z,r,verde('#e23a34')) for x,y,z,r in((0,88,-4,19),(-22,82,2,11),(22,86,0,11))]
    o.n(5);[traco(o.g,[(np.cos(a)*14,84,-2+np.sin(a)*14),(np.cos(a)*24,100,-2+np.sin(a)*24),(np.cos(a)*27,116,-2+np.sin(a)*27)],3.6,.5,ESP) for a in np.arange(.3,6.4,.785)];o.copa(0,106,-4,14,verde('#ff5a4a'));[traco(o.g,[(np.cos(a)*30,0,np.sin(a)*30),(np.cos(a)*36,12,np.sin(a)*36),(np.cos(a)*30,26,np.sin(a)*30)],3.4,.6,'#5a3a24') for a in np.arange(.2,6.4,.63)]
def trovao(o):
    guardia(o);o.n(4);[o.cris(x,z,y,20,RAI,n=3,r=4,s0=x,t=LUZ) for x,y,z in((0,84,0),(-18,80,2),(18,86,0))];[o.copa(x,y,z,r,verde('#ffd23c')) for x,y,z,r in((-14,88,-10,13),(16,92,-10,13))]
    o.n(5);[traco(o.g,[(s*8,96,0),(s*16,108,2),(s*8,116,2),(s*18,130,2)],2.4,1,'#ffe05a',LUZ) for s in(-1,1)];o.cris(0,0,96,38,RAI,n=1,r=8,t=LUZ);g=G(80,24,80,12);[g.livre((np.cos(a)*30-4,-8,np.sin(a)*30-4),(np.cos(a)*30+4,8,np.sin(a)*30+4),lambda X,Y,Z,a=a:abs(X-np.cos(a)*30)+abs(Z-np.sin(a)*30)<np.minimum(3,np.minimum(Y+8,8-Y)),pix(RAI),LUZ,var=0) for a in np.arange(0,6.2,1.05)];o.solto['n5helice']=(g,(0,104,0),None)
def ninho(o,x,z,y,r=15,arco=1):   # plataforma com um arco gigante armado
    o.c(x,z,r,y,3,MCL,r2=r+2);[o.b(x+np.cos(a)*(r+.5),z+np.sin(a)*(r+.5),2,2,y+3,7,BET) for a in np.arange(0,6.2,.55)];o.c(x,z,r+2,y+9,1.6,BET,oco=2.4)
    if arco:o.b(x,z+2,4,4,y+3,12,BET);traco(o.g,[(x-20,y+20,z+4),(x-13,y+17,z+13),(x,y+16,z+17),(x+13,y+17,z+13),(x+20,y+20,z+4)],2.4,1.6,'#7a593d');[o.g.cap((x+s*20,y+20,z+4),(x,y+16,z-2),.7,.7,'#f2ead6',var=0) for s in(-1,1)];o.g.cap((x,y+16,z-3),(x,y+16,z+24),1.1,1.1,'#c9a878',var=0);o.b(x,z+25,4,5,y+14,4,ACO,METAL)
def sentinela(o):
    chaod(o);tronco(o,0,0,82,10,8,BET);ninho(o,0,0,80);[o.b(5,11-i*0,9,2,i*6+4,1.6,CAE) for i in range(12)]
    o.n(2);[galho(o,[(s*6,50,0),(s*18,58,-6),(s*22,68,-10)],4,'#c8bfa8') for s in(-1,1)];[o.copa(s*23,72,-12,11,FLR) for s in(-1,1)];o.ban('f',0,46,9.5,9,22)
    o.n(3);[o.b(a*12,-4+c*9,2.4,2.4,92,22,BET) for a in(-1,1) for c in(-1,1)];o.pir(0,-4,38,32,113,18,FT,3,1.3);[luzinha(o,s*17,96,8) for s in(-1,1)]
def falcao(o):
    sentinela(o);o.n(4);o.c(0,-4,8,130,14,MCL);ninho(o,0,-4,142,11,0);[o.copa(s*16,122,-14,10,FLC) for s in(-1,1)]
    o.n(5);o.g.elip((0,168,-4),(11,11,11),pix(CREME),var=0);o.g.elip((0,168,4),(7,7,5),pix(('#ffb01e','#ffc83e')),LUZ,var=0);o.b(0,8,3,3,163,10,'#14100c');[traco(o.g,[(s*9,172,-6),(s*22,184,-10),(s*34,190,-14)],5,1.4,'#c8a878') for s in(-1,1)];[traco(o.g,[(s*9,166,-6),(s*22,172,-10),(s*30,174,-14)],4,1.2,'#a88a5c') for s in(-1,1)]
def gemeas(o):
    sentinela(o);o.n(4);[(galho(o,[(s*6,40,0),(s*20,46,0),(s*28,58,0)],6,'#c8bfa8'),ninho(o,s*30,2,58,11)) for s in(-1,1)]
    o.n(5);[(o.b(s*30+a*8,-4,2,2,69,16,BET)) for s in(-1,1) for a in(-1,1)];[o.pir(s*30,-2,28,26,85,14,FT,3,1.3) for s in(-1,1)];[o.ban('f',s*30,34,13,9,20) for s in(-1,1)];lua(o,0,138,-4,8);[luzinha(o,s*30,72,12) for s in(-1,1)]
def cortina(o,x,z,r,y,h,n,m):   # galhos caídos do salgueiro
    for i,a in enumerate(np.arange(0,6.28,6.2832/n)):q=h*(.6+.4*acaso(i*1.,3.,x));o.g.livre((x+np.cos(a)*r-3,y-q,z+np.sin(a)*r-3),(x+np.cos(a)*r+3,y,z+np.sin(a)*r+3),lambda X,Y,Z,a=a,q=q:(np.hypot(X-x-np.cos(a)*r,Z-z-np.sin(a)*r)<2.6*(1-(y-Y)/q*.7)),m,var=0)
def gelo(o):
    NEV=man(('#a8cce0','#c0deec','#d8eef6','#eef9fd'));chaod(o,NEV);tronco(o,0,0,54,12,9,CGE);o.copa(0,64,0,22,FGE);cortina(o,0,0,21,64,38,14,FGE)
    o.n(2);o.copa(0,78,-2,17,FGE);[o.cris(x,z,0,16,GELO,s0=x) for x,z in((-26,22),(26,20))];rosto(o,0,36,11,.6,'#a8f0ff')
    o.n(3);cortina(o,0,0,27,62,30,18,FGE);[o.cris(x,z,0,22,GELO,s0=x) for x,z in((-30,-14),(30,-16))];o.c(0,0,24,0,3,man(GELO[:3]),oco=6)
def inverno(o):
    gelo(o);o.n(4);[traco(o.g,[(s*8,70,4),(s*20,86,6),(s*14,106,4)],4,2,'#8096b0') for s in(-1,1)];o.g.livre((-14,88,-6),(14,116,10),lambda X,Y,Z:((abs(abs(X)-6)/7.4)**2+((Y-107)/7)**2+((Z-2)/6)**2<1)|((abs(X)<(Y-88)*.85)&(Y<107)&(abs(Z-2)<5)),pix(('#4ab8f0','#7ad4fc','#b4ecff')),LUZ,var=0)
    o.n(5);g=G(90,30,90,14);[g.cap((np.cos(a)*32,-9,np.sin(a)*32),(np.cos(a)*32,9,np.sin(a)*32),2.8,.6,GELO[2],CRISTAL) for a in np.arange(0,6.2,.785)];o.solto['n5helice']=(g,(0,98,0),None);[o.cris(x,z,0,34,GELO,s0=x) for x,z in((0,-34),(-36,4),(36,2))];o.cris(0,2,114,18,GELO,n=1,r=6)
def lancag(o):
    gelo(o);o.n(4);o.c(0,0,13,84,5,man(GELO[:3]),r2=16);o.cris(0,0,86,26,GELO,n=6,r=9)
    o.n(5);o.g.cap((0,96,-26),(0,128,34),3.6,3.4,'#6ac8f0',CRISTAL);o.g.cap((0,122,24),(0,142,60),8,.6,'#c8f4ff',LUZ);[o.g.cap((s*2,120,20),(s*13,122,14),3,.6,'#8ae0ff',CRISTAL) for s in(-1,1)];o.b(0,0,5,5,88,24,'#6c829c');[o.cris(x,z,0,28,GELO,s0=x) for x,z in((-34,4),(34,2))]
def cogum(o,x,z,h,r,c,p='#f4f8ff',y=0,luz=None):   # cogumelo grande de chapéu pintado
    o.c(x,z,r*.36,y,h,pix(CREME),r2=r*.3);o.c(x,z,r*.92,y+h-3,3,pix(('#e8d8c0','#d8c4a8')));o.cu(x,z,r,y+h,r*.78,lambda X,Y,Z:np.where((acaso(np.floor(X/4),np.floor(Y/4),np.floor(Z/4))>.84)[...,None],H(p),pix(c)(X,Y,Z)))
    if luz:anel(o,r*.7,y+h-4,8,lambda a,b,c_,i:o.b(a,c_,2,2,b-3-i%3*2,4+i%3*2,luz,LUZ))
def veneno(o):
    chaod(o,man(('#4a5a30','#566838','#647842','#74884e')));cogum(o,0,0,46,26,ROX,luz=VEN[1]);[cogum(o,x,z,h,r,ROX) for x,z,h,r in((-26,20,14,9),(27,16,10,8))]
    o.n(2);cogum(o,-20,-20,30,13,ROX,luz=VEN[1]);[o.bola(x,3,z,(5,3,5),VEN[1],LUZ) for x,z in((14,28),(-6,33))]
    o.n(3);cogum(o,24,-18,36,14,ROX,luz=VEN[1]);o.c(0,0,28,43,2,pix(VEN),LUZ,oco=2);[o.cris(x,z,0,14,VEN,s0=x) for x,z in((-34,0),(35,2))]
def praga(o):
    veneno(o);o.n(4);cogum(o,0,0,18,18,VEN[:3],'#5a2a8a',y=64);[o.bola(x,y,z,r,pix(VEN),LUZ) for x,y,z,r in((-20,70,10,4),(18,76,8,3),(24,62,-4,3))]
    o.n(5);cogum(o,0,0,12,12,ROX,VEN[2],y=94);g=G(100,40,100,18);[g.elip((np.cos(a)*36,8*np.sin(a*2),np.sin(a)*36),(5,4,5),VEN[i%3],LUZ) for i,a in enumerate(np.arange(0,6.2,.785))];o.solto['n5helice']=(g,(0,70,0),None);[cogum(o,x,z,h,r,VEN[:3],'#5a2a8a') for x,z,h,r in((-32,28,18,10),(33,30,15,9))]
def corros(o):
    veneno(o);o.n(4);o.c(0,0,13,62,16,pix(CREME),r2=15);o.c(0,0,18,78,8,pix(ACI),r2=21);o.c(0,0,17,84,2.5,pix(ACI),LUZ);anel(o,20,80,9,lambda x,y,z,i:o.b(x,z,3,3,y-10-i%3*5,12+i%3*5,ACI[1],LUZ))
    o.n(5);[traco(o.g,[(np.cos(a)*16,82,np.sin(a)*16),(np.cos(a)*22,98,np.sin(a)*22),(np.cos(a)*10,112,np.sin(a)*10)],4,1,'#8a4ad0') for a in np.arange(.5,6.4,1.05)];o.bola(0,102,0,9,pix(ACI),LUZ);[o.bola(x,3,z,(8,3,8),pix(ACI),LUZ) for x,z in((-24,30),(26,30),(-32,-14))]
def muro(o):   # um portão vivo de dois quadros
    PT=pix(CREME);o.n(1).chao(58,30,GRA)
    for i,x in enumerate(range(-24,25,6)):o.c(x,0,3.6,-1,30+(i%2)*4-abs(x)*.05,CAE);o.c(x,0,3.2,29+(i%2)*4,6,PT,r2=.8)
    [o.g.cap((-27,y,3),(27,y+d,3),1.8,1.8,'#5a3820',var=0) for y,d in((10,4),(22,-4))]
    o.n(2);[o.b(s*26,0,11,16,0,44,PEL) for s in(-1,1)];[o.b(s*26,0,14,19,42,5,BET) for s in(-1,1)];o.mato(-10,9,6,6,flor='#5a96f0');o.mato(12,9,6,6,flor='#5a96f0')
    o.n(3);[(o.c(s*26,0,5,47,5,PEL),o.bola(s*26,57,0,5.5,pix(LUA),LUZ)) for s in(-1,1)];o.b(0,-5,46,6,0,28,PEL);[o.runa('f',s*26,18,8,k,'#8ad8ff',e=1.3) for s,k in((-1,'T'),(1,'Y'))]
    o.n(4);[traco(o.g,[(s*24,46,0),(s*18,62,0),(0,70,0)],5,4,'#c8bfa8') for s in(-1,1)];[o.copa(x,y,0,r,FLR) for x,y,r in((-16,68,9),(0,74,10),(16,68,9))];o.ban('f',0,34,6,14,26);[o.b(s*26,0,12,17,30,3,OU,METAL) for s in(-1,1)]
    o.n(5);lua(o,0,88,2,10);[o.cris(s*26,0,60,22,LUA,n=3,r=5,s0=s) for s in(-1,1)];[o.cris(x,12,0,14,LUA,n=3,r=3,s0=x) for x in(-30,30)];[o.copa(s*32,40,-4,8,FLC) for s in(-1,1)]
def visao(o):   # coruja gigante de olhos acesos em cima de um tronco
    PEN=man(('#8a6a42','#9a7a50','#ac8c60','#c0a074'),3);PEC=man(('#d8c49c','#e4d4b0','#efe2c6'),2);o.n(1).chao(44,44,GRA);tronco(o,0,0,34,8,7);o.g.elip((0,46,0),(12,15,10),PEN,var=0);o.g.elip((0,43,5),(8,11,7),PEC,var=0);o.g.elip((0,64,1),(13,10,10),PEN,var=0)
    [(o.g.elip((s*6,64,9),(5.4,5.4,3),PEC,var=0),o.g.elip((s*6,64,11),(3.6,3.6,2),pix(('#ffb01e','#ffd04a')),LUZ,var=0),o.b(s*6,13,2,2,63,2.4,'#14100c'),traco(o.g,[(s*8,70,2),(s*13,78,0)],3,.8,'#8a6a42'),o.g.elip((s*12,46,-2),(4,12,7),PEN,var=0)) for s in(-1,1)];o.b(0,11,3,4,58,4,OU,METAL)
    o.n(2);o.c(0,0,14,28,3,MCL);[luzinha(o,s*12,26,6) for s in(-1,1)]
    o.n(3);[o.copa(s*16,34,-8,8,FLR) for s in(-1,1)];o.ban('f',0,6,8.5,8,18)
    o.n(4);o.b(0,1,28,22,69,2,OU,METAL);o.b(0,11.5,4,2,69,5,'#5cb4ee',LUZ);[(pedra(o,s*18,14,18,8),o.runa('f',s*18,7,17.5,k,'#8ad8ff')) for s,k in((-1,'S'),(1,'X'))]
    o.n(5);g=G(60,14,60,6);[g.elip((np.cos(a)*22,0,np.sin(a)*22),(2.4,3.2,2.4),LUA[1],LUZ) for a in np.arange(0,6.2,1.05)];o.solto['n5helice']=(g,(0,84,0),None);lua(o,0,90,0,9)
def bandeira(o):   # marca a base de um Elfo
    o.n(1).chao(26,26,GRA);o.c(0,0,7,0,4,MCL);[o.rocha(x,z,4,4) for x,z in((9,6),(-8,8),(7,-8))];o.g.cap((0,0,0),(0,62,0),1.7,1.4,'#8b6847');o.bola(0,64,0,3.4,pix(('#ffb81e','#ffd84a')),LUZ);o.b(0,0,20,2.4,53,2.4,'#8b6847');o.ban('f',0,26,2,16,28)
def lab(o):   # observatório de cristal
    o.n(1).chao(84,80,GRA);casinha(o,0,-4,22,0,26,30);[(o.b(s*30,20,12,9,0,9,MCL),o.cris(s*30,20,9,8,c,n=2,r=2,s0=s)) for s,c in((-1,ROX),(1,VEN))]
    o.n(2);o.c(0,-4,8,46,12,PEL);o.cu(0,-4,11,57,12,pix(LUA));o.g.cap((0,62,0),(0,74,16),3.6,4.6,OURO,METAL)
    o.n(3);[(o.c(s*32,-16,5,0,30,PEL),o.bola(s*32,38,-16,7,pix(c),LUZ)) for s,c in((-1,('#a864e8','#c890f8')),(1,('#58d868','#90f49a')))]
    o.n(4);[o.c(0,-4,r,y,2,OU,METAL,oco=2) for r,y in((26,30),)];[o.ban('f',s*15,4,18,8,18) for s in(-1,1)];[o.cris(x,z,0,20,LUA,s0=x) for x,z in((-36,2),(36,4))]
    o.n(5);g=G(90,24,90,10);[g.elip((np.cos(a)*34,0,np.sin(a)*34),(r,r,r),c,LUZ) for a,r,c in((0,5,'#ffd23c'),(1.6,3.4,'#5cb4ee'),(3,4,'#c890f8'),(4.6,3,'#90f49a'))];o.solto['n5helice']=(g,(0,80,-4),None);o.bola(0,82,-4,7,pix(RAI),LUZ);tronco(o,0,-34,50,6,4,BET);[o.copa(s*14,58,-34,13,FLR) for s in(-1,1)]
def oficina(o):   # telheiro com bancada, serra e martelo
    o.n(1).chao(84,80,GRA);[o.b(s*26,c,5,5,0,32,BET) for s in(-1,1) for c in(-24,14)];o.duas(0,-5,66,52,31,22,FT,MCL);o.b(-8,2,30,12,9,3,MCL);[o.b(-8+s*12,2,4,8,0,9,CAE) for s in(-1,1)];o.b(16,2,12,10,0,6,CAE);o.b(16,2,14,7,6,5,ACO,METAL);o.b(-12,3,12,3,12,3,ACOC,METAL)
    o.n(2);[o.b(-32,y*0+24-i*5,26,5,i%2*5,5,CAE) for i,y in enumerate((0,0,0))];o.barril(32,24);o.ban('f',0,33,22,10,14)
    o.n(3);tronco(o,0,-34,56,10,7);[o.copa(x,y,z,r,FLR) for x,y,z,r in((0,70,-34,22),(-18,62,-30,13),(18,64,-32,13))];o.lamp('f',-26,20,17);o.lamp('f',26,20,17)
    o.n(4);g=G(40,40,14,8);[g.livre((-15,-15,-2),(15,15,2),lambda X,Y,Z:(np.hypot(X,Y)<11+3*(np.sin(np.arctan2(Y,X)*8)>0))&(np.hypot(X,Y)>3),OURO,METAL,var=.05)];o.solto['n4gira']=(g,(34,30,2),None);o.b(34,-2,6,6,0,34,CAE);o.b(34,-2,10,8,28,5,ACOE,METAL)
    o.n(5);o.g.cap((0,50,-2),(0,92,-2),3,3,'#8b6847');o.b(0,-2,34,14,88,14,ACO,METAL);[o.b(s*17,-2,4,17,87,16,OU,METAL) for s in(-1,1)];o.runa('f',0,93,5.6,'T','#ffe05a',e=1.5);[o.cris(x,z,0,16,LUA,s0=x) for x,z in((-38,-8),(-36,34))]
def arvore(o):   # árvore de colher, com frutos dourados
    o.n(1);tronco(o,0,0,34,6,4,raiz=1);[o.copa(x,y,z,r,fol(('#3a8a2c','#48a038','#5ab646','#76cc5c'))) for x,y,z,r in((0,44,0,18),(-10,38,6,10),(11,40,-4,11))];anel(o,17,42,8,lambda x,y,z,i:o.bola(x,y-5+i%3*5,z,2.8,pix(('#ffb81e','#ffd84a','#fff09a')),LUZ))
# ---- Pimp My Peon
def fogueira(o):
    o.n(1).chao(60,60,TERRA);o.fogueira(0,0,10)
    o.n(2);[o.c(np.cos(a)*24,np.sin(a)*24,4,0,5,tro(0)) for a in(.5,2.6,4.7)];anel(o,17,0,10,lambda x,y,z,i:o.rocha(x,z,4,6))
    o.n(3);[o.g.cap((s*18,0,0),(s*4,44,0),1.8,1.6,'#5a3820') for s in(-1,1)];o.b(0,0,30,3,36,3,VIGAH);[o.g.cap((0,36,0),(0,28,0),.8,.8,'#8a8f96',METAL)];o.g.livre((-9,16,-9),(9,30,9),lambda X,Y,Z:((X/9)**2+((Y-24)/8)**2+(Z/9)**2<1)&(Y<29),ACOE,METAL);o.c(0,0,7,27,2,pix(VEN[:3]),LUZ)
    o.n(4);[(o.c(np.cos(a)*30,np.sin(a)*30,4.5,0,20,PEDRA),o.fogo(np.cos(a)*30,20,np.sin(a)*30,4,13)) for a in(.785,2.356,3.927,5.498)]
    o.n(5);o.c(0,0,26,0,4,CLARA,oco=6);o.c(0,0,27,3.4,1.4,OU,METAL,oco=2);[o.cris(np.cos(a)*30,np.sin(a)*30,0,16,('#ff9a1e','#ffc84a','#fff0a8'),s0=a) for a in(0,1.57,3.14,4.71)];o.fogo(0,30,0,9,34)
def pmuro(o):   # trecho de muralha de 3 metros; o do nível toma o lugar do anterior
    C1=CREME;L=48
    o.n(1,2);[(o.c(x,0,3.4,-1,24+(i%3)*2,VIGA),o.c(x,0,3,23+(i%3)*2,6,pix(C1),r2=.7)) for i,x in enumerate(np.arange(-21,22,6))];o.g.cap((-24,14,4),(24,14,4),1.5,1.5,'#4d3322',var=0)
    o.n(2,2);o.g.cap((-24,22,4),(24,22,4),1.5,1.5,'#4d3322',var=0);[o.b(x,0,5,5,26,2,ACO,METAL) for x in np.arange(-21,22,6)]
    o.n(3,3);o.b(0,0,L,13,0,13,PEDRA);[(o.c(x,0,3.4,12,20+(i%2)*3,VIGA),o.c(x,0,3,31+(i%2)*3,6,ACO,METAL,r2=.7)) for i,x in enumerate(np.arange(-21,22,6))];o.g.cap((-24,24,4),(24,24,4),1.6,1.6,'#4d3322',var=0)
    o.n(4);o.b(0,0,L,14,0,30,PEDRA);o.b(0,0,L,17,28,4,CLARA);[o.b(x,0,8,15,32,7,CLARA) for x in(-18,-2,14)];o.ban('f',0,8,7.2,12,18)
    o.n(5);o.b(0,0,L,18,24,2.5,OU,METAL);o.b(0,0,L,15,32,8,CLARA);[(o.b(x,0,9,16,40,8,CLARA),o.b(x,0,3,3,48,6,OU,METAL)) for x in(-18,-2,14)]
def pestaca(o):
    m=[VIGA,VIGA,VIGA,met('ferro'),met('latao')];b=[pix(CREME),ACO,ACO,ACO,OURO]
    for k in range(1,6):
        o.n(k,k) if k<5 else o.n(5)
        for i,x in enumerate((-6,0,6)):o.g.cap((x,0,i%2*4-2),(x+(i-1)*2,17+i%2*3,10+i%2*4),2.2,1.6,'#6a452b' if k<4 else '#5a6068' if k==4 else '#a07a2c',0 if k<4 else METAL);o.g.cap((x+(i-1)*2,17+i%2*3,10+i%2*4),(x+(i-1)*2.6,24+i%2*3,15+i%2*4),1.8,.4,('#d8c8a8','#c8d0d8','#c8d0d8','#d8e0e8','#ffd860')[k-1],0 if k<2 else METAL)
        if k>2:o.rocha(-2,-4,6,5)
def pbau(o):
    o.n(1);o.b(0,0,34,22,0,16,TAB);o.g.livre((-17,16,-11),(17,28,11),lambda X,Y,Z:((Y-16)/11)**2+(Z/11)**2<1,TAB,var=0)
    for x in(-14,0,14):o.b(x,0,4,24,0,17,OU,METAL);o.g.livre((x-2,16,-12.5),(x+2,29,12.5),lambda X,Y,Z:((Y-16)/12.4)**2+(Z/12.4)**2<1,OU,METAL,var=0)
    o.b(0,0,36,24,14,3,OU,METAL);o.b(0,12.5,8,3,10,9,OUROC,METAL);o.b(0,14,2,2,12,4,'#14100c')
F={'te_torre1':sentinela,'te_torre2':gelo,'te_torre3':veneno,'te_torre4':espinheiro,'te_torre5':trovao,'te_torre6':falcao,'te_torre7':gemeas,'te_torre8':inverno,'te_torre9':lancag,'te_torre10':praga,'te_torre11':corros,'te_muro':muro,'te_visao':visao,'te_bandeira':bandeira,'te_lab':lab,'te_oficina':oficina,'te_arvore':arvore,'pm_fogueira':fogueira,'pm_muro':pmuro,'pm_estaca':pestaca,'pm_bau':pbau}
if __name__=='__main__':
    for k in(sys.argv[1:] or F):t=time.time();o=Obra(W=130,Hh=250,D=130,raca='elfo');F[k](o);r=o.salva(k);print(k,r[0],'tri',r[1]//1024,'KB',f'{time.time()-t:.1f}s',flush=True)
