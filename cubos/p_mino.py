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
def anfora(o,x,z,k=1.,y=0):   # ânfora pintada num pedestal
    P=pix(('#8a4428','#9c5030','#ac5e3a'));o.b(x,z,18*k,18*k,y,5*k,MAC);o.b(x,z,14*k,14*k,y+5*k,9*k,MA);o.b(x,z,17*k,17*k,y+14*k,3*k,MAC);q=y+17*k
    for a,h,r,r2,m,t in((0,3,4,4,LOU,METAL),(3,11,4,10,P,0),(14,5,10,10,AZP,0),(19,8,10,5,P,0),(27,6,4,4,P,0),(33,3,6,6,LOU,METAL)):o.c(x,z,r*k,q+a*k,h*k,m,t,r2=r2*k)
    o.c(x,z,10.5*k,q+13.4*k,1.2*k,LOU,METAL);o.c(x,z,10.5*k,q+18.6*k,1.2*k,LOU,METAL);[traco(o.g,[(x+s*4*k,q+31*k,z),(x+s*11*k,q+30*k,z),(x+s*10*k,q+22*k,z)],1.5*k,1.5*k,LOU,METAL) for s in(-1,1)];return o
def torreao(o,x,z,w,h,ht=18,luz=1):   # torre quadrada de mármore com telhado de barro
    o.b(x,z,w+4,w+4,0,8,PE2);o.b(x,z,w,w,8,h-8,MA);[o.b(x+a*(w/2-2),z+c*(w/2-2),6,6,8,h-8,MAC) for a in(-1,1) for c in(-1,1)];o.b(x,z,w+6,w+6,h-4,5,MAC);o.b(x,z,w+7,w+7,h+1,1.6,LOU,METAL);meandro(o,'f',x,h-13,z+w/2,w-7) if w>20 else 0
    luz and [o.jan(l,x+LADO[l][0]*w/2,h*.45,z+LADO[l][1]*w/2,7,12,N_['luz'],cx='#5a4a30') for l in'fde'];o.pir(x,z,w+11,w+11,h+2.6,ht,BA);o.cruz(x,z,w+11,w+11,h+2.6,ht,w*.32);o.bola(x,h+ht+4,z,3,LOU,METAL);return o
def chifrao(o,x,y,z,k=1.):   # par de chifres de ouro com anéis
    for s in(-1,1):traco(o.g,[(x+s*6*k,y,z),(x+s*26*k,y+5*k,z+1),(x+s*38*k,y+22*k,z+3),(x+s*33*k,y+48*k,z+6)],6.6*k,1.5*k,OURO,METAL);[o.g.elip((x+s*a*k,y+b*k,z+1),(1.8*k,r*k,r*k),OUROC,METAL,var=0) for a,b,r in((14,2,7.2),(22,4.2,6.6))]
    return o
def solar(o,x,y,z,r):   # sol com raios de ouro
    o.bola(x,y,z,r,'#ffe27a',LUZ);[traco(o.g,[(x+np.cos(a)*r*1.25,y+np.sin(a)*r*1.25,z),(x+np.cos(a)*r*(1.85 if i%2 else 2.2),y+np.sin(a)*r*(1.85 if i%2 else 2.2),z)],r*.17,r*.05,OUROC,METAL) for i,a in enumerate(np.arange(0,6.2,.5236))];return o
def astro(o,x,y,z,r,c,e=1.5):   # esfera armilar: anéis de ouro em volta de uma estrela
    o.bola(x,y,z,r*.34,c,LUZ)
    for n in((0,1,0),(.8,.5,.33),(-.8,.5,.33)):
        n=np.array(n)/np.linalg.norm(n);o.g.livre((x-r-2,y-r-2,z-r-2),(x+r+2,y+r+2,z+r+2),lambda X,Y,Z,n=n:(abs((X-x)*n[0]+(Y-y)*n[1]+(Z-z)*n[2])<e)&(abs(np.sqrt((X-x)**2+(Y-y)**2+(Z-z)**2)-r)<e),LOU,METAL,var=0)
    return o
def labrys(o,x,z,k=1.,y=0,ouro=1):   # machado de duas lâminas, o símbolo do labirinto
    g=o.g;o.b(x,z,20*k,16*k,y,5*k,MAC);o.b(x,z,15*k,12*k,y+5*k,6*k,MA);o.b(x,z,16*k,13*k,y+10*k,2*k,LOU,METAL);o.c(x,z,2.2*k,y+12*k,40*k,MT);[o.c(x,z,3*k,y+a*k,2.4*k,LOU,METAL) for a in(14,22,30,46)];cy=y+42*k
    L=lambda X,Y,Z:(lambda u,v:(u>1.6)&(u<17-(v/12)**2*3)&(v<3.4+u**1.35*.24)&(abs(Z-z)<2.6*k*(1.15-u/20)))(abs(X-x)/k,abs(Y-cy)/k)
    g.livre((x-19*k,cy-16*k,z-3*k),(x+19*k,cy+16*k,z+3*k),L,lambda X,Y,Z:np.where((abs(X-x)/k>11.6-(abs(Y-cy)/12/k)**2*2)[...,None],pix((ACOC,'#eef3f8'))(X,Y,Z),np.where((abs(abs(X-x)/k-7)+abs(Y-cy)/k<2.6)[...,None],H('#2b62cf'),LOU(X,Y,Z) if ouro else pix((ACOE,ACO))(X,Y,Z))),METAL,var=0);g.elip((x,y+56*k,z),(2.6*k,4*k,2.6*k),OUROC,METAL,var=0);return o
def vaso(o,x,z,h=12,c=0):o.c(x,z,2.6,0,h*.25,pix(PINT[0]) if 0 else BA,r2=3.4);o.c(x,z,h*.42,h*.2,h*.5,BA,r2=h*.42);o.c(x,z,h*.44,h*.4,2,(AZP,LOU)[c%2]);o.c(x,z,h*.24,h*.7,h*.2,BA);o.c(x,z,h*.34,h*.9,1.6,MAL);return o
def oliv(o,x,z,h=40,r=13):traco(o.g,[(x,0,z),(x+3,h*.35,z+1),(x-1,h*.6,z)],3.4,2.2,'#8a7454');F=fol(('#5a7a4a','#6b8a56','#7d9a64','#92ae78'));o.copa(x,h*.8,z,r,F);o.copa(x+r*.7,h*.68,z+3,r*.62,F);return o
def pira2(o,x,z,h=14):o.c(x,z,4,0,h,MAL,r2=3);o.c(x,z,4,h,4,LOU,METAL,r2=7);o.fogo(x,h+3,z,4.4,14);return o
def sede(o):
    o.n(1).chao(156,146,PLA);templo(o,0,-14,62,50,0,30,18);o.esc(0,16,30,2,3,5,MAC);[pira2(o,s*22,34) for s in(-1,1)]
    o.n(2);[(o.b(s*50,-20,24,34,0,30,MA),o.b(s*50,-20,28,38,28,4,MAC),o.duas(s*50,-20,32,42,32,12,BA,MA,'z'),o.jan('f',s*50,10,-3,9,12,N_['luz'],cx='#5a4a30')) for s in(-1,1)];[oliv(o,s*62,24) for s in(-1,1)]
    o.n(3);o.b(0,-20,50,40,45,16,MA);o.b(0,-20,56,46,58,5,MAC);meandro(o,'f',0,50,0,49);templo(o,0,-22,42,34,63,24,16,3,emb=0);[o.ban('f',s*19,46,3,1,1) if 0 else None for s in(1,)]
    o.n(4);[anfora(o,s*48,46,.95) for s in(-1,1)];[(o.b(s*68,4,10,70,0,16,MA),o.ame(s*68,4,11,71,16,MAC,6,5)) for s in(-1,1)];[(o.b(s*66,-44,20,20,0,56,MA),o.b(s*66,-44,24,24,54,4,MAC),o.pir(s*66,-44,28,28,58,16,BA),o.cruz(s*66,-44,28,28,58,16,8)) for s in(-1,1)]
    o.n(5);[traco(o.g,[(s*8,112,-20),(s*24,116,-18),(s*32,130,-14),(s*26,146,-10)],6,1.4,OURO,METAL) for s in(-1,1)];o.b(0,-20,18,14,106,12,LOU,METAL);o.bola(0,124,-20,6,'#ffe27a',LUZ);[coluna(o,s*24,60,0,34,4.4) for s in(-1,1)];[o.fogo(s*24,34,60,4.4,14) for s in(-1,1)];o.g.livre((-16,.4,36),(16,1.9,66),lambda X,Y,Z:((np.maximum(abs(X),abs(Z-51)).astype(int)%5)<1.4)&(np.maximum(abs(X),abs(Z-51))<15),OUROC,METAL,var=0)
def garimpo(o):
    M=PE2;o.n(1).chao(140,130,CAP);[o.b(0,-34-i*4,104-i*20,52-i*8,i*14,15,M) for i in range(4)];o.veio(.93);o.f('f',0,0,-8,-11,11,0,13,-20,1,'#140f0a',0,'-');[o.b(s*13,-6,5,6,0,16,MAC) for s in(-1,1)];o.b(0,-6,34,7,14,5,MAC);o.tri(0,-4,58);o.carrinho(0,38)
    o.n(2);[o.b(x,z,12,9,0,8,MAL) for x,z in((-40,18),(-28,24))];o.b(-35,20,12,9,8,8,MAL);o.ouro(36,36,0,9,9);vaso(o,48,26)
    o.n(3)   # guincho
    [o.g.cap((42+a*10,0,4+c*8),(42,54,4),2.4,2,MT,var=0) for a in(-1,1) for c in(-1,1)];o.g.cap((42,52,4),(24,58,26),2.4,2,MT,var=0);o.b(24,26,1.4,1.4,24,34,'#c9ad74');o.b(24,26,13,11,12,12,MAL);o.solto['n3gira']=(engr(9,8,(OUROE,OURO,OUROC)),(42,22,14),None);coluna(o,-52,34,0,30)
    o.n(4);templo(o,-46,-16,30,28,0,24,12,3,emb=0);[pira2(o,s*22,26) for s in(-1,1)];o.crn(0,19,-4,1.2)
    o.n(5)   # templo no alto do morro e o veio de ouro descendo pelos degraus
    [(o.rocha(s*42,-46,19,h,M,s0=s*7+20)) for s,h in((-1,58),(1,70))];o.veio(.8);templo(o,0,-44,44,24,57,26,15,4,emb=0);o.b(0,-32,9,9,108,4,MAC);solar(o,0,121,-32,6.5)
    for i in range(4):[o.b(4+x,-8-8*i+d*.5,w,d,i*14+b,h,LOU,METAL) for x,w,d,b,h in((0,11,3,0,15),(-7,6,2.4,4,11),(8,5,2.4,0,9))] if i else o.b(21,-8,7,3,0,14.6,LOU,METAL)
    [(o.b(s*22,-28,9,9,43,26,MA),o.b(s*22,-28,11,11,67,3,LOU,METAL),o.fogo(s*22,70,-28,4.6,15)) for s in(-1,1)];o.ouro(-22,48,0,10,12);o.ouro(48,48,0,9,10);oliv(o,61,-8,40);o.mastro(-46,-16,48,26,16);[o.b(-56+i*9,54,8,11,0,6,LOU,METAL) for i in range(2)];o.b(-52,54,8,11,6,6,LOU,METAL)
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
    o.n(4);[o.b(a*13-46,-2+c*12,3,3,0,28,MT) for a in(-1,1) for c in(-1,1)];o.b(-46,-2,34,32,28,3,lis('#c8402c',CREME,5));o.b(-46,8,26,8,0,10,TB);frutas(o,-46,8,10,['#e8a030']*4,4);oliv(o,58,-8,42);vaso(o,56,42,32,1)
    o.n(5);templo(o,0,-42,46,26,56,24,15,4);o.c(0,-42,7,108,4,LOU,METAL);anfora(o,0,-42,.8,106);[torreao(o,s*54,-46,21,54,18) for s in(-1,1)];[(coluna(o,x,54,0,26,3.4),o.fogo(x,26,54,4,12)) for x in(-24,18)];o.c(-50,50,10,0,5,MAC,oco=3);o.c(-50,50,7,2,2,'#4aa0d8');vaso(o,-50,50,18,1)
def quartel(o):
    o.n(1).chao(150,136,PLA);o.b(0,-20,76,46,0,34,MA);[o.b(a*36,-20+c*21,9,9,0,34,MAC) for a in(-1,1) for c in(-1,1)];o.b(0,-20,82,52,32,5,MAC);meandro(o,'f',0,25,3,72);o.pir(0,-20,86,56,37,20,BA,topo=.35);o.cruz(0,-20,86,56,37,9,20);o.porta('f',0,0,3,18,22,marco=MAC,m=TB);[traco(o.g,[(s*34,40,8),(s*50,44,10),(s*58,58,12),(s*52,70,14)],5,1.4,PAL['osso'][3]) for s in(-1,1)]
    o.n(2);suporte(o,-48,34);boneco(o,46,40);[pira2(o,s*20,20) for s in(-1,1)]
    o.n(3);[coluna(o,x,26,0,40,4.4) for x in(-40,-14,14,40)] if 0 else 0;o.b(0,-22,50,32,46,22,MA);o.b(0,-22,56,38,66,5,MAC);[o.jan('f',q*14,52,-6,9,12,N_['luz'],cx='#5a4a30') for q in(-1,1)];o.ban('f',0,46,-5.5,11,20)
    o.n(4);[labrys(o,s*32,52,.85) for s in(-1,1)];[(o.b(s*56,-30,20,28,0,48,MA),o.b(s*56,-30,24,32,46,4,MAC),o.pir(s*56,-30,28,36,50,16,BA),o.cruz(s*56,-30,28,36,50,16,8)) for s in(-1,1)]
    o.n(5);o.b(0,-22,44,28,71,22,MA);[o.b(s*20,-22+c*12,7,7,71,22,MAC) for s in(-1,1) for c in(-1,1)];meandro(o,'f',0,83,-7.6,35);[o.jan('f',q*10,71,-8,8,10,N_['luz'],cx='#5a4a30') for q in(-1,1)];o.b(0,-22,52,36,92,4,MAC);o.b(0,-22,53,37,96,1.6,LOU,METAL);o.pir(0,-22,60,44,97,24,BA);o.cruz(0,-22,60,44,97,24,14);o.crn(0,116,-22,2.6);[torreao(o,s*60,8,17,40,14,0) for s in(-1,1)];[o.g.livre((s*62-12 if 0 else min(s*50,s*74),0,18),(max(s*50,s*74),1,20),lambda X,Y,Z:X>1e9,MAC) for s in()];[(o.b(s*62,20,8,40,0,14,MA),o.ame(s*62,20,9,41,14,MAC,6,5)) for s in(-1,1)];o.g.livre((-9,46,-4),(9,46.5,-3),lambda X,Y,Z:X>1e9,MAC) if 0 else 0;[(coluna(o,s*12,58,0,24,3.4),o.fogo(s*12,24,58,4,12)) for s in(-1,1)]
def arcano(o):
    AR=('#8ad8ff','#c4f0ff','#f2fcff');o.n(1).chao(140,134,CAP);[pedra(o,np.cos(a)*44,-4+np.sin(a)*42,40,15,PE2) for a in np.arange(.1+np.pi*.72,np.pi*2.32,.62)];o.c(0,-4,20,0,4,MA);o.fogueira(0,-4,7,3)
    o.n(2);[(o.b((np.cos(a)*44+np.cos(a+.62)*44)/2,-4+(np.sin(a)*42+np.sin(a+.62)*42)/2,26,11,40,7,PE2)) for a in(3.5+.0,4.74)];vaso(o,-54,40,14);vaso(o,52,42,16,1)
    o.n(3)   # pedras de runa com luz em cima
    [(o.b(s*30,37,15,14,0,4,MAC),o.b(s*30,37,10,10,4,18,PE2),o.b(s*30,37,14,13,22,3,MAC),o.runa('f',s*30,8,42.6,k,AR[0],e=1.3),o.bola(s*30,30,37,4.6,AR[1],LUZ)) for s,k in((-1,'S'),(1,'Y'))]
    o.n(4);o.g.livre((-34,.5,-38),(34,1.8,30),lambda X,Y,Z:(abs(np.hypot(X,Z+4)-30)<1.4)|((abs(X)<1.2)&(np.hypot(X,Z+4)<30))|((abs(Z+4)<1.2)&(np.hypot(X,Z+4)<30)),AR[1],LUZ);oliv(o,-60,-34,46);oliv(o,60,-30,42);[pira2(o,s*50,20,12) for s in(-1,1)];o.tenda(0,-50,18,0,34,COU) if 0 else 0
    o.n(5);Z=-44   # observatório: torre redonda com colunas e a esfera dos céus no alto
    o.c(0,Z,27,0,8,PE2);o.c(0,Z,24,8,38,MA);o.c(0,Z,27,44,5,MAC);o.c(0,Z,27.8,48,2,LOU,METAL);o.porta('f',0,8,Z+23.4,13,22,marco=MAC,m=TB);[o.runa('f',x,36,Z+23.6-abs(x)*.16,k,AR[0],e=1.1) for x,k in((-9,'S'),(0,'Y'),(9,'T'))]
    [coluna(o,np.cos(a)*21,Z+np.sin(a)*21,50,32,3.4) for a in np.arange(0,6.2,.785)];o.c(0,Z,13,50,32,MA);[o.b(np.cos(a)*13,Z+np.sin(a)*13,6,6,54,20,AR[1],LUZ) for a in(np.pi/2,.4,np.pi-.4)];o.c(0,Z,27,82,6,MAC);o.c(0,Z,27.8,84,2.4,LOU,METAL);o.c(0,Z,27,88,12,BA,r2=10);o.c(0,Z,27.4,90,4,AZP,r2=21.6);o.c(0,Z,10,99,5,LOU,METAL,r2=6)
    astro(o,0,128,Z,25,AR[1],2.1);g=G(80,20,80,10);[g.elip((np.cos(a)*28,0,np.sin(a)*28),(3,4,3),AR[1],LUZ) for a in np.arange(0,6.2,.785)];o.solto['n5helice']=(g,(0,34,-4),None);o.bola(0,30,2,4.6,AR[2],LUZ);[(o.b(s*16,54,3,3,0,28,MT),o.ban('f',s*16,8,55.6,11,18)) for s in(-1,1)];[(o.b(s*58,2,13,12,0,44,PE2),o.b(s*58,2,15,14,40,5,LOU,METAL),o.runa('f',s*58,16,8.4,k,AR[0],e=1.9)) for s,k in((-1,'T'),(1,'X'))]
def arsenal(o):
    o.n(1).chao(150,140,PLA);o.b(-24,-24,64,44,0,34,MA);[o.b(-24+a*30,-24+c*20,8,8,0,34,MAC) for a in(-1,1) for c in(-1,1)];o.b(-24,-24,70,50,32,5,MAC);o.duas(-24,-24,76,56,37,20,BA,MA);o.faixa(-24,-24,20,56,37,20);o.f('f',-34,0,-2,-12,12,0,25,-10,3,'#1a120a',0,'-');[o.f('f',-34,0,-2,a,b,0,27,-1,3,MAC) for a,b in((-16,-12),(12,16))];o.jan('f',-4,12,-2,10,12,N_['luz'],cx='#5a4a30');[o.b(30+i*0,20+i*8,40,5,0,4,MTH) for i in range(2)]
    o.n(2);pecas(o,35,30,'#7e5633')
    o.n(3);o.duas(36,30,38,52,34,14,BA,TAB,'z');o.faixa(36,30,14,38,34,14,'z');o.solto['n3gira']=(engr(12,10,(OUROE,OURO,OUROC)),(-12,48,5),None);[o.bola(x,5,z,5,PE2) for x,z in((-54,30),(-44,34),(-49,42))];o.bola(-49,13,35,5,PE2)
    o.n(4);o.b(44,-40,28,28,0,54,MA);o.b(44,-40,33,33,52,5,MAC);o.ame(44,-40,33,33,57,MAC,6,6);o.ban('f',44,22,-26,13,26);o.b(-24,-26,40,30,50,18,MA);o.b(-24,-26,46,36,66,4,MAC);[o.jan('f',-24+q*11,55,-11,8,10,N_['luz'],cx='#5a4a30') for q in(-1,1)]
    o.n(5);o.b(-24,-26,36,26,70,20,MA);[o.b(-24+a*16,-26+c*11,6,6,70,20,MAC) for a in(-1,1) for c in(-1,1)];meandro(o,'f',-24,80,-12.6,28);o.b(-24,-26,44,34,88,4,MAC);o.b(-24,-26,45,35,92,1.6,LOU,METAL);o.pir(-24,-26,50,40,93,24,BA);o.cruz(-24,-26,50,40,93,24,12);o.mastro(-24,-26,114,26,18);torreao(o,-64,-44,20,66,18);torreao(o,-62,16,16,38,14,0);o.b(8,-46,13,13,40,56,PE2);o.b(8,-46,17,17,92,5,MAC);o.fogo(8,97,-46,6,20);[o.g.cap((44+s*7,58,-46),(44+s*7,70,-40),2,2,MT,var=0) for s in(-1,1)];o.g.cap((44,64,-52),(44,84,-22),2.4,1.8,MT,var=0);o.bola(44,86,-20,5,PE2);anfora(o,-60,54,.7);[pira2(o,x,58) for x in(-28,4)]
def colosso(o):   # o escudo e as lanças do Colosso num pedestal, peça por peça
    PB=ped(('#a89878','#b6a686','#c4b494','#d2c4a6'),'#8a7a5c');g=o.g;cy=66;Z0=-22
    disco=lambda r0,r1,z0,z1,m,t=0:o.g.livre((-r1-1,cy-r1-1,Z0+z0),(r1+1,cy+r1+1,Z0+z1),lambda X,Y,Z:(lambda q:(q<r1)&(q>=r0))(np.hypot(X,Y-cy)),m,t,var=0)
    o.n(1).chao(154,148,PLA);[o.b(0,-14,w,w*.82,y,8,MA if i%2==0 else MAC) for i,(w,y) in enumerate(((96,0),(78,8)))];o.esc(0,26,24,5,3,4,MAC);o.b(0,-20,56,40,16,14,PB);o.b(0,-20,60,44,28,4,MAC);[o.b(x,z,12,10,0,9,PE2) for x,z in((-54,42),(-42,50),(54,38))];o.b(-52,44,10,9,9,8,PE2)
    o.n(2);meandro(o,'f',0,18,0,53);o.b(0,Z0,44,16,32,7,MAC);disco(0,36,-4,3,PE2);disco(31,36,3,5,MAC);[coluna(o,s*44,16,0,34,4) for s in(-1,1)]   # primeiro, só a pedra
    o.n(3);disco(0,31,3,5,met('cobre',9),METAL);disco(31,36.6,-4.4,6,LOU,METAL)
    o.g.livre((-37,cy-37,Z0+4),(37,cy+37,Z0+6),lambda X,Y,Z:(lambda r,a:(r<29)&(r>14)&(np.floor(a*8/np.pi)%2==0))(np.hypot(X,Y-cy),np.arctan2(Y-cy,X)+np.pi),AZP,var=0)
    o.n(4)   # as duas lanças cruzadas atrás e os fogos
    for s in(-1,1):
        A=np.array((s*58,14,Z0-9+s*2));B=np.array((-s*62,112,Z0-9+s*2));u=(B-A)/np.linalg.norm(B-A);o.g.cap(A,B,2.8,2.8,MT,var=0);[o.g.cap(A+(B-A)*t,A+(B-A)*t+u*4,4,4,LOU,METAL,var=0) for t in(.06,.78,.95)]
        o.g.livre((min(B[0],B[0]-s*32)-6,104,B[2]-3),(max(B[0],B[0]-s*32)+6,146,B[2]+3),lambda X,Y,Z,B=B,u=u:(lambda p,q:(p>0)&(p<30)&(abs(q)<np.minimum(1.5+p*1.1,(30-p)*.42)))((X-B[0])*u[0]+(Y-B[1])*u[1],(X-B[0])*u[1]-(Y-B[1])*u[0]),pix((ACO,ACOC,'#eef3f8')),METAL,var=0)
    [torreao(o,s*58,-50,20,58,16) for s in(-1,1)]
    [o.fogo(s*44,34,16,4.4,14) for s in(-1,1)];[o.ban('f',s*36,10,18.4,12,20) if 0 else pira2(o,s*22,46,10) for s in(-1,1)]
    o.n(5);o.g.livre((-16,cy-16,Z0+5),(16,cy+16,Z0+12),lambda X,Y,Z:(X/15)**2+((Y-cy)/15)**2+((Z-Z0-4)/8)**2<1,LOU,METAL,var=0);o.g.livre((-8,cy-8,Z0+9),(8,cy+8,Z0+15),lambda X,Y,Z:(X/7)**2+((Y-cy)/7)**2+((Z-Z0-9)/5)**2<1,'#ffe27a',LUZ,var=0);[o.bola(np.cos(a)*33.6,cy+np.sin(a)*33.6,Z0+6,2.2,OUROC,METAL) for a in np.arange(0,6.2,.5236)];chifrao(o,0,104,Z0,1.05);solar(o,0,132,Z0+2,9);o.b(0,-46,92,16,0,62,MA);o.b(0,-46,96,20,60,5,MAC);meandro(o,'f',0,52,-37.6,88);o.ame(0,-46,94,18,65,MAC,7,6);[(torreao(o,s*60,52,15,30,13,0)) for s in(-1,1)];meandro(o,'f',0,1,25.6,77)
def altarh(o):
    o.n(1).chao(130,130,PLA);[o.b(0,0,w,w,y,5,MA if i%2==0 else MAC) for i,(w,y) in enumerate(((90,0),(74,5),(58,10)))];o.esc(0,29,20,5,3,4,MAC);o.b(0,-4,28,18,15,13,MAC);o.b(0,-4,32,22,28,3,LOU,METAL);meandro(o,'f',0,19,5,28);o.b(0,-4,14,13,31,13,LOU,METAL);o.b(0,4,8,7,31,7,LOU,METAL);[traco(o.g,[(s*6,41,-4),(s*15,43,-3),(s*19,52,0),(s*16,60,3)],3.4,1,PAL['osso'][3]) for s in(-1,1)];[o.b(s*4,3,2.4,1.6,39,2.4,RUB,LUZ) for s in(-1,1)]
    o.n(2);[(coluna(o,a*36,c*36,5,34),) for a in(-1,1) for c in(-1,1)];[o.fogo(s*36,39,36,4,13) for s in(-1,1)]
    o.n(3);[coluna(o,s*18,-40,5,48) for s in(-1,1)];o.b(0,-40,90,14,53,7,MAC);meandro(o,'f',0,53,-33,84);o.duas(0,-40,96,20,60,16,BA,CARM,'z');o.faixa(0,-40,20,96,60,16,'z') if 0 else 0;[coluna(o,s*36,-40,39,14,3.4,0) for s in(-1,1)]
    o.n(4);[(o.c(s*54,10,8,0,4,MAC),o.c(s*54,10,3.4,4,24,LOU,METAL),o.c(s*54,10,4,28,6,LOU,METAL,r2=11),o.fogo(s*54,33,10,7,20)) for s in(-1,1)];[o.ban('f',s*28,14,-30,11,30) for s in(-1,1)];[vaso(o,x,z,14,i) for i,(x,z) in enumerate(((-24,52),(24,52)))]
    o.n(5);o.b(0,-40,62,22,60,30,MA);[o.b(s*29,-40,8,24,60,30,MAC) for s in(-1,1)];o.b(0,-40,70,28,88,5,MAC);o.b(0,-40,71,29,93,1.8,LOU,METAL);meandro(o,'f',0,79,-28.6,49);o.b(0,-40,44,20,94,7,MAC);chifrao(o,0,104,-40,1.15);solar(o,0,132,-38,11)
    [torreao(o,s*55,-44,21,64,18) for s in(-1,1)];g=G(90,16,90,8);[g.elip((np.cos(a)*32,0,np.sin(a)*32),(2.6,3.6,2.6),'#ffe27a',LUZ) for a in np.arange(0,6.2,.785)];o.solto['n5helice']=(g,(0,50,-4),None);[oliv(o,s*58,48,34,10) for s in(-1,1)]
def torre(o):
    o.n(1).chao(80,80,PLA);o.b(0,0,42,42,0,10,PE2);o.b(0,0,34,34,10,40,MA);[o.b(a*15,c*15,7,7,10,40,MAC) for a in(-1,1) for c in(-1,1)];o.b(0,0,42,42,48,5,MAC);o.ame(0,0,42,42,53,MAC,7,6);o.porta('f',0,10,17,12,17,marco=MAC,m=TB);[o.bola(x,57,z,4.4,PE2) for x,z in((-6,4),(5,2),(0,-6))]
    o.n(2);[meandro(o,l,LADO[l][0]*17,38,LADO[l][1]*17,29) for l in 'ftde'];[o.f(l,LADO[l][0]*17,22,LADO[l][1]*17,-2,2,0,11,-1,.7,'#2a2014') for l in 'tde'];o.bola(0,65,0,4.4,PE2)
    o.n(3);[coluna(o,a*16,c*16,53,30,3) for a in(-1,1) for c in(-1,1)];o.b(0,0,44,44,83,4,MAC);o.pir(0,0,50,50,87,20,BA);o.cruz(0,0,50,50,87,20,12)
    o.n(4);[(o.b(s*28,0,18,24,0,24,MA),o.b(s*28,0,21,27,22,4,MAC),o.ame(s*28,0,21,27,26,MAC,6,5)) for s in(-1,1)];[pira2(o,s*18,28,10) for s in(-1,1)];o.crn(0,29,19,1.1)
    o.n(5);o.b(0,0,16,16,104,5,MAC);o.c(0,0,6,109,7,LOU,METAL,r2=13);o.c(0,0,13.6,116,2,LOU,METAL,oco=3);o.fogo(0,117,0,10,30);chifrao(o,0,106,0,.78);[(o.b(a*31,c*27,13,13,0,46,MA),o.b(a*31,c*27,16,16,44,4,MAC),o.b(a*31,c*27,16.6,16.6,48,1.4,LOU,METAL),o.pir(a*31,c*27,20,20,49,15,BA),o.cruz(a*31,c*27,20,20,49,15,6),o.bola(a*31,65,c*27,2.4,LOU,METAL)) for a in(-1,1) for c in(-1,1)];[meandro(o,'f',s*31,36,33.6,7) for s in(-1,1)];o.b(0,0,46,46,80,3,LOU,METAL);[o.ban('f',s*28,2,13.5,10,18) for s in(-1,1)];[(coluna(o,s*30,-26,0,34,3.4),o.fogo(s*30,34,-26,4,13)) for s in(-1,1)]
LABI=["###########","#...#.....#","###.#.###.#","#...#...#.#","#.#####.#.#","#.#...#.#.#","#.#.#.#.#.#","#...#...#.#","#.#######.#","#.........#","####...####"]
def labirinto(o):
    c=11;n=len(LABI);pos=[((a-(n-1)/2)*c,(i-(n-1)/2)*c-4) for i,q in enumerate(LABI) for a,v in enumerate(q) if v=='#'];o.n(1).chao(146,142,PLA);[o.b(x,z,c,c,0,12,MA) for x,z in pos];o.b(0,-4,1,1,0,1,MA)
    o.n(2);[o.b(x,z,c,c,12,7,MA) for x,z in pos];[o.b(x,z,c+1,c+1,19,3,MAC) for x,z in pos];[(coluna(o,s*20,54,0,30,3.8),o.fogo(s*20,30,54,4,12)) for s in(-1,1)]
    o.n(3);[o.b(x,z,c,c,22,2,AZP) for x,z in pos if (round(x/c)+round((z+4)/c))%2==0];o.b(0,54,52,10,30,7,MAC);meandro(o,'f',0,30,59,49);o.crn(0,38,56,1.6);[(o.b(a*(n//2)*c,(c_*(n//2))*c-4,16,16,0,38,MA),o.b(a*(n//2)*c,(c_*(n//2))*c-4,19,19,36,4,MAC)) for a in(-1,1) for c_ in(-1,)]
    o.n(4);[(o.pir(a*(n//2)*c,-(n//2)*c-4,22,22,40,16,BA),o.cruz(a*(n//2)*c,-(n//2)*c-4,22,22,40,16,7)) for a in(-1,1)];[o.fogo(x,22,z,3,9) for x,z in pos[::9]];[oliv(o,s*66,40,36,10) for s in(-1,1)]
    o.n(5);Z=-16   # no meio do labirinto, a pirâmide de andares com a rotunda de cúpula azul no alto
    for w,y,h in((70,16,17),(54,33,15),(38,48,13)):
        o.b(0,Z,w,w,y,h,MA);[o.b(a*(w/2-3),Z+c*(w/2-3),7.6,7.6,y,h,MAC) for a in(-1,1) for c in(-1,1)];o.b(0,Z,w+4,w+4,y+h-4,4,MAC);o.b(0,Z,w+4.6,w+4.6,y+h-1.4,1,LOU,METAL)
        for l in'fde':[(o.f(l,LADO[l][0]*w/2,y,Z+LADO[l][1]*w/2,q-4,q+4,0,h-5,-1,.8,MAC),o.f(l,LADO[l][0]*w/2,y,Z+LADO[l][1]*w/2,q-2.6,q+2.6,0,h-6.4,-.4,1.4,pix(N_['luz']),LUZ)) for q in((-w*.31,w*.31) if l=='f' else (-w*.25,w*.25))]
    for k in range(15):o.b(0,Z+18+(15-k)*1.75,15,3,16,3+k*3,MAL if k%2 else MAC)
    [o.b(s*9.4,Z+18+j*8.2,4,8.4,16,46-j*13,MA) for s in(-1,1) for j in range(4)];[o.b(s*9.4,Z+18+j*8.2,5,9,62-j*13,2,LOU,METAL) for s in(-1,1) for j in range(4)]
    o.c(0,Z,18,61,4,MAC);[coluna(o,np.cos(a)*14,Z+np.sin(a)*14,65,26,3) for a in np.arange(np.pi/8,6.3,np.pi/4)];o.bola(0,78,Z,7.5,'#ffe27a',LUZ);o.c(0,Z,5,65,6,LOU,METAL);o.c(0,Z,19,91,5,MAC);o.c(0,Z,19.7,93,1.8,LOU,METAL);o.cu(0,Z,17.6,96,17,AZT);[o.g.livre((-18,96,Z-18),(18,114,Z+18),lambda X,Y,Z_:(lambda q:(q<1.06)&(q>.9)&(abs(np.sin(np.arctan2(Z_-Z,X)*4))*np.hypot(X,Z_-Z)<1.6))((X/17.6)**2+((Z_-Z)/17.6)**2+((Y-96)/17)**2),LOU,METAL,var=0)];o.c(0,Z,3.6,112,4,LOU,METAL);o.bola(0,119,Z,3.4,LOU,METAL)
    [(coluna(o,a*29,Z+c*29,33,15,2.6),o.fogo(a*29,48,Z+c*29,4,12)) for a in(-1,1) for c in(-1,1)];[torreao(o,s*56,52,19,40,16,0) for s in(-1,1)];[o.b(x,z,3,3,24,3,'#ffd860',LUZ) for x,z in pos[4::7]];o.b(0,58,20,3,38,14,AZP);o.des('f',0,40,59.6,EMB['mino'],{'#':(OUROC,METAL)},1.4)
def arena(o):
    def arq(r0,r1,y,h,m,t=0,a0=.62,z=-4,rz=.86):o.g.livre((-r1,y,-r1),(r1,y+h,r1),lambda X,Y,Z:(lambda q,a:(q<r1)&(q>r0)&(abs(a)>a0))(np.hypot(X,(Z-z)/rz),np.arctan2(X,Z-z)),m,t,var=0)
    o.n(1).chao(150,138,PLA);o.g.livre((-46,.5,-46),(46,2.2,42),lambda X,Y,Z:np.hypot(X,(Z+4)/.86)<45,man(('#c8a468','#d6b478','#e2c28a','#ecd09c')),var=0);arq(46,52,0,14,MA);arq(52,58,0,9,MAC);[o.b(s*30,38,10,12,0,24,MAC) for s in(-1,1)];suporte(o,0,-26,5)
    o.n(2);arq(52,60,9,12,MA);arq(52,57,0,21,MAC);[(coluna(o,s*30,38,24,14,3.4),o.fogo(s*30,38,38,4,12)) for s in(-1,1)];boneco(o,-16,4)
    o.n(3);arq(58,68,0,30,MA);arq(57,69,30,4,MAC)
    [o.g.livre((np.sin(a)*66-5,5,-4+np.cos(a)*57-5),(np.sin(a)*66+5,20,-4+np.cos(a)*57+5),lambda X,Y,Z,a=a:np.hypot(X-np.sin(a)*68,Z+4-np.cos(a)*58.5)<4,'#2a2014',0,'pinta',var=0) for a in np.arange(.9,5.5,.27)]
    o.n(4);arq(61,68,34,16,MA);arq(60,69,50,4,MAC);[(o.b(np.sin(a)*64.5,-4+np.cos(a)*55.5,3,3,54,16,MT),o.g.livre((np.sin(a)*64.5-6,57,-4+np.cos(a)*55.5-6),(np.sin(a)*64.5+6,70,-4+np.cos(a)*55.5+6),lambda X,Y,Z,a=a:abs((X-np.sin(a)*64.5)*np.sin(a)+(Z+4-np.cos(a)*55.5)*np.cos(a))<1,AZP,var=0)) for a in np.arange(1.0,5.4,.62)];o.b(0,-52,34,14,30,3,MAC) if 0 else 0
    o.n(5);templo(o,0,-52,38,20,34,22,14,3,cela=0);[torreao(o,s*36,50,23,58,20) for s in(-1,1)];o.b(0,50,52,13,36,10,MAC);meandro(o,'f',0,37.6,56.6,49);o.b(0,50,54,15,46,2,LOU,METAL);o.b(0,50,26,12,48,8,MA);o.c(0,50,5,56,7,LOU,METAL,r2=11);o.fogo(0,62,50,8,24);arq(60.4,69,54,2,LOU,METAL);o.b(0,-50,9,9,84,4,MAC);solar(o,0,98,-50,7);[torreao(o,s*64,-40,17,66,16) for s in(-1,1)];[pira2(o,s*12,56,10) for s in(-1,1)]
F=dict(sede=sede,garimpo=garimpo,lar=lar,loja=loja,quartel=quartel,arcano=arcano,arsenal=arsenal,colosso=colosso,altarh=altarh,torre=torre,labirinto=labirinto,arena=arena)
if __name__=='__main__':roda('mino',F,sys.argv[1:])
