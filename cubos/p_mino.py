# construções dos minotauros: mármore claro, telhas de barro, colunas, chifres de ouro e labirintos
from p_troll import *
MA=ped(('#c8bfa8','#d4ccb6','#dfd8c4','#e9e3d2'),'#948a72');MAC=ped(('#e0d8c4','#eae3d1','#f2ecde','#faf6ea'),'#a89e86');MAL=pix(('#e4dcc8','#eee7d6','#f6f1e4'));BA=tel(('#a84a2a','#bc5832','#cc673c','#da7848'));PLA=piso(('#b0a488','#beb296','#ccc0a4','#d8cdb2'),'#8a7e64');CAP=man(('#8a8a4a','#9a9a56','#aaa862','#bab672'));PE2=man(('#a89878','#b8a888','#c6b696','#d4c6a6'),4);CARM=pix(T4('carmim'));LOU=pix((OUROE,OURO,OURO,OUROC))
N_=dict(base=PE2,par=MA,quina=MAC,marco=MAC,luz=('#ffb23e','#ffc65a','#ffe08a'),cx='#5a4a30')
def coluna(o,x,z,y,h,r=4.2,az=1):   # coluna canelada, com faixa do time
    o.b(x,z,r*2+4,r*2+4,y,3,MAC);o.c(x,z,r,y+3,h-8,lambda X,Y,Z:MAL(X,Y,Z)*np.where((np.floor(np.arctan2(Z-z,X-x)*6)%2==0),.86,1)[...,None]);az and o.c(x,z,r+.7,y+3+h*.12,max(3,h*.12),AZP);o.b(x,z,r*2+2,r*2+2,y+h-5,2,LOU,METAL);o.b(x,z,r*2+5,r*2+5,y+h-3,3,MAC);return o
def meandro(o,l,x,y,z,L,e=1):   # faixa grega azul e dourada
    o.f(l,x,y,z,-L/2,L/2,0,7*e,-.5,1,AZP)
    D=["######.","#....#.","#.##.#.","#..#.#.","##.#.##"]
    for k in range(int(L//(7*e))):
        for i,q in enumerate(D):[o.f(l,x,y,z,-L/2+(k*7+a)*e,-L/2+(k*7+a+1)*e,(5.5-i)*e,(6.5-i)*e,0,1.8,OUROC,METAL) for a,v in enumerate(q) if v=='#']
    return o
def templo(o,x,z,w,d,y,h,ht,nc=4,cela=1,az=1,emb=1):   # templo com colunas e frontão
    o.b(x,z,w+10,d+10,y,3,MAC);o.b(x,z,w+4,d+4,y+3,3,MA);yy=y+6
    for i in range(nc):[coluna(o,x-w/2+3+(w-6)*i/(nc-1),z+s*(d/2-3),yy,h) for s in(-1,1)]
    nd=max(2,int(d//18));[[coluna(o,x+s*(w/2-3),z-d/2+3+(d-6)*i/(nd),yy,h) for s in(-1,1)] for i in range(1,nd)]
    if cela:o.b(x,z-2,w-18,d-16,yy,h,MA);o.f('f',x,yy,z-2+(d-16)/2,-6,6,0,h*.72,-1,1,pix(N_['luz']),LUZ);[o.f('f',x,yy,z-2+(d-16)/2,a,b,0,h*.76,-1,2,LOU,METAL) for a,b in((-8,-6),(6,8))]
    o.b(x,z,w+4,d+4,yy+h,7,MAC);az and [meandro(o,l,x+LADO[l][0]*(w/2+2),yy+h,z+LADO[l][1]*(d/2+2),(w if l in'ft' else d)+4) for l in 'fde'];o.b(x,z,w+8,d+8,yy+h+7,2,MAC);o.duas(x,z,w+10,d+12,yy+h+9,ht,BA,CARM,'z',rec=3);o.beiral(x,z,w+10,d+12,yy+h+9,ht,'z',m=MAC);o.faixa(x,z,d*.28,w+10,yy+h+9,ht,'z')
    if emb:o.crn(x,yy+h+11,z+d/2+5,.7,'ouro' if 0 else 'osso');o.bola(x,yy+h+12,z+d/2+4,3,LOU,METAL)
    return o
def taurus(o,x,z,y=0,k=1.,m=None,luz=None):   # estátua de touro em pé, com machado
    m=m or pix(('#a89474','#b6a282','#c4b092','#d0bea0'));q=lambda a,b,w,d,yy,h,c=m,t=0:o.b(x+a*k,z+b*k,w*k,d*k,y+yy*k,h*k,c,t);q(0,0,20,16,0,6,MA);[q(s*4.5,0,6,7,6,14) for s in(-1,1)];q(0,0,16,10,19,15);q(0,1,18,11,26,8);[q(s*11,2,5,7,18,16) for s in(-1,1)];q(0,2,10,10,33,10);q(0,8,7,6,32,6,m if m is LOU else '#8e7a5c');[q(s*1.8,11.2,1.4,1,34,1.4,'#3a2c1c') for s in(-1,1)];q(0,5.2,12,1,22,1,'#8e7a5c');q(0,5.2,1,1,20,12,'#8e7a5c');q(0,6.6,8,1,30.6,1,LOU,METAL);[q(s*3,7.4,1.6,1.4,39,1.8,luz or '#4a3c28',LUZ if luz else 0) for s in(-1,1)];[traco(o.g,[(x+s*5*k,y+41*k,z+2*k),(x+s*11*k,y+42*k,z+2*k),(x+s*13*k,y+48*k,z+4*k)],2.2*k,.8*k,OURO,METAL) for s in(-1,1)]
    q(12,8,2.4,2.4,0,46,'#8a6a42');[q(12+s*5,8,7,2,34,10,LOU,METAL) for s in(-1,1)];q(0,6.4,8,1.4,14,7,AZP);return o
def vaso(o,x,z,h=12,c=0):o.c(x,z,2.6,0,h*.25,pix(PINT[0]) if 0 else BA,r2=3.4);o.c(x,z,h*.42,h*.2,h*.5,BA,r2=h*.42);o.c(x,z,h*.44,h*.4,2,(AZP,LOU)[c%2]);o.c(x,z,h*.24,h*.7,h*.2,BA);o.c(x,z,h*.34,h*.9,1.6,MAL);return o
def oliv(o,x,z,h=40,r=13):traco(o.g,[(x,0,z),(x+3,h*.35,z+1),(x-1,h*.6,z)],3.4,2.2,'#8a7454');F=fol(('#5a7a4a','#6b8a56','#7d9a64','#92ae78'));o.copa(x,h*.8,z,r,F);o.copa(x+r*.7,h*.68,z+3,r*.62,F);return o
def pira2(o,x,z,h=14):o.c(x,z,4,0,h,MAL,r2=3);o.c(x,z,4,h,4,LOU,METAL,r2=7);o.fogo(x,h+3,z,4.4,14);return o
def sede(o):
    o.n(1).chao(156,146,PLA);templo(o,0,-14,62,50,0,30,18);o.esc(0,16,30,2,3,5,MAC);[pira2(o,s*22,34) for s in(-1,1)]
    o.n(2);[(o.b(s*50,-20,24,34,0,30,MA),o.b(s*50,-20,28,38,28,4,MAC),o.duas(s*50,-20,32,42,32,12,BA,MA,'z'),o.jan('f',s*50,10,-3,9,12,N_['luz'],cx='#5a4a30')) for s in(-1,1)];[oliv(o,s*62,24) for s in(-1,1)]
    o.n(3);o.b(0,-20,50,40,45,16,MA);o.b(0,-20,56,46,58,5,MAC);meandro(o,'f',0,50,0,49);templo(o,0,-22,42,34,63,24,16,3,emb=0);[o.ban('f',s*19,46,3,1,1) if 0 else None for s in(1,)]
    o.n(4);[taurus(o,s*44,46,0,1.15,luz='#ffd23a') for s in(-1,1)];[(o.b(s*68,4,10,70,0,16,MA),o.ame(s*68,4,11,71,16,MAC,6,5)) for s in(-1,1)];[(o.b(s*66,-44,20,20,0,56,MA),o.b(s*66,-44,24,24,54,4,MAC),o.pir(s*66,-44,28,28,58,16,BA),o.cruz(s*66,-44,28,28,58,16,8)) for s in(-1,1)]
    o.n(5);[traco(o.g,[(s*8,112,-20),(s*24,116,-18),(s*32,130,-14),(s*26,146,-10)],6,1.4,OURO,METAL) for s in(-1,1)];o.b(0,-20,18,14,106,12,LOU,METAL);o.bola(0,124,-20,6,'#ffe27a',LUZ);[coluna(o,s*24,60,0,34,4.4) for s in(-1,1)];[o.fogo(s*24,34,60,4.4,14) for s in(-1,1)];o.g.livre((-16,.4,36),(16,1.9,66),lambda X,Y,Z:((np.maximum(abs(X),abs(Z-51)).astype(int)%5)<1.4)&(np.maximum(abs(X),abs(Z-51))<15),OUROC,METAL,var=0)
def garimpo(o):
    M=PE2;o.n(1).chao(140,130,CAP);[o.b(0,-34-i*4,104-i*20,52-i*8,i*14,15,M) for i in range(4)];o.veio(.93);o.f('f',0,0,-8,-11,11,0,13,-20,1,'#140f0a',0,'-');[o.b(s*13,-6,5,6,0,16,MAC) for s in(-1,1)];o.b(0,-6,34,7,14,5,MAC);o.tri(0,-4,58);o.carrinho(0,38)
    o.n(2);[o.b(x,z,12,9,0,8,MAL) for x,z in((-40,18),(-28,24))];o.b(-35,20,12,9,8,8,MAL);o.ouro(36,36,0,9,9);vaso(o,48,26)
    o.n(3)   # guincho
    [o.g.cap((42+a*10,0,4+c*8),(42,54,4),2.4,2,MT,var=0) for a in(-1,1) for c in(-1,1)];o.g.cap((42,52,4),(24,58,26),2.4,2,MT,var=0);o.b(24,26,1.4,1.4,24,34,'#c9ad74');o.b(24,26,13,11,12,12,MAL);o.solto['n3gira']=(engr(9,8,(OUROE,OURO,OUROC)),(42,22,14),None);coluna(o,-52,34,0,30)
    o.n(4);templo(o,-46,-16,30,28,0,24,12,3,emb=0);[pira2(o,s*22,26) for s in(-1,1)];o.crn(0,19,-4,1.2)
    o.n(5);o.rocha(4,-46,24,86,M,s0=44);o.veio(.74);taurus(o,2,-22,56,1.1,luz='#ffd23a');o.ouro(-22,48,0,10,12);o.ouro(48,48,0,9,10);oliv(o,60,-20,44);o.mastro(-46,-16,48,26,16)
def lar(o):
    o.n(1).chao(130,124,CAP);o.c(0,-14,24,0,40,MA,r2=20);o.c(0,-14,25,0,5,PE2);o.porta('f',0,0,9,13,20,marco=MAC,m=TB);o.jan('f',0,28,7,8,9,N_['luz'],cx='#5a4a30');o.c(0,-14,23,38,4,MAC);o.c(0,-14,27,42,20,BA,r2=2);g=G(110,110,12,55)
    for a in range(4):
        d=a*np.pi/2+.4;u=np.array((np.cos(d),np.sin(d)));v=np.array((-u[1],u[0]));g.livre((-46,-46,-2),(46,46,2),lambda X,Y,Z,u=u,v=v:(lambda p,q:((p>0)&(p<44)&(abs(q)<1.6)&(abs(Z)<2))|((p>10)&(p<44)&(q>0)&(q<12-(p-10)*.1)&(abs(Z)<1)))(X*u[0]+Y*u[1],X*v[0]+Y*v[1]),lambda X,Y,Z,u=u,v=v:np.where((abs(X*v[0]+Y*v[1])<1.6)[...,None],H('#7e5633'),np.where((np.floor((X*u[0]+Y*u[1])/8)%2<1)[...,None],AZP(X,Y,Z),pix(CREME)(X,Y,Z))),var=0)
    g.elip((0,0,2),(5,5,3),OURO,METAL);o.b(0,6,5,14,48,5,MTH);o.solto['n1gira']=(g,(0,51,16),None)
    o.n(2);[(o.b(x,z,2,2,0,10,PAL_),o.b(x,z,3,3,8,4,'#e8c050')) for x in range(-56,-30,5) for z in range(20,54,6)];o.cerca(-60,16,-60,58,10);o.cerca(-60,58,-26,58,10);[o.saco(x,z,0,5) for x,z in((22,20),(32,16),(28,26))]
    o.n(3);o.b(42,-20,34,40,0,24,MA);o.b(42,-20,38,44,22,4,MAC);o.duas(42,-20,44,50,26,16,BA,MA,'z');o.faixa(42,-20,14,44,26,16,'z');o.porta('f',42,0,0,14,18,marco=MAC,m=TB);[vaso(o,x,z,h,i) for i,(x,z,h) in enumerate(((26,40,12),(36,44,14),(46,40,10)))]
    o.n(4);oliv(o,-50,-10,44);oliv(o,58,20,38);o.c(-6,42,12,0,8,MAC,oco=3);o.c(-6,42,9,3,3,'#4aa0d8');[coluna(o,-6+s*16,42,0,24,3) for s in(-1,1)];o.b(-6,42,42,8,24,4,MAC)
    o.n(5);o.c(0,-14,12,60,12,MA);o.c(0,-14,14,70,3,MAC);o.cu(0,-14,13,73,12,LOU,METAL);o.crn(0,80,-14,1.6);templo(o,-44,-44,30,26,0,22,12,3,emb=0);[pira2(o,s*16,24,10) for s in(-1,1)];o.mastro(42,-20,42,28,16);meandro(o,'f',42,16,0,1) if 0 else 0
def loja(o):
    o.n(1).chao(140,124,PLA);TD=lis(TA,CREME,6);[coluna(o,a*28,-8+c*14,0,32,3.4) for a in(-1,1) for c in(-1,1)];o.b(0,-8,66,38,32,4,MAC);[o.b(0,-8,66-i*4,40-i*2.4,36+i,1.4,TD) for i in range(12)];o.b(0,8,48,9,0,11,MA);o.b(0,8,52,12,11,2,MAC);[vaso(o,0,0,0.1) for _ in()];[(o.c(x,8,3,13,5,BA),o.c(x,8,2,18,2,LOU,METAL)) for x in(-16,-8)];frutas(o,12,8,13,['#c84a8a','#8a3ab0','#c84a8a','#e8c84a'],4,3.4)
    o.n(2);[vaso(o,x,z,h,i) for i,(x,z,h) in enumerate(((-50,20,16),(-40,28,13),(-52,34,12)))];[o.saco(x,z,0,5,('#d8b868','#e4c87c','#eed890','#f6e4a8')) for x,z in((40,24),(50,28))];o.ouro(28,36,0,8,7)
    o.n(3);o.b(0,-42,72,30,0,38,MA);o.b(0,-42,78,36,36,5,MAC);meandro(o,'f',0,30,-27,77);o.duas(0,-42,82,42,41,18,BA,MA);o.faixa(0,-42,22,42,41,18)
    o.n(4);[o.b(a*13-46,-2+c*12,3,3,0,28,MT) for a in(-1,1) for c in(-1,1)];o.b(-46,-2,34,32,28,3,lis('#c8402c',CREME,5));o.b(-46,8,26,8,0,10,TB);frutas(o,-46,8,10,['#e8a030']*4,4);oliv(o,58,-8,42);taurus(o,56,40,0,.85)
    o.n(5);templo(o,0,-42,38,24,58,18,12,3,cela=0);o.ouro(0,-42,64,10,12);[(coluna(o,x,54,0,26,3.4),o.fogo(x,26,54,4,12)) for x in(-24,18)];o.c(-50,50,10,0,5,MAC,oco=3);o.c(-50,50,7,2,2,'#4aa0d8');vaso(o,-50,50,18,1)
def quartel(o):
    o.n(1).chao(150,136,PLA);o.b(0,-20,76,46,0,34,MA);[o.b(a*36,-20+c*21,9,9,0,34,MAC) for a in(-1,1) for c in(-1,1)];o.b(0,-20,82,52,32,5,MAC);meandro(o,'f',0,25,3,72);o.pir(0,-20,86,56,37,20,BA,topo=.35);o.cruz(0,-20,86,56,37,9,20);o.porta('f',0,0,3,18,22,marco=MAC,m=TB);[traco(o.g,[(s*34,40,8),(s*50,44,10),(s*58,58,12),(s*52,70,14)],5,1.4,PAL['osso'][3]) for s in(-1,1)]
    o.n(2);suporte(o,-48,34);boneco(o,46,40);[pira2(o,s*20,20) for s in(-1,1)]
    o.n(3);[coluna(o,x,26,0,40,4.4) for x in(-40,-14,14,40)] if 0 else 0;o.b(0,-22,50,32,46,22,MA);o.b(0,-22,56,38,66,5,MAC);[o.jan('f',q*14,52,-6,9,12,N_['luz'],cx='#5a4a30') for q in(-1,1)];o.ban('f',0,46,-5.5,11,20)
    o.n(4);[taurus(o,s*30,52,0,1.0) for s in(-1,1)];[(o.b(s*56,-30,20,28,0,48,MA),o.b(s*56,-30,24,32,46,4,MAC),o.pir(s*56,-30,28,36,50,16,BA),o.cruz(s*56,-30,28,36,50,16,8)) for s in(-1,1)]
    o.n(5);o.pir(0,-22,60,42,71,22,BA);o.cruz(0,-22,60,42,71,22,14);o.crn(0,90,-22,2.4);[o.g.livre((s*62-12 if 0 else min(s*50,s*74),0,18),(max(s*50,s*74),1,20),lambda X,Y,Z:X>1e9,MAC) for s in()];[(o.b(s*62,20,8,40,0,14,MA),o.ame(s*62,20,9,41,14,MAC,6,5)) for s in(-1,1)];o.g.livre((-9,46,-4),(9,46.5,-3),lambda X,Y,Z:X>1e9,MAC) if 0 else 0;[(coluna(o,s*12,58,0,24,3.4),o.fogo(s*12,24,58,4,12)) for s in(-1,1)]
def arcano(o):
    AR=('#8ad8ff','#c4f0ff','#f2fcff');o.n(1).chao(140,134,CAP);[pedra(o,np.cos(a)*44,-4+np.sin(a)*42,40,15,PE2) for a in np.arange(.1+np.pi*.72,np.pi*2.32,.62)];o.c(0,-4,20,0,4,MA);o.fogueira(0,-4,7,3)
    o.n(2);[(o.b((np.cos(a)*44+np.cos(a+.62)*44)/2,-4+(np.sin(a)*42+np.sin(a+.62)*42)/2,26,11,40,7,PE2)) for a in(3.5+.0,4.74)];vaso(o,-54,40,14);vaso(o,52,42,16,1)
    o.n(3)   # totens de touro
    for s in(-1,1):o.b(s*30,36,13,12,0,24,MT);o.b(s*30,36,15,14,20,4,AZP);o.b(s*30,38,12,12,24,12,PAL['couroclaro'][1]);o.b(s*30,45,7,6,24,6,PAL['couroclaro'][3]);[o.b(s*30+q*3,44.4,2,1.4,31,2,AR[0],LUZ) for q in(-1,1)];o.crn(s*30,33,38,1.1)
    o.n(4);o.g.livre((-34,.5,-38),(34,1.8,30),lambda X,Y,Z:(abs(np.hypot(X,Z+4)-30)<1.4)|((abs(X)<1.2)&(np.hypot(X,Z+4)<30))|((abs(Z+4)<1.2)&(np.hypot(X,Z+4)<30)),AR[1],LUZ);oliv(o,-60,-34,46);oliv(o,60,-30,42);[pira2(o,s*50,20,12) for s in(-1,1)];o.tenda(0,-50,18,0,34,COU) if 0 else 0
    o.n(5);o.b(0,-46,84,14,47,6,MAC) if 0 else 0;taurus(o,0,-46,47,1.25,luz='#8ad8ff') if 0 else 0;o.b(0,-52,20,20,0,48,PE2);taurus(o,0,-50,48,1.2,luz='#8ad8ff');g=G(80,20,80,10);[g.elip((np.cos(a)*28,0,np.sin(a)*28),(3,4,3),AR[1],LUZ) for a in np.arange(0,6.2,.785)];o.solto['n5helice']=(g,(0,34,-4),None);o.bola(0,36,-4,5,AR[2],LUZ);[(o.b(s*16,54,3,3,0,28,MT),o.ban('f',s*16,8,55.6,11,18)) for s in(-1,1)]
def arsenal(o):
    o.n(1).chao(150,140,PLA);o.b(-24,-24,64,44,0,34,MA);[o.b(-24+a*30,-24+c*20,8,8,0,34,MAC) for a in(-1,1) for c in(-1,1)];o.b(-24,-24,70,50,32,5,MAC);o.duas(-24,-24,76,56,37,20,BA,MA);o.faixa(-24,-24,20,56,37,20);o.f('f',-34,0,-2,-12,12,0,25,-10,3,'#1a120a',0,'-');[o.f('f',-34,0,-2,a,b,0,27,-1,3,MAC) for a,b in((-16,-12),(12,16))];o.jan('f',-4,12,-2,10,12,N_['luz'],cx='#5a4a30');[o.b(30+i*0,20+i*8,40,5,0,4,MTH) for i in range(2)]
    o.n(2)   # aríete com cabeça de touro
    [o.b(36+s*11,30,4,44,6,5,MTH) for s in(-1,1)];[o.f(l,36+LADO[l][0]*14,0,30+q,-7,7,0,14,0,3,tab(l=3)) for l in 'de' for q in(-15,15)];[o.b(36+s*11,30+q,4,4,10,24,MT) for s in(-1,1) for q in(-16,16)];o.g.cap((36,20,6),(36,20,56),5,5,MT,var=0);o.b(36,58,13,12,14,12,ACO,METAL);o.b(36,65,8,6,14,6,ACOC,METAL);[traco(o.g,[(36+s*6,24,58),(36+s*13,26,58),(36+s*16,33,62)],2.4,.8,OURO,METAL) for s in(-1,1)];[o.b(36+s*3,64.4,2,1.4,21,2,'#ff9a3a',LUZ) for s in(-1,1)]
    o.n(3);o.duas(36,30,38,52,34,14,BA,TAB,'z');o.faixa(36,30,14,38,34,14,'z');o.solto['n3gira']=(engr(12,10,(OUROE,OURO,OUROC)),(-12,48,5),None);[o.bola(x,5,z,5,PE2) for x,z in((-54,30),(-44,34),(-49,42))];o.bola(-49,13,35,5,PE2)
    o.n(4);o.b(44,-40,28,28,0,54,MA);o.b(44,-40,33,33,52,5,MAC);o.ame(44,-40,33,33,57,MAC,6,6);o.ban('f',44,22,-26,13,26);o.b(-24,-26,40,30,50,18,MA);o.b(-24,-26,46,36,66,4,MAC);[o.jan('f',-24+q*11,55,-11,8,10,N_['luz'],cx='#5a4a30') for q in(-1,1)]
    o.n(5);o.pir(-24,-26,50,40,70,20,BA);o.cruz(-24,-26,50,40,70,20,12);o.crn(-24,86,-26,2);[o.g.cap((44+s*7,58,-46),(44+s*7,70,-40),2,2,MT,var=0) for s in(-1,1)];o.g.cap((44,64,-52),(44,84,-22),2.4,1.8,MT,var=0);o.bola(44,86,-20,5,PE2);taurus(o,-56,54,0,.95);[pira2(o,x,58) for x in(-28,4)]
def colosso(o):
    o.n(1).chao(154,148,PLA);[o.b(0,-14,w,w*.82,y,8,MA if i%2==0 else MAC) for i,(w,y) in enumerate(((92,0),(74,8)))];o.esc(0,24,24,5,3,4,MAC);[o.b(s*15,-14,16,20,16,26,PE2) for s in(-1,1)];[o.b(s*15,-10,18,28,16,8,PE2) for s in(-1,1)];[[o.b(a*44,-14+c*30,4,4,0,70,MT) for a in(-1,1)] for c in(-1,1)]
    o.n(2);[o.b(0,-14+c*30,94,4,y,3,MTH) for c in(-1,) for y in(34,66)];[o.b(a*44,-14,4,62,y,3,MTH) for a in(-1,1) for y in(34,66)];o.b(0,-44,88,8,36,2,TAB);o.b(0,-14,44,26,42,20,PE2);o.b(0,-14,48,30,42,5,LOU,METAL);o.b(0,3,14,3,28,16,AZP);[o.b(x,z,12,10,0,9,PE2) for x,z in((-50,44),(-38,48),(52,40))]
    o.n(3);o.b(0,-14,54,30,60,18,PE2);[(o.b(s*35,-12,16,20,46,30,PE2),o.b(s*35,-10,18,22,46,8,LOU,METAL)) for s in(-1,1)];o.b(0,1.4,30,2,64,3,'#a89878');[o.b(a*44,-14+30,4,4,70,24,MT) for a in(-1,1)];o.b(0,16,94,4,90,3,MTH);[o.b(a*44,-44,4,4,70,24,MT) for a in(-1,1)]
    o.n(4);o.b(0,-10,28,28,78,24,PE2);o.b(0,8,18,14,78,13,PAL['bege'][2] if 'bege' in PAL else PE2);[(o.b(s*8,4.6,6,2,92,4,'#ffb23e',LUZ),o.b(s*4,15.4,3,2,82,3,'#4a3c28')) for s in(-1,1)];o.b(0,4,24,3,97,3,'#a89878');[pira2(o,s*40,44) for s in(-1,1)];taurus(o,-58,30,0,.8) if 0 else 0;[o.ban('f',s*28,0,18,1,1) if 0 else None for s in(1,)]
    o.n(5);[traco(o.g,[(s*13,98,-8),(s*30,102,-6),(s*40,118,0),(s*34,136,6)],7,1.6,OURO,METAL) for s in(-1,1)];o.b(43,14,5,5,16,84,MT);[o.g.livre((43+(0 if s>0 else -20),78,10),(43+(20 if s>0 else 0),110,18),lambda X,Y,Z,s=s:(abs(X-43)>2)&(abs(Y-94)<4+abs(X-43)*.55)&(abs(Z-14)<2.4),LOU,METAL,var=0) for s in(-1,1)];o.b(0,2,5,2,62,8,'#ffb23e',LUZ);[(coluna(o,s*24,58,0,28,3.8),o.fogo(s*24,28,58,4,13)) for s in(-1,1)];meandro(o,'f',0,1,24.6,74)
def altarh(o):
    o.n(1).chao(130,130,PLA);[o.b(0,0,w,w,y,5,MA if i%2==0 else MAC) for i,(w,y) in enumerate(((90,0),(74,5),(58,10)))];o.esc(0,29,20,5,3,4,MAC);o.b(0,-4,28,18,15,13,MAC);o.b(0,-4,32,22,28,3,LOU,METAL);meandro(o,'f',0,19,5,28);o.b(0,-4,14,13,31,13,LOU,METAL);o.b(0,4,8,7,31,7,LOU,METAL);[traco(o.g,[(s*6,41,-4),(s*15,43,-3),(s*19,52,0),(s*16,60,3)],3.4,1,PAL['osso'][3]) for s in(-1,1)];[o.b(s*4,3,2.4,1.6,39,2.4,RUB,LUZ) for s in(-1,1)]
    o.n(2);[(coluna(o,a*36,c*36,5,34),) for a in(-1,1) for c in(-1,1)];[o.fogo(s*36,39,36,4,13) for s in(-1,1)]
    o.n(3);[coluna(o,s*18,-40,5,48) for s in(-1,1)];o.b(0,-40,90,14,53,7,MAC);meandro(o,'f',0,53,-33,84);o.duas(0,-40,96,20,60,16,BA,CARM,'z');o.faixa(0,-40,20,96,60,16,'z') if 0 else 0;[coluna(o,s*36,-40,39,14,3.4,0) for s in(-1,1)]
    o.n(4);[taurus(o,s*54,10,0,1.05) for s in(-1,1)];[o.ban('f',s*28,14,-30,11,30) for s in(-1,1)];[vaso(o,x,z,14,i) for i,(x,z) in enumerate(((-24,52),(24,52)))]
    o.n(5);[traco(o.g,[(s*8,76,-40),(s*30,82,-38),(s*40,100,-34),(s*32,122,-30)],6,1.6,OURO,METAL) for s in(-1,1)];o.bola(0,96,-38,10,'#ffe27a',LUZ);g=G(90,16,90,8);[g.elip((np.cos(a)*32,0,np.sin(a)*32),(2.6,3.6,2.6),'#ffe27a',LUZ) for a in np.arange(0,6.2,.785)];o.solto['n5helice']=(g,(0,50,-4),None);[oliv(o,s*60,-34,42) for s in(-1,1)]
def torre(o):
    o.n(1).chao(80,80,PLA);o.b(0,0,42,42,0,10,PE2);o.b(0,0,34,34,10,40,MA);[o.b(a*15,c*15,7,7,10,40,MAC) for a in(-1,1) for c in(-1,1)];o.b(0,0,42,42,48,5,MAC);o.ame(0,0,42,42,53,MAC,7,6);o.porta('f',0,10,17,12,17,marco=MAC,m=TB);[o.bola(x,57,z,4.4,PE2) for x,z in((-6,4),(5,2),(0,-6))]
    o.n(2);[meandro(o,l,LADO[l][0]*17,38,LADO[l][1]*17,29) for l in 'ftde'];[o.f(l,LADO[l][0]*17,22,LADO[l][1]*17,-2,2,0,11,-1,.7,'#2a2014') for l in 'tde'];o.bola(0,65,0,4.4,PE2)
    o.n(3);[coluna(o,a*16,c*16,53,30,3) for a in(-1,1) for c in(-1,1)];o.b(0,0,44,44,83,4,MAC);o.pir(0,0,50,50,87,20,BA);o.cruz(0,0,50,50,87,20,12)
    o.n(4);[(o.b(s*28,0,18,24,0,24,MA),o.b(s*28,0,21,27,22,4,MAC),o.ame(s*28,0,21,27,26,MAC,6,5)) for s in(-1,1)];[pira2(o,s*18,28,10) for s in(-1,1)];o.crn(0,29,19,1.1)
    o.n(5);o.b(0,0,16,16,105,8,LOU,METAL);o.b(0,3,11,12,113,11,LOU,METAL);[traco(o.g,[(s*5,122,2),(s*15,124,2),(s*20,134,4),(s*17,144,6)],3.6,1,PAL['osso'][3]) for s in(-1,1)];[o.b(s*3,9.4,2.2,1.4,119,2.2,'#ff9a3a',LUZ) for s in(-1,1)];[o.ban('f',s*28,2,13.5,10,18) for s in(-1,1)];[(coluna(o,s*30,-26,0,34,3.4),o.fogo(s*30,34,-26,4,13)) for s in(-1,1)]
LABI=["###########","#...#.....#","###.#.###.#","#...#...#.#","#.#####.#.#","#.#...#.#.#","#.#.#.#.#.#","#...#...#.#","#.#######.#","#.........#","####...####"]
def labirinto(o):
    c=11;n=len(LABI);pos=[((a-(n-1)/2)*c,(i-(n-1)/2)*c-4) for i,q in enumerate(LABI) for a,v in enumerate(q) if v=='#'];o.n(1).chao(146,142,PLA);[o.b(x,z,c,c,0,12,MA) for x,z in pos];o.b(0,-4,1,1,0,1,MA)
    o.n(2);[o.b(x,z,c,c,12,7,MA) for x,z in pos];[o.b(x,z,c+1,c+1,19,3,MAC) for x,z in pos];[(coluna(o,s*20,54,0,30,3.8),o.fogo(s*20,30,54,4,12)) for s in(-1,1)]
    o.n(3);[o.b(x,z,c,c,22,2,AZP) for x,z in pos if (round(x/c)+round((z+4)/c))%2==0];o.b(0,54,52,10,30,7,MAC);meandro(o,'f',0,30,59,49);o.crn(0,38,56,1.6);[(o.b(a*(n//2)*c,(c_*(n//2))*c-4,16,16,0,38,MA),o.b(a*(n//2)*c,(c_*(n//2))*c-4,19,19,36,4,MAC)) for a in(-1,1) for c_ in(-1,)]
    o.n(4);[(o.pir(a*(n//2)*c,-(n//2)*c-4,22,22,40,16,BA),o.cruz(a*(n//2)*c,-(n//2)*c-4,22,22,40,16,7)) for a in(-1,1)];[o.fogo(x,22,z,3,9) for x,z in pos[::9]];[oliv(o,s*66,40,36,10) for s in(-1,1)];taurus(o,0,18,0,.8)
    o.n(5);o.c(0,-14,16,20,8,MAC);o.b(0,-14,26,26,20,6,MA);taurus(o,0,-14,28,1.6,LOU,'#ff5a3a');[(o.b(s*28,62,12,12,0,18,MA),taurus(o,s*28,62,18,.6)) for s in(-1,1)] if 0 else 0;[o.b(x,z,3,3,24,3,'#ffd860',LUZ) for x,z in pos[4::7]];o.b(0,58,20,3,38,14,AZP);o.des('f',0,40,59.6,EMB['mino'],{'#':(OUROC,METAL)},1.4)
def arena(o):
    def arq(r0,r1,y,h,m,a0=.62,t=0,z=-4,rz=.86):o.g.livre((-r1,y,-r1),(r1,y+h,r1),lambda X,Y,Z:(lambda q,a:(q<r1)&(q>r0)&(abs(a)>a0))(np.hypot(X,(Z-z)/rz),np.arctan2(X,Z-z)),m,t,var=0)
    o.n(1).chao(150,138,PLA);o.g.livre((-46,.5,-46),(46,2.2,42),lambda X,Y,Z:np.hypot(X,(Z+4)/.86)<45,man(('#c8a468','#d6b478','#e2c28a','#ecd09c')),var=0);arq(46,52,0,14,MA);arq(52,58,0,9,MAC);[o.b(s*30,38,10,12,0,24,MAC) for s in(-1,1)];suporte(o,0,-26,5)
    o.n(2);arq(52,60,9,12,MA);arq(52,57,0,21,MAC);[(coluna(o,s*30,38,24,14,3.4),o.fogo(s*30,38,38,4,12)) for s in(-1,1)];boneco(o,-16,4)
    o.n(3);arq(58,68,0,30,MA);arq(57,69,30,4,MAC)
    [o.g.livre((np.sin(a)*66-5,5,-4+np.cos(a)*57-5),(np.sin(a)*66+5,20,-4+np.cos(a)*57+5),lambda X,Y,Z,a=a:np.hypot(X-np.sin(a)*68,Z+4-np.cos(a)*58.5)<4,'#2a2014',0,'pinta',var=0) for a in np.arange(.9,5.5,.27)]
    o.n(4);arq(61,68,34,16,MA);arq(60,69,50,4,MAC);[(o.b(np.sin(a)*64.5,-4+np.cos(a)*55.5,3,3,54,16,MT),o.g.livre((np.sin(a)*64.5-6,57,-4+np.cos(a)*55.5-6),(np.sin(a)*64.5+6,70,-4+np.cos(a)*55.5+6),lambda X,Y,Z,a=a:abs((X-np.sin(a)*64.5)*np.sin(a)+(Z+4-np.cos(a)*55.5)*np.cos(a))<1,AZP,var=0)) for a in np.arange(1.0,5.4,.62)];o.b(0,-52,34,14,30,3,MAC) if 0 else 0
    o.n(5);templo(o,0,-52,38,20,34,22,14,3,cela=0);taurus(o,0,-52,40,.62,LOU,'#ff9a3a') if 0 else 0;taurus(o,0,6,2,1.0,LOU,'#ff9a3a');[(o.b(s*30,52,14,14,0,20,MA),taurus(o,s*30,52,20,.8)) for s in(-1,1)];[pira2(o,s*12,56,10) for s in(-1,1)]
F=dict(sede=sede,garimpo=garimpo,lar=lar,loja=loja,quartel=quartel,arcano=arcano,arsenal=arsenal,colosso=colosso,altarh=altarh,torre=torre,labirinto=labirinto,arena=arena)
if __name__=='__main__':roda('mino',F,sys.argv[1:])
