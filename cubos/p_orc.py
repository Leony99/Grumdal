# construções dos orcs: troncos, couro costurado, ferro, espinhos e ossos
from p_humano import *
COU=cou();COUE=cou(('#5c3a22','#6e4629','#7f5433','#92633f'));BARRO=reb(('#8a5a38','#9a6842','#a8754c','#b58358'));FER=met('ferro',9);TRO=VIGA;TROH=VIGAH;CH=man(('#6a4326','#7a4e2d','#8a5a35','#99683f'));PE=ped(('#6a625a','#7a7168','#8a8076','#978d82'),'#463e36')
O_=dict(base=PE,par=tab(('#5a371e','#6a4225','#784c2b','#865733'),5,1),quina=TRO,viga=TROH,marco=TROH,luz=('#ff8a2a','#ffa53a','#ffc65a'),cx='#2e1a0e')
OS=pix(T4('osso'))
def costela(o,x,z,w,h,n=4,k=9):   # costelas gigantes em arco
    [[traco(o.g,[(x+s*w*.5,0,z+i*k),(x+s*w*.62,h*.5,z+i*k),(x+s*w*.4,h*.88,z+i*k),(x+s*w*.08,h,z+i*k)],3,1.4,PAL['osso'][2]) for s in(-1,1)] for i in range(n)];return o
def cabana(o,x,z,w,d,h,ht,ax='x',**k):   # cabana de troncos com teto de couro e pano do time
    o.casa(x,z,w,d,0,h,O_,**k);o.duas(x,z,w+12,d+14,h,ht,COU,O_['par'],ax);o.beiral(x,z,w+12,d+14,h,ht,ax);o.faixa(x,z,(w if ax=='x' else d)*.36,(d if ax=='x' else w)+14,h,ht,ax)
    [o.crn(x+(s*(w/2+5) if ax=='x' else 0),h+ht-1,z+(s*(d/2+6) if ax=='z' else 0),1.1) for s in(-1,1)];return o
def torreo(o,x,z,w,h,teto=1):   # torre de vigia de troncos
    [o.g.cap((x+a*w*.62,0,z+c*w*.62),(x+a*w*.42,h,z+c*w*.42),3,2.4,TRO,var=0) for a in(-1,1) for c in(-1,1)];[o.b(x,z,w*1.15-y*.08,w*1.15-y*.08,y,3,TROH) for y in(h*.4,)];o.b(x,z,w*1.3,w*1.3,h-3,5,TAB);[(o.b(x+LADO[l][0]*w*.62,z+LADO[l][1]*w*.62,3 if l in'de' else w*1.3,3 if l in 'ft' else w*1.3,h+2,9,O_['par']),) for l in 'ftde'];[o.espeto(l,x+LADO[l][0]*w*.64+(q if l in 'ft' else 0),h+4,z+LADO[l][1]*w*.64+(q if l in 'de' else 0),8) for l in 'ftde' for q in(-w*.35,w*.35)]
    if teto:[o.b(x+a*w*.5,z+c*w*.5,3,3,h+2,24,TRO) for a in(-1,1) for c in(-1,1)];o.pir(x,z,w*1.6,w*1.6,h+25,w*.95,COU);o.cruz(x,z,w*1.6,w*1.6,h+25,w*.95,w*.42)
    return o
def sede(o):
    o.n(1).chao(150,144,CH);cabana(o,0,-12,66,48,34,34);o.cav(0,46,17,3);[o.toc('f',s*15,16,13) for s in(-1,1)];[o.ban('f',s*24,8,12,11,22) for s in(-1,1)];o.fogueira(-44,34)
    o.n(2);[o.pali(s*68,-50,s*68,56,26,s0=s) for s in(-1,1)];o.pali(-68,-54,68,-54,26);torreo(o,-50,-32,22,58)
    o.n(3);o.b(0,-12,76,58,30,6,FER,METAL);torreo(o,50,-32,22,58);[o.b(s*37,-12,8,60,0,38,FER,METAL) for s in(-1,1)];[o.espeto('f',x,33,17,9) for x in(-30,-15,15,30)];[(o.b(s*37,18,12,12,0,46,FER,METAL),o.c(s*37,18,5,46,12,ACO,METAL,r2=.6)) for s in(-1,1)]
    o.n(4);[o.pali(s*68,58,s*22,58,24,s0=s+3) for s in(-1,1)];[(o.b(s*20,58,14,14,0,46,FER,METAL),o.c(s*20,58,9,46,16,ACO,METAL,r2=.6),o.ban('f',s*20,12,65,10,24),o.espeto('d' if s>0 else 'e',s*20+s*7,36,58,10)) for s in(-1,1)];o.b(0,58,34,8,38,8,TROH);o.cav(0,48,60,3.4);[o.cav(s*46,26,60,2) for s in(-1,1)]
    o.n(5);o.b(0,-14,40,34,56,30,O_['par']);[o.b(a*18,-14+c*15,7,7,56,30,TRO) for a in(-1,1) for c in(-1,1)];o.b(0,-14,46,40,84,5,FER,METAL);[o.jan('f',x,66,3,9,11,O_['luz']) for x in(-10,10)];o.pir(0,-14,56,50,89,34,COU,p=1.25);o.cruz(0,-14,56,50,89,34,16,p=1.25);o.crn(0,116,-14,2.4,ab=8,al=16);[o.c(s*30,-34,6,40,60,FER,METAL) for s in(-1,1)];[o.fogo(s*30,99,-34,5,16) for s in(-1,1)];[(o.c(s*30,34,6,0,8,FER,METAL),o.fogo(s*30,8,34,5,14)) for s in(-1,1)]
def garimpo(o):
    M=man(('#6e4a38','#80583f','#91664a','#a37656'),4);o.n(1).chao(140,130,CH);rochedo(o,M);o.veio(.92);[o.g.cap((s*15,0,14),(s*9,34,12),3.4,2.6,TRO,var=0) for s in(-1,1)];o.b(0,13,34,7,29,6,TROH);o.cav(0,40,14,3);o.tri(0,4,58);o.carrinho(0,42)
    o.n(2);torreo(o,46,-8,16,36,0);o.barril(-34,38);o.ouro(-28,50,0,9,9);o.pali(-62,14,-62,56,18)
    o.n(3);o.tenda(44,42,19,0,30,COU);o.cris(-46,24,0,1,n=1) if 0 else 0;[(o.b(x,z,2,2,0,18,'#5a3820'),o.b(x,z,10,3,16,3,ACO,METAL)) for x,z in((-44,30),(-50,40))];[o.toc('f',s*15,14,17) for s in(-1,1)]
    o.n(4);[o.g.cap((-38+s*14,0,-2),(-38,74,-6),3,2.4,TRO,var=0) for s in(-1,1)];o.g.cap((-38,70,-6),(-16,58,26),2.6,2.2,TRO,var=0);o.b(-16,26,1.6,1.6,20,38,'#c9ad74');o.b(-16,26,12,12,14,8,FER,METAL);o.ouro(-16,26,21,6,6);o.ban('f',0,46,20,12,20);o.cerca(-60,58,-24,58)
    o.n(5);o.rocha(4,-34,28,76,M,s0=30);o.veio(.70);costela(o,0,-2,78,86,2,14);o.cav(0,68,0,5);[(o.c(x,58,5,0,7,FER,METAL),o.fogo(x,7,58,4,12)) for x in(-14,16)]
def lar(o):
    o.n(1).chao(130,120,CH);o.tenda(0,-10,40,0,56,COU);o.fogueira(0,46,5);o.saco(-34,30,0,5)
    o.n(2);o.tenda(-46,14,22,0,34,COUE);[o.b(24+s*13,40,3,3,0,22,TRO) for s in(-1,1)];o.b(24,40,32,3,19,3,TROH);[o.b(16+i*8,40,5,3,9,10,c) for i,c in enumerate(('#b8443a','#c85a48','#b8443a'))]
    o.n(3);o.tenda(46,-4,25,0,40,COU);costela(o,0,-32,92,66,1);o.cav(0,52,4,2.4)
    o.n(4);torreo(o,-46,-34,18,46);o.pali(-62,40,-30,52,16);o.pali(62,30,40,50,16);o.barril(38,28)
    o.n(5);o.c(0,-10,44,0,10,O_['par'],oco=6);o.f('f',0,0,34,-9,9,0,12,-14,4,'#2a1608',0,'-');o.c(0,-10,24,44,30,COU,r2=3);o.c(0,-10,18,52,5,AZP,r2=15.5);o.crn(0,74,-10,1.6);costela(o,0,-46,104,84,1);[(o.c(s*26,48,5,0,7,FER,METAL),o.fogo(s*26,7,48,4,13)) for s in(-1,1)];o.mastro(46,-4,40,30,16)
def loja(o):
    o.n(1).chao(140,120,CH);[o.b(a*30,-6+c*16,5,5,0,36 if c<0 else 30,TRO) for a in(-1,1) for c in(-1,1)];[o.b(0,-26+q,70,2,42-q*.22,3,COU) for q in range(0,46,2)];[o.b(0,-26+q,22,2,43.4-q*.22,3,AZP) for q in range(0,46,2)];o.b(0,10,56,10,0,12,O_['par']);o.b(0,10,60,13,12,2.5,TROH);o.cav(-16,18,12,1.6,chif=0);o.b(2,10,5,5,14,9,OURO,METAL);[o.b(16+i*5,10,2,4,14,12,ACOC,METAL) for i in range(2)]
    o.n(2);[o.b(-50+s*13,24,4,4,0,28,TRO) for s in(-1,1)];o.b(-50,24,34,4,26,4,TROH);[o.cav(-50+i*10,20,26,1.5) for i in(-1,1)];o.b(-50,24,8,3,10,14,ACO,METAL);o.barril(-28,28)
    o.n(3);cabana(o,0,-40,62,30,34,26,porta=0);o.cav(0,46,-22,2.6)
    o.n(4);o.tenda(48,18,22,0,36,COUE);o.ouro(28,38,0,9,8);o.caixote(-34,44);o.crn(48,38,18,1.4)
    o.n(5);[[traco(o.g,[(s*60,0,40),(s*66,34,40),(s*48,66,40),(s*14,80,40)],5,2,PAL['osso'][2]),o.b(s*60,40,14,14,0,6,PE)] for s in(-1,1)];o.cav(0,82,42,4.4);[o.b(x,40,1.6,1.6,60,12+abs(x)*.1,'#c9ad74') for x in(-26,26)];[o.cav(x,56,42,1.6) for x in(-26,26)];torreo(o,-46,-34,18,56);[(o.c(s*40,54,5,0,7,FER,METAL),o.fogo(s*40,7,54,4,13)) for s in(-1,1)]
def quartel(o):
    o.n(1).chao(150,140,CH);cabana(o,-8,-20,74,44,32,32);o.cav(-8,42,8,2.6);suporte(o,46,6)
    o.n(2);boneco(o,-50,30);boneco(o,-34,44);[o.toc('f',s*15-8,14,3) for s in(-1,1)];[o.b(50+s*12,44,3,3,0,16,TRO) for s in(-1,1)]
    o.n(3)   # jaula dos lobos
    o.b(48,36,40,34,0,4,TAB);[o.b(48+a*18,36+c*15,4,4,4,26,TRO) for a in(-1,1) for c in(-1,1)];[o.b(48+x,52,2,2,4,24,ACOE,METAL) for x in range(-14,18,5)];[o.b(67,36+x,2,2,4,24,ACOE,METAL) for x in range(-10,14,5)];o.b(48,36,44,38,28,4,TROH);LP=pix(T4('pelom'));o.g.elip((46,13,36),(8,6,11),LP,var=0);o.b(46,46,9,8,14,8,LP);o.b(46,51,5,4,14,4,'#4a4038');[o.b(46+s*3,45,3,3,22,4,LP) for s in(-1,1)];[o.b(46+s*2.6,50,1.6,1,19,1.6,'#ffd23a',LUZ) for s in(-1,1)]
    o.n(4);torreo(o,-52,-36,22,58);[o.pali(-70,-10,-70,56,22),o.pali(-70,58,-26,60,22)];[o.cav(x,24,62,2) for x in(-60,-36)];o.ban('f',-36,8,3,11,20)
    o.n(5);o.b(-8,-20,40,30,44,24,O_['par']);[o.b(-8+a*18,-20+c*13,7,7,44,24,TRO) for a in(-1,1) for c in(-1,1)];o.b(-8,-20,48,38,66,5,FER,METAL);[o.espeto(l,-8+LADO[l][0]*24,68,-20+LADO[l][1]*19,10) for l in 'ftde'];o.pir(-8,-20,54,44,71,26,COU);o.cruz(-8,-20,54,44,71,26,14);o.cav(-8,52,-3,3);[o.c(-8+q*9,-20,3,90,14,ACO,METAL,r2=.6) for q in(-1,1)];costela(o,-8,20,84,74,1);[(o.c(x,56,5,0,7,FER,METAL),o.fogo(x,7,56,4,13)) for x in(-10,14)]
def arcano(o):
    V=('#3cc85a','#8cf08a','#d0ffc0');o.n(1).chao(130,130,CH);o.tenda(0,-12,40,0,64,cou(('#6a4a5a','#7a5868','#8a6676','#9a7686')),luz='#6aff8a');o.fogueira(0,46,6,cs=FV);o.cav(0,42,10,2.6,'#6aff8a')
    o.n(2);[(o.b(s*34,34,5,5,0,32,TRO),o.cav(s*34,32,37,2,'#6aff8a')) for s in(-1,1)]
    o.n(3)   # totens
    for s in(-1,1):o.b(s*50,-8,16,14,0,18,O_['par']);o.b(s*50,-8,14,12,18,16,tab(('#7a3a2a','#8a4530','#9a5038','#a85c42')));o.b(s*50,-8,16,14,34,18,O_['par']);[o.b(s*50+q*4,0,4,2,y,4,'#8cff9a',LUZ) for q in(-1,1) for y in(9,42)];[o.b(s*50,0,10,2,y,3,PAL['osso'][2]) for y in(4,37,24)];o.crn(s*50,50,-8,1.6);o.b(s*50,-8,15,13,26,4,AZP)
    o.n(4);o.c(0,46,12,0,4,PE,oco=3);[o.cris(x,z,0,20,V,s0=x,t=LUZ) for x,z in((-34,56),(34,56))];o.tenda(-42,-44,20,0,34,COUE,luz='#6aff8a');o.tenda(42,-44,20,0,34,COUE,luz='#6aff8a')
    o.n(5);o.c(0,-12,28,48,34,cou(('#6a4a5a','#7a5868','#8a6676','#9a7686')),r2=4);o.c(0,-12,22,56,5,AZP,r2=18.8);o.crn(0,80,-12,2.2,ab=8,al=15);o.bola(0,104,-12,7,'#b0ffb0',LUZ);g=G(80,24,80,12);[(caveira(g,np.cos(a)*30,-4,np.sin(a)*30,1.6,0,'#6aff8a')) for a in np.arange(0,6.2,1.57)];o.solto['n5helice']=(g,(0,72,-12),None)
def arsenal(o):
    o.n(1).chao(154,144,CH);cabana(o,-30,-28,60,44,38,30,pos='f');o.cerca(8,4,68,4,16);o.cerca(68,4,68,60,16);o.cerca(8,60,68,60,16);[o.bola(x,4,z,(7,5,7),PALHA) for x,z in((20,18),(54,48))]
    o.n(2);pecas(o,-46,36,'#6a4024');o.b(-60,4,6,6,0,16,TRO);o.cav(-60,16,5,2,chif=0);[o.bola(x,5,z,5,ROCHA) for x,z in((-68,20),(-69,32))]
    o.n(3);CN=man(('#7a3a1e','#934a26','#aa5c30','#c07440'),3);g=o.g   # pernil gigante no espeto, para as feras
    [(g.cap((38+s*25,0,30),(38+s*25,30,30),2.4,2,TRO,var=0),g.cap((38+s*25,28,30),(38+s*29,36,30),1.8,1,TRO,var=0),g.cap((38+s*25,28,30),(38+s*21,36,30),1.8,1,TRO,var=0)) for s in(-1,1)];g.cap((8,31,30),(68,31,30),1.6,1.6,ACOE,METAL,var=0);g.elip((36,31,30),(14,10,10),CN,var=0);g.cap((44,31,30),(54,31,30),7,3.4,CN,var=0);g.cap((52,31,30),(61,31,30),2.2,2.2,OS,var=0);[g.elip((62,31+s*2.4,30),(3,2.8,2.8),OS,var=0) for s in(-1,1)];[g.livre((36+a-1,20,18),(36+a+1,42,42),lambda X,Y,Z,a=a:np.hypot(Y-31,Z-30)<10.4*np.sqrt(max(.1,1-(a/14)**2)),'#5a2812',0,'pinta',var=0) for a in(-7,-1,5)];o.fogueira(36,30,7)
    o.b(40,52,30,10,0,7,TAB);o.b(40,52,26,6,4,4,'#3a1a12',0,'-');[g.elip((30+i*7,7,52),(3.6,2.6,2.8),CN,var=0) for i in range(4)];[g.cap((16+i*3,2,50-i*9),(22+i*3,2.6,46-i*9),1.2,1.2,OS,var=0) for i in range(3)]
    o.n(4);torreo(o,40,-36,24,56);o.ban('f',-54,8,-6,11,22);o.tenda(-60,2,16,0,28,COUE) if 0 else 0;o.pali(-74,-50,-74,50,22)
    o.n(5);costela(o,38,8,72,58,4,16);o.cav(38,56,62,4.4);o.b(-30,-28,34,30,52,22,O_['par']);o.b(-30,-28,42,38,73,5,FER,METAL);o.pir(-30,-28,48,44,78,26,COU);o.cruz(-30,-28,48,44,78,26,13);o.mastro(-30,-28,100,20,16);o.jan('f',-30,57,-13,12,11,O_['luz']);[(o.c(x,62,5,0,7,FER,METAL),o.fogo(x,7,62,4,13)) for x in(-20,)]
def colosso(o):
    o.n(1).chao(158,150,CH);P=[(-64,-20,-64,58),(64,-20,64,58),(-64,58,-18,58),(64,58,18,58)];[o.pali(*p,28,4,s0=i) for i,p in enumerate(P)];o.b(0,-44,110,40,0,4,TAB);[o.b(x,-28,6,6,0,40,TRO) for x in(-52,-18,18,52)];[o.b(x,-60,6,6,0,46,TRO) for x in(-52,52)];[o.b(0,-64+q,122,2,50-q*.2,3,COU) for q in range(0,44,2)];[[o.b(x,-64+q,16,2,51.4-q*.2,3,AZP) for q in range(0,44,2)] for x in(-34,34)];[o.bola(x,7,z,(11,8,10),PALHA) for x,z in((-40,-36),(-22,-40))]
    o.n(2)   # mamute filhote
    ML=pix(T4('pelom'));ME=pix(('#5a3c26','#6a4830','#7a553a'));o.g.elip((18,26,10),(16,15,20),ME,var=0);o.g.elip((18,32,32),(11,12,10),ME,var=0);o.g.elip((18,42,30),(8,6,8),ML,var=0);[o.b(18+a*9,10+c*12,9,9,0,18,ME) for a in(-1,1) for c in(-1,1)];traco(o.g,[(18,30,40),(18,18,46),(18,8,46),(18,5,51)],4,2,'#7a553a');[traco(o.g,[(18+s*6,24,38),(18+s*10,14,46),(18+s*9,14,54),(18+s*5,20,58)],2.4,1,PAL['osso'][3]) for s in(-1,1)];[(o.g.elip((18+s*12,32,28),(3,8,6),ML,var=0),o.b(18+s*6,41,2,1.4,33,2,'#1a1008')) for s in(-1,1)];o.b(18,8,34,16,36,6,AZP) if 0 else 0
    o.n(3);[o.pali(*p,36,4.6,FER if 0 else TRO,s0=i+9) for i,p in enumerate([(-68,-20,-68,60),(68,-20,68,60)])];[(o.b(s*17,60,12,12,0,56,TRO),o.cav(s*17,52,67,2)) for s in(-1,1)];o.b(0,60,46,8,48,8,TROH);[o.b(0,60+0*q,34,3,q,3,TROH) for q in(6,18,30)];o.barril(-44,20,0,6,14);o.b(-40,34,30,12,0,6,TAB);o.b(-40,34,26,9,4,3,'#3a7ac0')
    o.n(4);torreo(o,-56,-24,20,66);[o.b(s*66,z,14,8,14,8,FER,METAL) for s in(-1,1) for z in(-4,20,44)];[o.espeto('d' if s>0 else 'e',s*72,20,z,11) for s in(-1,1) for z in(-4,20,44)];[o.ban('f',s*42,8,63,13,22) for s in(-1,1)]
    o.n(5);[traco(o.g,[(s*24,46,64),(s*52,54,70),(s*58,84,70),(s*36,104,66)],6.5,1.6,PAL['osso'][2]) for s in(-1,1)];o.g.elip((0,72,60),(17,17,12),OS,var=0);o.b(0,68,20,10,54,10,OS);[(o.b(s*8,71,8,5,68,9,'#1a100a'),o.b(s*8,72,3,3,71,3,'#ff7a2a',LUZ)) for s in(-1,1)];o.b(0,74,5,4,59,6,'#1a100a');[(o.c(s*36,70,6,0,8,FER,METAL),o.fogo(s*36,8,70,5,15)) for s in(-1,1)];o.mastro(52,-60,46,34,20)
def altarh(o):
    E=('#ffe04a','#fff08a','#fffbd0');o.n(1).chao(130,130,CH);[o.c(0,0,r,y,6,PE,p=4) for r,y in((46,0),(36,6),(26,12))];o.esc(0,34,20,3,5,5,PE);o.b(0,0,26,18,18,12,PE);o.b(0,0,30,22,28,4,TROH);o.cav(0,32,2,3)
    o.n(2);[(o.b(a*42,c*42,9,9,0,34,TRO),o.b(a*42,c*42,11,11,16,5,FER,METAL),o.cav(a*42,34,c*42+4,2)) for a in(-1,1) for c in(-1,1)]
    o.n(3);[traco(o.g,[(s*30,10,-30),(s*48,44,-34),(s*36,78,-30),(s*10,94,-24)],6,2,PAL['osso'][2]) for s in(-1,1)];[o.ban('f',s*22,24,-14,1,1) if 0 else None for s in(1,)];o.b(0,-30,44,8,18,40,O_['par']);o.b(0,-30,50,12,56,6,FER,METAL);o.ban('f',0,24,-26,22,30)
    o.n(4);[(o.c(s*30,22,6,12,8,FER,METAL),o.fogo(s*30,20,22,5,14)) for s in(-1,1)];[o.pali(s*60,-30,s*60,20,24,s0=s) for s in(-1,1)];[(o.c(s*52,40,9,0,12,COUE),o.c(s*52,40,10,10,3,OS)) for s in(-1,1)]
    o.n(5);o.g.livre((-20,60,-34),(20,126,-14),lambda X,Y,Z:(abs(Z+24)<2.6)&(abs(X-np.where(Y>96,(Y-96)*.45+2,np.where(Y>82,(Y-82)*-.7+8,(Y-62)*.3-7)))<5.5-(Y<70)*(70-Y)*.5),lambda X,Y,Z:np.stack([H(q) for q in E])[(acaso(X,Y,Z)*3).astype(int)],LUZ,var=0);[o.cris(x,z,0,24,E,s0=x,t=LUZ) for x,z in((-52,-46),(52,-46))];o.crn(0,58,-30,3,ab=9,al=14)
def machado(g,x,y,z,k=1,s=1):   # machado de duas lâminas, em pé
    g.caixa((x-1.5*k,y,z-1.5),(x+1.5*k,y+30*k,z+1.5),'#5a3820');[g.livre((x-13*k,y+15*k,z-2),(x+13*k,y+33*k,z+2),lambda X,Y,Z:(abs(X-x)<12*k)&(abs(Y-y-24*k)<(2+abs(X-x)/k*.55)*k)&(abs(X-x)>1.5*k)&(abs(Z-z)<1.4),pix((ACO,ACO,ACOC)),METAL,var=0)]
def torre(o):
    o.n(1).chao(80,80,CH);torreo(o,0,0,30,56,0);machado(o.g,0,56,0);o.g.cap((0,0,22),(0,56,14),0.1,.1,'#000') if 0 else 0;[o.b(0,20-y*.12,10,2,y,2,TROH) for y in range(4,54,7)]
    o.n(2);o.b(0,0,30,30,0,26,O_['par']);[o.b(a*14,c*14,7,7,0,28,TRO) for a in(-1,1) for c in(-1,1)];o.porta('f',0,0,15,12,18,marco=TROH);o.cav(0,24,18,1.8)
    o.n(3);[o.b(a*15,c*15,3.4,3.4,58,26,TRO) for a in(-1,1) for c in(-1,1)];o.pir(0,0,50,50,83,28,COU);o.cruz(0,0,50,50,83,28,14);[o.ban('f',0,34,19,12,16)]
    o.n(4);[(o.b(s*27,4,14,22,0,18,FER,METAL),o.c(s*27,4,6,18,14,ACO,METAL,r2=.6)) for s in(-1,1)];[o.espeto(l,LADO[l][0]*18,40,LADO[l][1]*18,12) for l in 'tde'];machado(o.g,-24,18,18,.7);machado(o.g,24,18,18,.7)
    o.n(5);machado(o.g,0,104,0,1.1);[(o.c(s*20,32,5,0,7,FER,METAL),o.fogo(s*20,7,32,4,13)) for s in(-1,1)];[o.mastro(s*22,-22,56,26,12) for s in(-1,1)]
def tambor(o):
    def tam(x,z,r,h,y=0):o.c(x,z,r,y,h,O_['par']);o.c(x,z,r+1,y+h-3,4,pix(('#d8c09a','#e4cfaa','#efdcbc')));[o.c(x,z,r+1,y+q,3,m,t) for q,m,t in((2,AZP,0),(h*.5,OURO,METAL),(h-7,AZP,0))];[o.g.cap((x+np.cos(a)*(r+.6),y+4,z+np.sin(a)*(r+.6)),(x+np.cos(a+.3)*(r+.6),y+h-4,z+np.sin(a+.3)*(r+.6)),.8,.8,'#e8d8b0') for a in np.arange(0,6.2,.63)]
    o.n(1).chao(130,130,CH);o.b(0,0,48,48,0,6,TAB);tam(0,0,20,24,6);[o.g.cap((s*4,31,4),(s*16,34,14),1.6,1.6,'#5a3820') for s in(-1,1)]
    o.n(2);tam(-42,26,12,16);tam(42,26,12,16);o.fogueira(0,50,5)
    o.n(3);[o.b(s*32,-30,7,7,0,62,TRO) for s in(-1,1)];o.b(0,-30,82,7,58,7,TROH);[o.cav(s*32,64,-28,2) for s in(-1,1)];o.c(0,-30,1,1,1,OURO) if 0 else 0;g=o.g;g.livre((-20,14,-34),(20,54,-24),lambda X,Y,Z:np.hypot(X,Y-34)<19,lambda X,Y,Z:np.where((np.hypot(X,Y-34)>16)[...,None],H(OUROE),np.where((np.hypot(X,Y-34)<5)[...,None],H('#2b62cf'),pix(('#d8c09a','#e4cfaa','#efdcbc'))(X,Y,Z))),var=0);[o.b(s*12,-30,1.6,1.6,50,10,'#c9ad74') for s in(-1,1)]
    o.n(4);torreo(o,-52,-34,16,44);torreo(o,52,-34,16,44);[(o.c(s*24,46,5,0,7,FER,METAL),o.fogo(s*24,7,46,4,13)) for s in(-1,1)]
    o.n(5);[traco(o.g,[(s*34,62,-30),(s*56,76,-30),(s*50,104,-28),(s*30,118,-26)],5,1.6,PAL['osso'][2]) for s in(-1,1)];o.cav(0,66,-26,5);tam(-24,58,8,12) if 0 else 0;o.mastro(0,-34,62,40,20);[o.ban('f',s*52,14,-24,1,1) if 0 else None for s in(1,)];o.b(0,0,56,56,-1,4,PE);[o.cris(s*56,44,0,18,('#ffb23e','#ffd860','#fff0a0'),t=LUZ) for s in(-1,1)] if 0 else 0
def saque(o):
    o.n(1).chao(150,130,CH);o.tenda(-28,-20,30,0,46,COU);o.ouro(20,18,0,14,12);o.caixote(38,8);o.fogueira(-6,44,5)
    o.n(2);o.tenda(34,-28,26,0,40,COUE);o.barril(50,18);o.barril(46,30);o.saco(4,26,0,5);o.saco(34,28,0,5)
    o.n(3);o.carrinho(52,48);o.ouro(16,22,0,19,20);o.b(22,30,14,9,0,8,'#6e4629');o.b(22,30,15,10,6,2,OURO,METAL);o.b(22,27,14,4,8,8,'#6e4629');o.ouro(22,31,7,5,5);torreo(o,-60,-38,16,44)
    o.n(4);o.pali(-70,-20,-70,56,22);o.pali(-70,58,-24,60,22);[o.cav(x,24,62,2) for x in(-58,-34)];o.mastro(34,-28,40,30,18);o.b(-40,36,22,16,0,3,TAB);[o.b(-46+i*7,36,4,3,3,14,c,METAL) for i,c in enumerate((ACO,OURO,ACO))]
    o.n(5);o.tenda(0,-48,34,0,66,COU,porta=None);o.mastro(0,-48,72,26,20);o.ouro(14,20,0,26,30);[o.b(x,z,5,5,y,5,c,CRISTAL) for x,z,y,c in((10,34,14,RUB),(24,28,18,ESM),(4,26,18,AZG))];o.c(16,20,4,28,8,OURO,METAL,r2=6);o.mastro(-60,-38,70,18,14);[(o.c(x,62,5,0,7,FER,METAL),o.fogo(x,7,62,4,13)) for x in(-12,30)]
F=dict(sede=sede,garimpo=garimpo,lar=lar,loja=loja,quartel=quartel,arcano=arcano,arsenal=arsenal,colosso=colosso,altarh=altarh,torre=torre,tambor=tambor,saque=saque)
if __name__=='__main__':roda('orc',F,sys.argv[1:])
