# construções dos mortos-vivos: pedra negra em agulhas, ossos, neve suja e chama fria
from p_anao import *
NE=ped(('#3a3646','#454153','#504c60','#5d596e'),'#211e2b');NEC=ped(('#6a6680','#77738e','#85819c','#9490aa'),'#3d394c');ROX=tel(('#3a2456','#472d68','#553878','#644488'));TUM=man(('#3e3a48','#494554','#555160','#625e6c'));FRI=('#58d8ff','#9aeeff','#e0fbff');VE=('#4ae08a','#8cf5b0','#d8ffe4');GEL=pix(('#a8d8ee','#c4e8f6','#e4f7ff'));PN=piso(('#474352','#524e5e','#5e5a6a','#6a6676'),'#2b2836');MAD=tro(0,('#2c2630','#38303c','#443b48','#514656'));MADH=tro(1,('#2c2630','#38303c','#443b48','#514656'))
M_=dict(base=NE,par=NE,quina=NEC,marco=NEC,luz=FRI,cx='#1c1826',pm=tab(('#2c2630','#38303c','#443b48','#514656'),4,1))
def agulha(o,x,z,w,y,h,ht,luz=FRI,az=1,oit=0):   # torre fina com telhado em agulha
    o.b(x,z,w+6,w+6,y-1 if y<2 else y,7,NE);o.b(x,z,w,w,y,h,NE);[o.b(x+a*(w/2-1),z+c*(w/2-1),4,4,y,h+7,NEC) for a in(-1,1) for c in(-1,1)];[o.c(x+a*(w/2-1),z+c*(w/2-1),2.6,y+h+7,8,NEC,r2=.5) for a in(-1,1) for c in(-1,1)];o.b(x,z,w+5,w+5,y+h-2,4,NEC);o.pir(x,z,w+3,w+3,y+h+2,ht,ROX,p=1.25);az and o.cruz(x,z,w+3,w+3,y+h+2,ht*.8,max(4,w*.26),p=1.25)
    [(o.f(l,x+LADO[l][0]*w/2,y+h*.45,z+LADO[l][1]*w/2,-2.5,2.5,0,h*.28,-1,1,pix(luz),LUZ),o.f(l,x+LADO[l][0]*w/2,y+h*.45+h*.28,z+LADO[l][1]*w/2,-1,1,0,3,-1,1,pix(luz),LUZ)) for l in 'ftde'];o.b(x,z,2,2,y+h+ht,8,NEC);return o
def lapide(o,x,z,h=13,k=0):o.b(x,z,9,4,0,h,NEC);o.b(x,z,6,4,h,2,NEC);o.f('f',x,0,z+2,-1,1,4,h-2,-.5,.6,'#2a2634');o.f('f',x,0,z+2,-3,3,h-6,h-4,-.5,.6,'#2a2634');k and o.mato(x+3,z+5,4,4,('#4a5a4a','#586a54','#66785e','#748868'));return o
def grade(o,x0,z0,x1,z1,h=16):   # grade de ferro com pontas
    L=np.hypot(x1-x0,z1-z0);n=max(1,int(L//5));[(o.b(x0+(x1-x0)*i/n,z0+(z1-z0)*i/n,1.6,1.6,0,h,'#2a2832',METAL),o.b(x0+(x1-x0)*i/n,z0+(z1-z0)*i/n,3,3,h-3,2,'#4a4858',METAL)) for i in range(n+1)];[o.g.cap((x0,q,z0),(x1,q,z1),.9,.9,'#34323e',METAL,var=0) for q in(4,h-5)];return o
def morta(o,x,z,h=44,s=1):   # árvore seca
    P=pix(('#2e2830','#3a333c','#463e48'));traco(o.g,[(x,0,z),(x+2*s,h*.4,z),(x-2*s,h*.62,z)],3.4,2.4,'#3a333c');[traco(o.g,[(x+a*s,h*b,z),(x+c*s,h*d,z+e),(x+f_*s,h*g_,z+e*1.6)],1.8,.8,'#453c48') for a,b,c,d,e,f_,g_ in((1,.4,12,.62,3,17,.86),(-1,.6,-11,.78,-3,-13,1.),(-1,.6,3,.86,4,7,1.08),(1,.3,-10,.46,4,-17,.6))];return o
def vela(o,x,z,y=0,h=6):o.b(x,z,3,3,y,h,'#e8dcc0');o.b(x,z,1.6,1.6,y+h,3,'#8ae8ff',LUZ);return o
def tocha(o,x,z,h=20,y=0):o.b(x,z,6,6,y,3,NEC);o.b(x,z,3,3,y,h,MAD);o.b(x,z,8,8,y+h,4,'#34323e',METAL);o.fogo(x,y+h+4,z,3.6,12,FA);return o
def sede(o):
    o.n(1).chao(150,146,PN);o.casa(0,-10,56,48,0,38,M_,nj=2);o.pir(0,-10,68,60,38,34,ROX,p=1.3);o.cruz(0,-10,68,60,38,34,16,p=1.3);o.cav(0,30,17,2.6,FRI[1]);[o.ban('f',s*21,6,14,10,24) for s in(-1,1)];[tocha(o,s*20,34) for s in(-1,1)]
    o.n(2);agulha(o,-44,-30,20,0,54,42);agulha(o,44,-30,20,0,54,42);[lapide(o,x,48) for x in(-46,-32)]
    o.n(3);agulha(o,0,-20,34,36,44,50);o.ban('f',0,48,-2,13,24);[o.b(s*36,6,16,34,0,26,NE) for s in(-1,1)];[o.ame(s*36,6,17,35,26,NEC,5,6) for s in(-1,1)]
    o.n(4);[agulha(o,s*62,26,16,0,44,34) for s in(-1,1)];[o.b(s*40,48,36,7,0,20,NE) for s in(-1,1)];[o.ame(s*40,48,36,8,20,NEC,5,5) for s in(-1,1)];[(o.b(s*17,48,10,10,0,34,NEC),o.c(s*17,48,6,34,14,ROX,r2=.6)) for s in(-1,1)];o.cav(0,30,50,3,FRI[1]);o.b(0,48,26,6,30,5,NEC)
    o.n(5);[agulha(o,a*22,-20+c*18,11,78-10,34,34,az=0) for a in(-1,1) for c in(-1,1)];agulha(o,0,-20,18,96,28,52);g=G(30,30,30,15);g.livre((-9,-13,-9),(9,13,9),lambda X,Y,Z:abs(X)+abs(Z)<np.minimum(8,np.minimum(Y+13,13-Y)*.8),pix(FRI),LUZ,var=0);o.solto['n5helice']=(g,(0,62,60),None) if 0 else None;o.solto.pop('n5helice',0);[tocha(o,s*28,60,16) for s in(-1,1)];[o.cris(x,z,0,24,FRI,s0=x) for x,z in((-66,58),(66,58))]
def garimpo(o):
    o.n(1).chao(140,130,TUM);rochedo(o,TUM);o.veio(.92);costela(o,0,2,40,40,3,8);o.cav(0,40,20,2.8,FRI[1]);o.tri(0,16,60);o.carrinho(0,46)
    o.n(2);tocha(o,-26,30);tocha(o,26,30);o.ouro(38,46,0,9,9);morta(o,-50,24)
    o.n(3);[(o.cris(x,z,0,h,FRI,s0=x)) for x,z,h in((-38,50,18),(52,24,24),(-60,-6,20))];o.c(44,34,1,0,1,'#222') if 0 else 0;[lapide(o,x,z) for x,z in((-20,54),(24,56))]
    o.n(4);agulha(o,42,-10,20,0,46,34);[o.b(-44+s*10,-4,4,4,0,60,MAD) for s in(-1,1)];o.b(-44,-4,30,5,56,5,MADH);o.b(-44,-4,1.6,1.6,30,28,'#8a8478');o.b(-44,-4,11,11,20,10,met('ferro',9),METAL);o.ouro(-44,-4,28,6,6)
    o.n(5);o.rocha(0,-34,30,82,TUM,s0=40);o.veio(.74);costela(o,0,-26,92,96,3,14);o.cav(0,78,2,5,FRI[1]);o.ban('f',-22,1,1,1,1) if 0 else 0;[o.ban('f',s*21,8,24,1,1) if 0 else None for s in(1,)];o.cris(-14,-20,66,28,FRI);o.mastro(42,-10,80,16,14)
def degraus(o,x,z,w,y,n,h,rec,m=NE):[o.b(x,z,w-i*rec*2,w-i*rec*2,y+i*h,h,m if i%2==0 else NEC) for i in range(n)];return o
def lar(o):
    o.n(1).chao(140,136,PN);degraus(o,0,-6,84,0,2,11,8);o.f('f',0,0,36,-11,11,0,18,-10,1,'#0e0c14',0,'-');o.f('f',0,0,27,-10,10,0,16,-1,1,pix(FRI),LUZ);[o.f('f',0,0,36,a,b,0,20,-1,3,NEC) for a,b in((-15,-11),(11,15))];o.f('f',0,18,36,-15,15,0,5,-1,3,NEC);o.cav(0,20,40,1.8,FRI[1]);[o.fogo(s*34,11,28,3.4,12,FA) for s in(-1,1)]
    o.n(2);degraus(o,0,-6,52,22,2,11,7);[lapide(o,x,54) for x in(-44,-30,34)];o.b(0,26,20,22,20,3,NEC) if 0 else 0
    o.n(3);o.casa(0,-6,28,28,44,20,M_,nj=1);o.pir(0,-6,38,38,64,28,ROX,p=1.3);o.cruz(0,-6,38,38,64,28,10,p=1.3);[o.ban('f',s*28,22,20,1,1) if 0 else None for s in(1,)];[o.ban('f',s*22,0,37,10,20) for s in(-1,1)]
    o.n(4);[(o.b(a*46,-6+c*46,12,12,0,38,NEC),o.c(a*46,-6+c*46,8,38,18,ROX,r2=.6)) for a in(-1,1) for c in(-1,1)]
    o.n(5);[agulha(o,s*24,-6,9,34,34,26,az=0) for s in(-1,1)];o.bola(0,104,-6,7,FRI[1],LUZ);[traco(o.g,[(0,90,-6),(s*10,96,-6),(s*13,108,-6),(s*7,118,-6)],2.4,1,'#77738e') for s in(-1,1)];[o.cris(x,z,0,22,FRI,s0=x) for x,z in((-60,30),(60,30))];[tocha(o,s*20,56,14) for s in(-1,1)]
def loja(o):
    o.n(1).chao(130,120,PN);o.casa(0,-16,54,40,0,32,M_,nj=0);o.duas(0,-16,66,52,32,26,ROX,NE,'z');o.beiral(0,-16,66,52,32,26,'z',m=NEC);o.faixa(0,-16,14,66,32,26,'z');o.cav(0,34,8,2.4,FRI[1]);o.b(-34,26,22,12,0,9,NEC);o.b(-34,26,24,14,9,3,NE);[o.b(-40+i*6,26,3,3,12,5,c,CRISTAL) for i,c in enumerate((RUB,'#58d8ff',ESM))]
    o.n(2);o.b(34,28,18,30,0,8,NE);o.b(34,28,14,26,6,4,'#0e0c14',0,'-');o.ouro(34,28,3,8,8);o.b(48,26,18,5,0,3,NEC) if 0 else o.g.cap((50,0,18),(46,16,38),2,2,'#514c62',var=0);[vela(o,x,z) for x,z in((-50,34),(-48,40),(18,42))]
    o.n(3);[(o.b(s*36,-16,18,30,0,26,NE),o.pir(s*36,-16,26,38,26,18,ROX)) for s in(-1,1)];[tocha(o,s*18,20) for s in(-1,1)];o.ban('f',-36,3,0,10,18);o.ban('f',36,3,0,10,18)
    o.n(4);agulha(o,0,-34,20,0,74,40);grade(o,-60,52,-16,52);grade(o,16,52,60,52);morta(o,-54,4,40)
    o.n(5);[(o.b(s*20,52,9,9,0,30,NEC),o.cav(s*20,30,54,2.4,FRI[1])) for s in(-1,1)];o.ouro(0,34,0,1,1) if 0 else 0;o.b(0,-16,20,8,58,12,NEC);[agulha(o,s*48,-34,12,0,54,28) for s in(-1,1)];o.ouro(-14,36,0,9,10);[o.b(x,z,4,4,y,4,c,CRISTAL) for x,z,y,c in((-16,38,8,RUB),(-10,34,8,'#b05aff'))]
def quartel(o):
    o.n(1).chao(150,136,PN);o.casa(0,-22,70,42,0,32,dict(M_,par=ped(T4('osso'),'#8a7a5a'),quina=NE),nj=2);o.duas(0,-22,82,54,32,28,ROX,NE);o.beiral(0,-22,82,54,32,28,m=MADH);o.faixa(0,-22,26,54,32,28);o.cav(0,30,2,3.4,FRI[1]);[o.crn(s*42,58,-22,1.2) for s in(-1,1)];suporte(o,-48,26)
    o.n(2);[o.bola(40+a,4+b,38+c,4,OS) for a,b,c in((0,0,0),(8,0,2),(-7,0,3),(3,0,9),(4,6,4),(-3,6,5))];[o.cav(40+a,b,46+c,1.4,FRI[1],chif=0) for a,b,c in((0,1,1),(8,6,-2))];[tocha(o,s*16,18) for s in(-1,1)]
    o.n(3);[agulha(o,s*50,-30,20,0,50,34) for s in(-1,1)];boneco(o,-30,46)
    o.n(4);costela(o,0,8,84,66,2,10);grade(o,-68,58,-20,58);grade(o,20,58,68,58);[o.ban('f',s*28,8,0,1,1) if 0 else None for s in(1,)]
    o.n(5);o.casa(0,-26,40,30,50,20,dict(M_,par=ped(T4('osso'),'#8a7a5a'),quina=NE),porta=0,nj=2);o.pir(0,-26,52,42,70,40,ROX,p=1.3);o.cruz(0,-26,52,42,70,40,12,p=1.3);o.cav(0,68,16,5,FRI[1]);[(o.b(s*20,58,9,9,0,30,NEC),o.cav(s*20,30,61,2.2,FRI[1])) for s in(-1,1)]
def arcano(o):
    o.n(1).chao(130,130,PN);o.c(0,-8,44,0,6,NE);[o.b(np.cos(a)*34,-8+np.sin(a)*34,8,8,6,38,NEC) for a in np.arange(.39,6.4,.785) if abs(np.cos(a))>.4 or np.sin(a)<0];o.c(0,-8,24,6,36,NE);o.porta('f',0,6,16,14,20,marco=NEC,m=M_['pm']);o.c(0,-8,42,44,5,NEC);o.c(0,-8,40,49,34,ROX,r2=2);[o.b(np.cos(a)*r,-8+np.sin(a)*r,5,5,49+(40-r)*.88,4,AZP) for a in np.arange(0,6.2,1.57) for r in range(6,40,3)]
    o.n(2);[tocha(o,s*24,44) for s in(-1,1)];[vela(o,x,z) for x,z in((-40,46),(-34,52),(38,50))]
    o.n(3)   # lampiões de alma pendurados no beiral
    for a in np.arange(.26,np.pi,.52):x,z=np.cos(a)*43,-8+np.sin(a)*43;o.g.cap((x*.9,46,z*.9),(x,45,z),1.2,1,MAD,var=0);o.b(x,z,1.2,1.2,38,8,ACOE,METAL);o.b(x,z,6,6,36,2,'#34323e',METAL);o.b(x,z,4.4,4.4,29,7,FRI[1],LUZ);[o.b(x+p*2.4,z+q*2.4,1.2,1.2,29,7,'#34323e',METAL) for p in(-1,1) for q in(-1,1)];o.b(x,z,6,6,27,2,'#34323e',METAL)
    [o.cav(s*17,48,29,2,FRI[1],0) for s in(-1,1)];o.cav(0,47,34,2.6,FRI[1])
    o.n(4);[agulha(o,s*48,-40,16,0,60,36) for s in(-1,1)];o.c(0,46,15,0,6,NEC,oco=3);o.c(0,46,12,2,2.6,pix(FRI),LUZ);o.cav(0,8,46,2.2,FRI[1])
    o.n(5);o.c(0,-8,14,78,22,NE);[o.jan(l,LADO[l][0]*14,82,-8+LADO[l][1]*14,7,11,FRI,cruz=0,cx='#1c1826') for l in 'fde'];o.c(0,-8,18,100,38,ROX,r2=.8);o.c(0,-8,17,104,5,AZP,r2=14.8);[o.cris(x,z,0,26,FRI,s0=x) for x,z in((-56,20),(56,20))];g=G(90,20,90,10);[g.elip((np.cos(a)*38,0,np.sin(a)*38),(3,4,3),FRI[1],LUZ) for a in np.arange(0,6.2,1.05)];o.solto['n5helice']=(g,(0,72,-8),None)
def arsenal(o):
    CAR=pix(('#a83a3e','#c04a4a','#d46058'));o.n(1).chao(150,140,PN);o.casa(-20,-22,66,44,0,36,M_,nj=1);o.duas(-20,-22,78,56,36,26,ROX,NE);o.beiral(-20,-22,78,56,36,26,m=MADH);o.faixa(-20,-22,24,56,36,26);[o.b(34+s*14,24,4,4,0,36,MAD) for s in(-1,1)];o.b(34,24,36,4,33,4,MADH);[(o.b(26+i*8,24,1.4,1.4,24,10,ACO,METAL),o.b(26+i*8,24,6,5,12,13,CAR),o.b(26+i*8,24,4,3,7,5,'#e8d8b8')) for i in range(3)]
    o.n(2);o.b(-46,30,28,18,0,10,MAD);o.b(-46,30,30,20,9,3,'#5a2a30');o.b(-52,30,8,10,12,4,CAR);o.b(-38,32,3,14,12,12,ACO,METAL);o.b(-38,32,3,4,24,8,'#514656');o.barril(-66,14,0,5,12,'pelop');[tocha(o,x,8) for x in(-36,-4)]
    o.n(3);g=o.g;FR=man(('#26242e','#32303c','#403d4a','#504c5a'),3)   # caldeirão de ossos em fogo frio
    o.c(33,52,10,7,5,FR,r2=14);o.c(33,52,14,12,9,FR,r2=15);o.c(33,52,16,21,3,FR);o.c(33,52,13,21,3.4,pix(FRI),LUZ);[g.cap((33+np.cos(a)*11,8,52+np.sin(a)*11),(33+np.cos(a)*14,0,52+np.sin(a)*14),2,1.6,FR,var=0) for a in(.8,2.4,3.9,5.5)];[o.fogo(33+x,0,52+q,3.4,9,FA) for x,q in((-5,3),(5,2),(0,-4))];[g.livre((17,13,36),(49,18,69),lambda X,Y,Z:(abs(np.hypot(X-33,Z-52)-15.4)<1.4)&(abs(Y-15.5)<1.4),'#8a86a0',METAL,var=0)]
    [(g.cap((33+x,22,52+q),(33+x*1.5,22+L,52+q*1.3),1.5,1.5,OS,var=0),[g.elip((33+x*1.5+s*1.6,22+L+1,52+q*1.3),(2,1.8,1.8),OS,var=0) for s in(-1,1)]) for x,q,L in((-7,-2,13),(6,-5,16),(1,-8,10))];o.cav(36,24,56,1.5,FRI[1],0);o.b(58,40,12,10,0,9,MAD);o.b(58,40,13,11,8,2,'#5a2a30');o.b(58,41,2,11,10,11,ACO,METAL);g.cap((58,20,36),(58,24,29),1.4,1.4,'#8a5a30')
    o.n(4);agulha(o,44,-32,22,0,58,40);grade(o,-70,56,-10,56);o.cav(-20,48,8,3.2,FRI[1]);o.ban('f',-50,8,1,1,1) if 0 else 0
    o.n(5);o.casa(-20,-26,36,28,54,20,M_,porta=0,nj=2);o.pir(-20,-26,48,40,74,38,ROX,p=1.3);o.cruz(-20,-26,48,40,74,38,12,p=1.3);chaminé=o.b(-52,-34,14,14,30,54,NEC);o.b(-52,-34,18,18,82,4,NE);o.fogo(-52,86,-34,5,18,FA);[(o.b(x,56,9,9,0,28,NEC),o.cav(x,28,59,2.2,FRI[1])) for x in(-6,)];[o.b(62+i*0,10+i*10,1.4,1.4,20,10,ACO,METAL) for i in range(0)]
def colosso(o):
    o.n(1).chao(160,150,PN);o.rocha(0,-30,56,40,TUM,s0=11);o.rocha(-46,-20,24,26,TUM,s0=2);o.rocha(46,-20,24,26,TUM,s0=5);DR=PAL['osso'][2]
    # crânio de dragão meio enterrado: a boca aberta é a entrada
    g=o.g;OB_=man(('#cdbb90','#d9c9a0','#e6d8b4','#f0e6c8'),3);esc='#15121e';E_=lambda c,r,m=OB_,t=0,md='+':g.elip(c,r,m,t,md,var=0);C_=lambda a,b,r,q,m=OB_:g.cap(a,b,r,q,m,var=0)
    E_((0,37,2),(21,17,20));C_((0,37,16),(0,33,48),14,9);C_((0,44,14),(0,38,46),6,4);E_((0,34,52),(9,7,7));o.b(0,30,15,54,0,24,0,0,'-');o.b(0,10,26,6,0,26,pix(FRI),LUZ)
    for s in(-1,1):
        C_((s*5,50,20),(s*20,53,8),5,4);E_((s*14,42,22),(6.4,5.6,6),esc);E_((s*14,42,24),(2.8,2.8,3.6),FRI[1],LUZ);C_((s*20,36,8),(s*15,27,26),6,3.6);E_((s*4.4,38,56),(2,1.8,3),esc);C_((s*16,5,4),(s*9,4,48),4.6,3.6);C_((s*19,26,4),(s*16,6,4),5,4)
        [g.cap((s*(12.6-i*1.1),27,24+i*7),(s*(12-i*1.1),27-L,25+i*7),2.3,.5,OB_,var=0) for i,L in enumerate((9,13,8,14,9))];[g.cap((s*(12.6-i*1.2),6,20+i*8),(s*(12-i*1.2),6+L,20+i*8),2,.5,OB_,var=0) for i,L in enumerate((7,9,7,10))]
        traco(g,[(s*15,48,4),(s*28,60,-8),(s*38,76,-12),(s*36,92,-4)],6,1.2,DR);traco(g,[(s*19,40,2),(s*32,44,-8),(s*40,54,-10)],4,1,DR);[g.elip((s*q,w,z_),(4.6,4.6,4.6),DR,var=0) for q,w,z_ in()]
    C_((-9,4,48),(9,4,48),3.6,3.6);[g.cap((q,6,50),(q,13,50),1.6,.5,OB_,var=0) for q in(-5,0,5)];[C_((0,54-i*1.5,8-i*7),(0,61-i*1.5,3-i*7),2.6,.8) for i in range(3)]
    o.n(2);[tocha(o,s*32,50) for s in(-1,1)];[o.cris(x,z,0,20,FRI,s0=x) for x,z in((-60,20),(60,16))];[lapide(o,x,z) for x,z in((-46,48),(48,46))]
    o.n(3);[o.g.cap((x,40+np.sin((x+60)*.03)*3,-24-abs(x)*.1),(x+9,40,-24),4,4,OS,var=0) for x in range(-50,42,11)] if 0 else 0;costela(o,0,-52,96,70,4,14)
    o.n(4)   # garras de dragão saindo da terra, com um lampião de alma em cada uma
    for s in(-1,1):
        P=[(s*58,0,18),(s*68,30,14),(s*64,60,12),(s*48,80,16)];traco(o.g,P,6.4,1.4,DR);[o.g.elip(P[i],(r,r*.8,r),DR,var=0) for i,r in((1,7),(2,5.6))];o.rocha(s*58,18,13,10,TUM,s0=s*9);o.b(s*48,16,1.2,1.2,66,14,ACOE,METAL);o.b(s*48,16,9,9,64,2.4,'#34323e',METAL);o.b(s*48,16,7,7,53,11,FRI[1],LUZ);[o.b(s*48+p*3.6,16+q*3.6,1.6,1.6,53,11,'#34323e',METAL) for p in(-1,1) for q in(-1,1)];o.b(s*48,16,9,9,51,2.4,'#34323e',METAL);[traco(o.g,[(s*(50+q*9),0,30-abs(q)*4),(s*(50+q*11),14,33),(s*(49+q*9),25,40)],3.4,.8,DR) for q in(-1,1)]
    o.n(5);[agulha(o,s*62,-46,18,0,66,42) for s in(-1,1)];o.cris(0,-30,38,46,FRI,n=5,r=7);[o.fogo(s*8,34,46,2.4,8,FA) for s in()];[(o.b(s*30,66,10,10,0,26,NEC),o.fogo(s*30,26,66,5,16,FA)) for s in(-1,1)]
def altarh(o):
    o.n(1).chao(130,130,PN);[o.b(0,0,w,w,y,6,NE if i%2==0 else NEC) for i,(w,y) in enumerate(((88,0),(70,6)))];o.esc(0,35,22,4,3,5,NEC);o.b(0,-4,38,18,12,12,NEC);o.b(0,-4,44,22,24,3,NE);[vela(o,x,z,27,6) for x,z in((-18,2),(18,2),(-13,-8),(13,-8))];o.cav(0,27,2,2.6,FRI[1])
    o.n(2);[(o.b(a*36,c*36,9,9,6,34,NEC),o.c(a*36,c*36,6,40,12,ROX,r2=.6)) for a in(-1,1) for c in(-1,1)]
    o.n(3);o.b(0,-34,46,8,6,54,NE);[o.b(s*21,-32,7,9,6,62,NEC) for s in(-1,1)];o.pir(0,-34,52,14,60,20,ROX);o.g.livre((-15,18,-31),(15,54,-28),lambda X,Y,Z:np.abs(X)<np.minimum(14,(54-Y)*.8),pix(FRI),LUZ,var=0);[o.b(x,-28,2,2,18,36-abs(x)*.9,'#1c1826') for x in(-7,0,7)];o.b(0,-28,28,2,32,2,'#1c1826')
    o.n(4)   # foices gigantes cravadas na pedra
    for s in(-1,1):
        o.b(s*52,8,24,20,0,7,NE);o.b(s*52,8,17,14,7,12,NEC);o.b(s*52,8,20,16,18,3,NE);o.f('f',s*52,8,15,-3,3,0,8,-1,1,FRI[1],LUZ);o.g.cap((s*52,20,8),(s*55,82,8),2.2,2.2,MAD,var=0);[o.b(s*52+s*a*.05,8,6,6,20+a,2.4,ACO,METAL) for a in(4,24,44,60)]
        traco(o.g,[(s*60,80,8),(s*46,86,8),(s*32,80,8),(s*21,66,8)],5,.8,pix((ACO,ACOC)),METAL);o.bola(s*55,82,8,4.6,OS);o.b(s*52,15.4,11,1.4,21,16,AZP) if 0 else 0
    o.n(5);[agulha(o,s*36,-40,12,0,72,38) for s in(-1,1)];o.bola(0,92,-34,9,FRI[1],LUZ);[traco(o.g,[(s*4,78,-34),(s*14,84,-34),(s*15,98,-34),(s*8,108,-34)],3,1,'#77738e') for s in(-1,1)];g=G(80,16,80,8);[caveira(g,np.cos(a)*28,-4,np.sin(a)*28,1.3,0,FRI[1]) for a in np.arange(0,6.2,1.57)];o.solto['n5helice']=(g,(0,54,-4),None)
def torre(o):
    o.n(1).chao(80,80,PN);o.b(0,0,38,38,0,8,NE);o.b(0,0,30,30,8,6,NEC);OB=lambda X,Y,Z:np.where(((abs((Y%16)-4)<1.4)&(acaso(np.floor((X+Z)/3),np.floor(Y/16))>.45))[...,None],H(FRI[1]),pix(('#2e3a52','#38465f','#44546e'))(X,Y,Z));o.g.livre((-11,14,-11),(11,64,11),lambda X,Y,Z:np.maximum(abs(X),abs(Z))<np.minimum(10-(Y-14)*.08,(64-Y)*.8),OB,var=0);o.cav(0,8,18,1.6,FRI[1])
    o.n(2);[o.cris(a*18,c*18,0,20,FRI,s0=a+c) for a in(-1,1) for c in(-1,1)]
    o.n(3);o.n(3).g.livre((-8,58,-8),(8,92,8),lambda X,Y,Z:abs(X)+abs(Z)<np.minimum(8,np.minimum((Y-58)*.8,(92-Y)*.5)),pix(FRI),LUZ,var=0);[traco(o.g,[(a*12,8,c*12),(a*19,34,c*19),(a*16,58,c*16),(a*9,72,c*9)],3.4,1.2,'#77738e') for a in(-1,1) for c in(-1,1)]
    o.n(4);[o.ban(l,LADO[l][0]*19,0,LADO[l][1]*19,1,1) if 0 else None for l in'f'];[(o.b(s*28,6,12,12,0,30,NE),o.c(s*28,6,8,30,18,ROX,r2=.6),o.ban('f',s*28,6,12,8,18)) for s in(-1,1)]
    o.n(5);g=G(70,20,70,10);[g.livre((np.cos(a)*24-5,-9,np.sin(a)*24-5),(np.cos(a)*24+5,9,np.sin(a)*24+5),lambda X,Y,Z,a=a:abs(X-np.cos(a)*24)+abs(Z-np.sin(a)*24)<np.minimum(4,np.minimum(Y+9,9-Y)*.7),pix(FRI),LUZ,var=0) for a in np.arange(0,6.2,1.05)];o.solto['n5helice']=(g,(0,76,0),None);[o.cris(x,z,0,34,FRI,s0=x+z,n=5,r=5) for x,z in((-26,-22),(26,-22))];o.g.livre((-30,.5,-30),(30,2.4,30),lambda X,Y,Z:(np.hypot(X,Z)<30-6*acaso(np.floor(X/4),np.floor(Z/4)))&(np.maximum(abs(X),abs(Z))>18),GEL,var=0)
def cripta(o):
    o.n(1).chao(120,120,PN);o.casa(0,-12,44,50,0,28,dict(M_,par=NEC,quina=NE),porta=0,nj=0);o.f('f',0,0,13,-10,10,0,22,-12,3,'#0e0c14',0,'-');o.f('f',0,0,3,-10,10,0,20,-1,1,pix(FRI),LUZ);[o.f('f',0,0,13,q-1,q+1,0,22,-3,-1,'#34323e',METAL) for q in(-8,-3,3,8)];[o.b(s*16,18,7,7,0,28,NE) for s in(-1,1)];o.duas(0,-8,56,66,28,22,ROX,NEC,'z');o.beiral(0,-8,56,66,28,22,'z',m=NE);o.faixa(0,-8,12,66,28,22,'z');o.cav(0,30,24,2,FRI[1])
    o.n(2);[lapide(o,x,z,13,1) for x,z in((-40,14),(-44,38),(40,20))];tocha(o,-22,38);tocha(o,22,38)
    o.n(3);[(o.b(s*34,-18,18,34,0,22,NE),o.duas(s*34,-18,26,42,22,16,ROX,NE,'z')) for s in(-1,1)];o.b(42,42,14,26,0,7,NEC);o.b(38,42,16,28,7,3,NE);[o.b(47,42,3,8,7,2,OS)]
    o.n(4);grade(o,-56,56,-14,56);grade(o,14,56,56,56);[(o.b(s*14,56,8,8,0,26,NEC),o.c(s*14,56,5.4,26,10,ROX,r2=.6)) for s in(-1,1)];morta(o,-50,-36,56);agulha(o,0,-34,16,20,38,32)
    o.n(5);[agulha(o,s*22,14,10,24,28,28) for s in(-1,1)];o.bola(0,62,26,5,FRI[1],LUZ);o.cris(52,-38,0,30,FRI);[(o.c(s*30,40,4,0,16,NEC),o.g.elip((s*30,20,40),(3.4,5,3.4),FRI[1],LUZ)) for s in(-1,1)]
def cemiterio(o):
    o.n(1).chao(140,130,TUM);[lapide(o,x,z,h,k) for x,z,h,k in((-40,-20,13,1),(-14,-24,15,0),(14,-18,13,1),(-34,16,14,0),(-6,14,12,1),(22,18,15,0))];[o.b(x,z+9,10,14,0,2,TERRA) for x,z in((-40,-20),(14,-18),(-6,14))];morta(o,46,-30,54)
    o.n(2);grade(o,-62,52,-14,52);grade(o,14,52,62,52);[(o.b(s*14,52,8,8,0,24,NEC),o.cav(s*14,24,54,1.6,FRI[1])) for s in(-1,1)]
    o.n(3);[grade(o,s*62,-50,s*62,52) for s in(-1,1)];o.b(40,8,22,34,0,16,NEC);o.duas(40,8,28,40,16,12,ROX,NEC,'z');o.faixa(40,8,8,40,16,12,'z');o.f('f',40,0,25,-5,5,0,12,-1,1,pix(FRI),LUZ);[o.g.cap((x,0,z),(x,9,z+1),1.6,1.6,OS,var=0) for x,z in((-40,-8),(-37,-7),(14,-6))]
    o.n(4);o.b(-16,-46,14,12,0,10,NE);o.c(-16,-46,7,10,30,NEC,r2=5);o.bola(-16,44,-46,(6,7,6),NEC);[o.g.livre((min(-16+s*4,-16+s*24),20,-50),(max(-16+s*4,-16+s*24),58,-46),lambda X,Y,Z:(Y<34+abs(X+16)*.95)&(Y>24+abs(X+16)*.5),NEC,var=0) for s in(-1,1)];[vela(o,x,z) for x,z in((-28,-34),(-20,-32),(-6,-34))];tocha(o,-52,34);tocha(o,0,34)
    o.n(5);agulha(o,34,-44,18,0,58,40);[(o.g.elip((x,y,z),(4,6,4),FRI[2],LUZ),o.b(x,z,4,4,y-9,5,FRI[0],LUZ)) for x,y,z in((-34,26,4),(2,30,0),(24,24,34))];o.b(0,52,30,6,34,5,NEC);[o.b(s*14,52,8,8,24,14,NEC) for s in(-1,1)];o.cav(0,39,54,2.6,FRI[1]);morta(o,-54,-38,60,-1);[o.ban('f',s*14,6,56,1,1) if 0 else None for s in(1,)]
F=dict(sede=sede,garimpo=garimpo,lar=lar,loja=loja,quartel=quartel,arcano=arcano,arsenal=arsenal,colosso=colosso,altarh=altarh,torre=torre,cripta=cripta,cemiterio=cemiterio)
if __name__=='__main__':roda('morto',F,sys.argv[1:])
