# construções dos anões: granito maciço cortado na montanha, ouro, runas acesas e fornalhas
from p_orc import *
GR=ped(('#565b66','#626874','#6e7480','#7b818d'),'#33363f');GRC=ped(('#7d828c','#898e97','#959aa3','#a2a7af'),'#4c5059');MON=man(('#4e535d','#5b606b','#696e79','#7a7f8a'),5);ARD=tel(('#3a3f4c','#454b59','#505766','#5c6374'));AZT=tel();DO=pix((OUROE,OURO,OURO,OUROC));RUNA='#7fe8ff';PA=piso(('#5a5f69','#666b76','#727782','#7e838e'),'#3b3f48')
A_=dict(base=GR,par=GR,quina=GRC,marco=GRC,luz=('#ff9a2e','#ffb545','#ffd06a'),cx='#2f333b')
def friso(o,x,z,w,d,y,h=3):return o.b(x,z,w,d,y,h,DO,METAL)
def bloco_(o,x,z,w,d,y,h,ch=5):   # corpo de pedra com cantos chanfrados e base larga
    o.b(x,z,w+8,d+8,y-1 if y<2 else y,6,GR);o.b(x,z,w,d-ch*2,y,h,GR);o.b(x,z,w-ch*2,d,y,h,GR);[o.b(x+a*(w/2-ch*.8),z+c*(d/2-ch*.8),ch*1.2,ch*1.2,y,h,GRC) for a in(-1,1) for c in(-1,1)];return o
def lage(o,x,z,w,d,y,h=16,topo=.45,az=1):   # telhado baixo de lajes com borda de ouro
    o.b(x,z,w+6,d+6,y,3,GRC);friso(o,x,z,w+7,d+7,y+3,2);o.pir(x,z,w+4,d+4,y+5,h,ARD,topo=topo);az and [o.b(x,z,min(az*16,w)*1.,(d+4)*((1-i/h)*(1-topo)+topo)+2,y+5+i,4.4,AZP) for i in range(0,int(h),4)];o.b(x,z,(w+4)*topo,(d+4)*topo,y+5+h,2,DO,METAL);return o
def portao(o,x,z,w,h,y=0,luz=0):   # portão de pedra com runas
    o.b(x,z,w+22,10,y,h+12,GRC);o.b(x,z,w+26,12,y+h+10,5,GR);friso(o,x,z,w+27,13,y+h+15,2);o.f('f',x,y,z+5,-w/2,w/2,0,h,-9,2,'#120d0a',0,'-');[o.f('f',x,y,z+5,a,b,h-k,h,-9,0,GRC) for a,b,k in((-w/2,-w/2+4,7),(w/2-4,w/2,7),(-w/2,-w/2+8,3),(w/2-8,w/2,3))]
    if not luz:o.f('f',x,y,z+5,-w/2,w/2,0,h,-9,-5,met('acoesc',8),METAL);o.f('f',x,y,z+5,-1,1,0,h,-6,-4,DO,METAL);[o.f('f',x,y,z+5,a*w*.25-3,a*w*.25+3,h*.4,h*.4+6,-6,-4,DO,METAL) for a in(-1,1)]
    [o.runa('f',x+s*(w/2+6),y+h*.45,z+5,k,RUNA) for s,k in((-1,'T'),(1,'Y'))];o.runa('f',x,y+h+4,z+5,'S',RUNA);return o
def lanterna(o,x,z,h=16):o.b(x,z,8,8,0,h,GRC);o.b(x,z,10,10,h,2,GR);o.b(x,z,6,6,h+2,6,'#ffb53a',LUZ);[o.b(x+a*4,z+c*4,2,2,h+2,6,ACOE,METAL) for a in(-1,1) for c in(-1,1)];o.b(x,z,10,10,h+8,3,DO,METAL);return o
def marco(o,x,z,k=1.,y=0,tipo='martelo'):   # monumento de pedra e ouro: martelo, elmo, picaretas ou pilar de runa
    g=o.g;p=lambda a,b,c:(x+a*k,y+b*k,z+c*k);q=lambda a,b,w,d,yy,h,m=GRC,t=0:o.b(x+a*k,z+b*k,w*k,d*k,y+yy*k,h*k,m,t);AC=pix((ACOE,ACO,ACO,ACOC));q(0,0,24,20,0,5,GR);q(0,0,20,16,5,6);q(0,0,21,17,10,2,DO,METAL)
    if tipo=='martelo':
        q(0,0,5,5,12,26,VIGA);[q(0,0,7,7,a,2.4,DO,METAL) for a in(13,22,31)];q(0,0,24,14,36,14,AC,METAL);[(q(s*11,0,4,16,35,16,DO,METAL),q(s*14,0,3,11,38,10,AC,METAL)) for s in(-1,1)];q(0,0,6,15,35,16,DO,METAL);q(0,0,7,7,50,3,DO,METAL);o.runa('f',x,y+39*k,z+8*k,'T',RUNA,e=1.1*k)
    elif tipo=='elmo':
        g.livre(p(-13,12,-12),p(13,42,12),lambda X,Y,Z:np.where(Y<y+27*k,(abs(X-x)<11*k)&(abs(Z-z)<9.6*k)&(abs(X-x)+abs(Z-z)<17*k),((X-x)/11.6/k)**2+((Z-z)/10.4/k)**2+((Y-y-27*k)/12/k)**2<1),AC,METAL,var=0);g.caixa(p(-6.4,12,5),p(6.4,26,12),'#0f1218',var=0);[g.caixa(p(s*4-1.6,20,8),p(s*4+1.6,22.4,9.4),RUNA,LUZ,var=0) for s in(-1,1)];g.caixa(p(-1.6,16,8),p(1.6,29,12),OURO,METAL);q(0,0,24,21,26,3,DO,METAL);q(0,0,3.4,19,35,6,DO,METAL);[g.caixa(p(s*9-2.4,12,6),p(s*9+2.4,25,11),AC,METAL,var=0) for s in(-1,1)]
        for s in(-1,1):g.elip(p(s*12,29,0),(3.4*k,4*k,4*k),OUROC,METAL,var=0);traco(g,[p(s*12,29,0),p(s*20,32,0),p(s*24,40,2),p(s*21,49,4)],3.2*k,.8*k,PAL['osso'][3])
    elif tipo=='picaretas':
        for s in(-1,1):
            a=np.array((s*17,13,-s*1.8));b=np.array((-s*17,43,-s*1.8));g.cap(p(*a),p(*b),2*k,2*k,VIGA,var=0);u=(b-a)/np.linalg.norm(b-a);v=np.array((u[1],-u[0],0));c=b-u*3;[traco(g,[p(*(c+q*v*11-u*5)),p(*(c+q*v*6-u*.6)),p(*(c+u))],.9*k,2.6*k,DO,METAL) for q in(-1,1)];g.elip(p(*c),(3.6*k,3.6*k,3.4*k),AC,METAL,var=0)
        g.livre(p(-9,13,-5),p(9,33,9),lambda X,Y,Z:abs(X-x)/8.4/k+abs(Z-z-3*k)/6/k+abs(Y-y-23*k)/10/k<1,lambda X,Y,Z:np.stack([H(c) for c in('#ffb52e','#ffd860','#fff0a8')])[np.clip((acaso(np.floor(X/3),np.floor(Y/3),np.floor(Z/3))*3).astype(int),0,2)],LUZ,var=0)
    else:
        for i,(w,a,h) in enumerate(((14,12,16),(12,30,12),(10,44,8))):q(0,0,w,w*.84,a,h,GR if i%2==0 else GRC);q(0,0,w+2,w*.84+2,a+h,2,DO,METAL)
        o.runa('f',x,y+16*k,z+6*k,'X',RUNA,e=1.3*k);o.runa('f',x,y+33*k,z+5.2*k,'S',RUNA,e=1.1*k);g.livre(p(-6,54,-6),p(6,70,6),lambda X,Y,Z:abs(X-x)+abs(Z-z)<np.minimum((Y-y-53*k)*1.1,np.minimum(5*k,(y+70*k-Y)*.55)),pix(('#38a4f0','#7fe8ff','#dcfaff')),CRISTAL,var=0)
    return o
def chami(o,x,z,y,h,r=6):o.c(x,z,r,y,h,GR);o.c(x,z,r+2,y+h-4,4,DO,METAL);o.c(x,z,r-2,y+h,1.5,BRASA,LUZ);return o
def sede(o):
    o.n(1).chao(156,146,PA);o.rocha(0,-44,58,58,MON,s0=3);o.rocha(-46,-36,26,40,MON,s0=9);o.rocha(48,-38,24,34,MON,s0=21);bloco_(o,0,-10,62,44,0,40);portao(o,0,14,22,28);[o.ban('f',s*25,8,12,11,24) for s in(-1,1)];o.n(1,2);lage(o,0,-10,62,44,40,14)
    o.n(2);[(bloco_(o,s*48,-8,26,30,0,34),lage(o,s*48,-8,26,30,34,12)) for s in(-1,1)];[o.jan('f',s*48,14,7.5,9,12,A_['luz'],cx='#2f333b') for s in(-1,1)];[lanterna(o,s*22,40) for s in(-1,1)]
    o.n(3);bloco_(o,0,-14,52,40,40,32);[o.jan('f',s*15,50,6,10,15,A_['luz'],cx='#2f333b') for s in(-1,1)];o.ban('f',0,48,6,14,20);friso(o,0,-14,54,42,68,2);o.rocha(-24,-54,36,84,MON,s0=33);o.n(3,4);lage(o,0,-14,52,40,72,16)
    o.n(4);[marco(o,s*50,44,1.05,0,'martelo') for s in(-1,1)];[(bloco_(o,s*66,-26,16,24,0,56),lage(o,s*66,-26,16,24,56,12,az=.6)) for s in(-1,1)];o.b(0,44,30,34,-1,3,PA);[o.runa('f',s*26,46,6,k,RUNA) for s,k in((-1,'X'),(1,'T'))]
    o.n(5);bloco_(o,0,-16,40,32,72,26);lage(o,0,-16,40,32,98,18,.3);[o.jan('f',s*10,80,0,8,11,A_['luz'],cx='#2f333b') for s in(-1,1)];o.b(0,-16,6,6,122,10,DO,METAL);o.b(0,-16,20,10,130,9,DO,METAL);[chami(o,s*31,-22,68,30) for s in(-1,1)];o.rocha(28,-60,30,104,MON,s0=50);o.veio(.94);[o.b(s*13,58,3,24,0,1.5,DO,METAL) for s in(-1,1)]
def garimpo(o):
    o.n(1).chao(140,132,PA);rochedo(o,MON,66,50);o.veio(.9);portao(o,0,12,22,26,luz=1);o.b(0,8,20,4,0,24,'#120d0a');o.tri(0,16,60);o.carrinho(0,44)
    o.n(2);[lanterna(o,s*24,24) for s in(-1,1)];o.ouro(36,42,0,10,9);[o.b(36+i*7,56,6,11,0,4,DO,METAL) for i in range(3)]
    o.n(3);bloco_(o,-46,26,26,30,0,26);lage(o,-46,26,26,30,26,10);o.porta('f',-46,0,41,12,18,marco=GRC);chami(o,-52,18,38,14,4);o.veio(2)
    o.n(4);[o.b(44+s*12,10,5,5,0,56,GRC) for s in(-1,1)];o.b(44,10,36,8,54,6,GR);friso(o,44,10,38,10,60,2);o.b(44,10,1.6,1.6,24,32,'#c9ad74');o.b(44,10,14,14,14,10,met('ferro',9),METAL);o.ouro(44,10,22,7,7);[o.runa('f',44+s*12,34,12.5,'S',RUNA) for s in(-1,1)]
    o.n(5);o.rocha(4,-36,34,92,MON,s0=44);o.veio(.72);[o.cris(x,z,y,22,('#ffb52e','#ffd860','#fff0a8'),s0=x,t=METAL) for x,y,z in((-22,46,-10),(24,40,-12))];marco(o,0,-4,1.15,46,'picaretas');o.ouro(-14,54,0,10,12);o.ouro(20,56,0,9,10);[o.ban('f',s*22,8,18,1,1) if 0 else None for s in(1,)]
def lar(o):
    o.n(1).chao(140,126,PA);o.rocha(-10,-40,46,46,MON,s0=5);bloco_(o,-10,-12,54,40,0,28);lage(o,-10,-12,54,40,28,16,.4);o.porta('f',-10,0,8,16,20,marco=GRC);[o.jan('f',-10+s*18,10,8,9,11,A_['luz'],cx='#2f333b') for s in(-1,1)];o.barril(24,18,0,6,14);o.barril(37,20,0,6,14);chami(o,-28,-22,40,14,5)
    o.n(2);o.barril(30,20,14,6,13);o.c(-46,34,10,0,3,VIGA);o.c(-46,34,3,0,8,VIGA);o.c(-46,34,11,8,2,TAB);[o.b(-46+a,34+b,3,3,10,4,'#ffc23a') for a,b in((-4,2),(4,-2),(2,5))];[o.c(-46+a,34+b,3,0,6,VIGA) for a,b in((-15,4),(14,6),(2,16))]
    o.n(3);COB=met('cobre',10);o.c(44,-14,17,0,40,COB,METAL);o.cu(44,-14,17,40,14,COB,METAL);[o.c(44,-14,18,y,3,DO,METAL) for y in(6,34)];o.b(44,4,8,3,16,8,'#ffb53a',LUZ);traco(o.g,[(44,52,-14),(44,66,-14),(30,66,-14),(22,52,-12)],3,3,PAL['cobre'][2],METAL)
    o.n(4);bloco_(o,-10,-16,40,28,44,22);lage(o,-10,-16,40,28,66,14);[o.jan('f',-10+s*9,50,-2,8,11,A_['luz'],cx='#2f333b') for s in(-1,1)];[lanterna(o,x,42) for x in(-24,8)];o.barril(52,34,0,6,14);o.ban('f',-10,28,11,14,16) if 0 else 0
    o.n(5)   # caneca gigante
    o.c(-10,-16,15,82,26,TABV);[o.c(-10,-16,16,y,3,DO,METAL) for y in(84,102)];o.g.livre((-18,106,-32),(14,118,0),lambda X,Y,Z:np.hypot(X+10,Z+16)<16-2*acaso(np.floor(X/4),np.floor(Z/4))-(Y-108)*.9*(Y>110),pix(('#efe6cc','#fbf6e6','#ffffff')),var=0);traco(o.g,[(5,102,-16),(16,100,-16),(16,88,-16),(5,86,-16)],3,3,'#8a5a30');[o.ban('f',x,8,8.5,10,20) if 0 else None for x in(1,)];o.ban('f',-48,1,1,1,1) if 0 else 0;marco(o,56,10,.7,0,'pilar');[o.barril(x,52,0,6,14) for x in(24,38)]
def loja(o):
    o.n(1).chao(140,130,PA);bloco_(o,0,-16,66,50,0,38);lage(o,0,-16,66,50,38,12,.6);o.g.livre((-16,2,8),(16,36,16),lambda X,Y,Z:np.hypot(X,Y-18)<16,met('aco',8),METAL);o.g.livre((-13,4,16),(13,32,18),lambda X,Y,Z:np.hypot(X,Y-18)<12,DO,METAL);[o.g.cap((0,18,18),(np.cos(a)*11,18+np.sin(a)*11,18),1.6,1.6,ACOE,METAL) for a in np.arange(0,6.2,1.05)];o.bola(0,18,19,3,ACOC,METAL)
    o.n(2);[o.b(-42+i*8,30,7,14,0,5,DO,METAL) for i in range(3)];[o.b(-38+i*8,30,7,14,5,5,DO,METAL) for i in range(2)];[lanterna(o,s*24,36) for s in(-1,1)]
    o.n(3);[(bloco_(o,s*46,-18,22,34,0,46),lage(o,s*46,-18,22,34,46,12,az=.8)) for s in(-1,1)];[o.ban('f',s*46,14,0,12,24) for s in(-1,1)];o.b(-34,30,7,14,10,5,DO,METAL)
    o.n(4);o.ouro(38,38,0,13,14);o.b(16,50,16,10,0,8,'#6e4629');o.b(16,50,17,11,6,2,DO,METAL);o.ouro(16,50,7,6,5);bloco_(o,0,-18,44,32,52,18);[o.runa('f',q*13,58,-1.5,k,RUNA,e=1.6) for q,k in((-1,'T'),(0,'X'),(1,'S'))];o.n(4,4);lage(o,0,-18,44,32,70,12)
    o.n(5);lage(o,0,-18,44,32,70,8,.7);o.b(0,-18,26,18,80,8,DO,METAL);[o.b(q*9,-18,8,16,88,7,DO,METAL) for q in(-1,0,1)];[o.b(q*5,-18,8,14,95,7,DO,METAL) for q in(-1,1)];o.b(0,-18,8,12,102,7,OUROC,METAL);marco(o,-58,40,.8,0,'pilar');marco(o,58,40,.8,0,'pilar');[o.b(x,z,4,4,y,4,c,CRISTAL) for x,z,y,c in((36,44,8,RUB),(42,36,12,ESM),(16,51,13,AZG))]
def quartel(o):
    ESC=lambda x,y,z,r=10,c=DO:(o.g.livre((x-r,y-r,z-1),(x+r,y+r,z+3),lambda X,Y,Z:np.hypot(X-x,Y-y)<r,lambda X,Y,Z:np.where((np.hypot(X-x,Y-y)>r*.78)[...,None],H(OUROC),np.where(((abs(X-x)<r*.16)|(abs(Y-y)<r*.16))[...,None],H(OURO),AZP(X,Y,Z))),METAL,var=0),o.bola(x,y,z+3,r*.25,OUROC,METAL))
    o.n(1).chao(150,136,PA);bloco_(o,0,-20,86,44,0,34);lage(o,0,-20,86,44,34,18,.4);portao(o,0,3,20,24);[ESC(s*32,20,2.5) for s in(-1,1)]
    o.n(2);suporte(o,-48,30);boneco(o,46,34);boneco(o,58,22);[lanterna(o,s*20,28) for s in(-1,1)]
    o.n(3);[(bloco_(o,s*54,-24,24,34,0,50),lage(o,s*54,-24,24,34,50,12,az=.8),ESC(s*54,34,-6,9)) for s in(-1,1)]
    o.n(4);[marco(o,s*32,50,.85,0,'elmo') for s in(-1,1)];bloco_(o,0,-22,46,32,54,20);[o.jan('f',q*13,59,-6,9,11,A_['luz'],cx='#2f333b') for q in(-1,1)];o.n(4,4);lage(o,0,-22,46,32,74,12)
    o.n(5);lage(o,0,-22,46,32,74,12,.6);ESC(0,102,-22,20);o.b(0,-24,8,8,86,8,GRC);[o.g.cap((s*22,86,-26),(-s*20,122,-26),1.6,1.6,VIGA,var=0) for s in(-1,1)];[o.g.livre((-s*20-8,112,-28),(-s*20+8,128,-24),lambda X,Y,Z,x=-s*20:(abs(X-x)<8)&(abs(Y-120)<3+abs(X-x)*.6),pix((ACO,ACOC)),METAL,var=0) for s in(-1,1)];[chami(o,s*54,-30,66,16,5) for s in(-1,1)]
def arcano(o):
    o.n(1).chao(140,136,PA);o.c(0,0,50,0,5,GR);o.c(0,0,40,4,2,GRC);o.g.livre((-34,5,-34),(34,6.5,34),lambda X,Y,Z:(abs(np.hypot(X,Z)-31)<1.2)|(abs(np.hypot(X,Z)-18)<1)|((np.hypot(X,Z)<31)&(np.hypot(X,Z)>18)&(np.floor(np.arctan2(Z,X)*6/np.pi*2)%3==0)&(acaso(np.floor(X/2),np.floor(Z/2))>.45)),RUNA,LUZ,'novo' if 0 else '+',var=0)
    for i in range(3):a=np.pi*(-.5+(i-1)*.36);x,z=np.cos(a)*44,np.sin(a)*44;o.b(x,z,15,12,0,40+(i==1)*14,GR);o.b(x,z,17,14,40+(i==1)*14,4,DO,METAL);[o.runa('f',x,q,z+6,'TYXS'[(i+j)%4],RUNA,e=1.6) for j,q in enumerate((10,24))]
    o.n(2);[(o.b(s*46,4,13,13,0,34,GR),o.b(s*46,4,15,15,34,4,DO,METAL),o.runa('f',s*46,14,10.5,'X',RUNA,e=1.6)) for s in(-1,1)]
    o.n(3);[(o.b(s*34,38,12,12,0,26,GR),o.b(s*34,38,14,14,26,4,DO,METAL),o.runa('f',s*34,10,44,'S',RUNA,e=1.4),o.fogo(s*34,30,38,4,12,FA)) for s in(-1,1)];o.c(0,0,12,6,6,GRC);o.c(0,0,9,12,5,DO,METAL)
    o.n(4);o.b(0,-42,96,11,58,9,GR);friso(o,0,-42,98,13,67,3);[o.ban('f',s*34,26,-36,12,30) for s in(-1,1)];o.runa('f',0,60,-36,'Y',RUNA)
    o.n(5);g=G(40,60,40,30);g.livre((-12,-20,-12),(12,24,12),lambda X,Y,Z:abs(X)+abs(Z)<np.minimum(11,np.minimum((Y+20)*.8,(24-Y)*.6)),lambda X,Y,Z:np.stack([H(q) for q in('#38a4f0','#7fe8ff','#dcfaff')])[np.clip((acaso(X,Y,Z)*1.4+(Y+20)/30).astype(int),0,2)],CRISTAL,var=0);o.solto['n5helice0']=(g,(0,46,0),None);[marco(o,s*58,-34,.95,0,'pilar') for s in(-1,1)];o.b(0,-42,18,14,70,14,GR);o.runa('f',0,71,-34.5,'X',RUNA,e=2.2);o.b(0,-42,20,16,84,4,DO,METAL)
def canhao(o,x,z,y=0,k=1.,c='cobre',ax=1):   # canhão apontado para a frente
    M=met(c,40);o.g.cap((x,y+13*k,z-10*k),(x,y+19*k,z+18*k),6*k,4.6*k,M,METAL,var=0);o.g.cap((x,y+18.4*k,z+14*k),(x,y+19.4*k,z+19*k),6*k,6*k,DO,METAL,var=0);o.g.cap((x,y+19.6*k,z+18*k),(x,y+20.4*k,z+25*k),3*k,3*k,'#100c0a',0,var=0) if 0 else o.b(x,z+24*k,4,2,y+19*k,4,'#100c0a');[o.f(l,x+LADO[l][0]*7*k,y,z,-9*k,9*k,0,16*k,0,3,tab(l=3)) for l in'de'];[o.b(x,z-12*k,8*k,14*k,y+3,6*k,VIGA)];return o
def arsenal(o):
    o.n(1).chao(150,140,PA);bloco_(o,-18,-22,74,46,0,36);lage(o,-18,-22,74,46,36,16,.45);portao(o,-30,2,24,26);o.jan('f',4,12,2,11,13,A_['luz'],cx='#2f333b');[(o.barril(38,4+i*12,0,6,13,'vermelho')) for i in range(2)];canhao(o,44,40)
    o.n(2);canhao(o,12,40,c='ferro');[o.bola(-14+i*7,3.5,54,3.5,'#2c2f36',METAL) for i in range(3)];o.bola(-10,9,54,3.5,'#2c2f36',METAL);o.bola(-3,9,54,3.5,'#2c2f36',METAL);o.barril(38,8,13,6,13,'vermelho')
    o.n(3);o.c(46,-28,18,0,48,GR);o.c(46,-28,20,44,5,DO,METAL);o.cu(46,-28,17,49,15,met('cobre',9),METAL);canhao(o,46,-20,46,.9);chami(o,-44,-32,54,20)
    o.n(4);[lanterna(o,x,18) for x in(-48,-8)];o.ban('f',-30,44,6,1,1) if 0 else 0;marco(o,-56,34,.85,0,'martelo');bloco_(o,-18,-24,44,32,54,20);[o.jan('f',-18+q*11,60,-8,9,10,A_['luz'],cx='#2f333b') for q in(-1,1)];o.n(4,4);lage(o,-18,-24,44,32,74,12)
    o.n(5);lage(o,-18,-24,44,32,74,8,.75);o.c(-18,-24,14,84,8,GRC);M=met('cobre',12);o.g.cap((-18,96,-32),(-18,108,14),11,8,M,METAL,var=0);o.g.cap((-18,106.6,8),(-18,108.4,15),10.5,10.5,DO,METAL,var=0);o.g.cap((-18,108,14),(-18,109,19),5,5,'#0e0a08',0,var=0);[o.f(l,-18+LADO[l][0]*11,84,-24,-10,10,0,18,0,4,GRC) for l in 'de'];[o.barril(x,54,0,6,13,'vermelho') for x in(28,60)]
def colosso(o):
    o.n(1).chao(158,150,PA);bloco_(o,0,-28,96,56,0,52);lage(o,0,-28,96,56,52,14,.6);o.f('f',0,0,4,-24,24,0,40,-30,4,'#120c08',0,'-');[o.f('f',0,0,4,a,b,0,44,-1,3,GRC) for a,b in((-30,-24),(24,30))];o.f('f',0,40,4,-30,30,0,8,-1,4,GRC);friso(o,0,4,62,6,48,2);[o.b(q*9,16,3,76,-.5,2,ACO,METAL) for q in(-1,1)];[o.b(0,z,26,4,-.5,1.5,VIGAH) for z in range(-14,56,8)];o.b(0,-24,46,3,0,36,BRASA,LUZ);chami(o,-36,-40,66,20,7)
    o.n(2);chami(o,36,-40,66,20,7);[lanterna(o,s*36,20) for s in(-1,1)];o.barril(-52,24);o.b(52,30,18,12,0,8,met('ferro',9),METAL);[o.b(52,30,16,10,8,2,ACO,METAL)]
    o.n(3)   # caldeira nova saindo no carrinho
    M=met('cobre',10);o.b(0,26,30,44,5,5,met('ferro',10),METAL);[o.g.cap((s*14,5,26+q),(s*18,5,26+q),5,5,pix((ACOE,ACO)),METAL,var=0) for s in(-1,1) for q in(-15,0,15)];o.g.cap((0,22,12),(0,22,42),12,12,M,METAL,var=0);[o.g.livre((-15,8,z-1.4),(15,37,z+1.4),lambda X,Y,Z:abs(np.hypot(X,Y-22)-12.4)<1.4,DO,METAL,var=0) for z in(12,27,42)];o.g.cap((0,22,49),(0,22,54),6,5,'#ffc23a',LUZ,var=0);o.g.livre((-9,13,53),(9,31,56),lambda X,Y,Z:abs(np.hypot(X,Y-22)-7)<1.6,DO,METAL,var=0);o.c(0,14,4,33,14,ACOE,METAL);o.c(0,14,6,45,3,DO,METAL);o.c(0,34,3,33,6,DO,METAL);traco(o.g,[(11,26,30),(17,30,30),(17,38,18),(5,38,14)],2,2,PAL['cobre'][2],METAL);[o.ban('f',s*46,16,0,14,26) for s in(-1,1)]
    o.n(4);[(bloco_(o,s*64,-28,22,44,0,66),lage(o,s*64,-28,22,44,66,12,az=.8)) for s in(-1,1)];g=G(50,50,12,25);dente=lambda r,n:lambda X,Y,Z:(lambda q,a:(q<r+3.4*(np.cos(a*n)>0))&(q>r*.35))(np.hypot(X,Y),np.arctan2(Y,X));g.livre((-22,-22,-3),(22,22,3),dente(16,10),DO,METAL,var=0);o.solto['n4gira']=(g,(-30,62,9),None);g=G(40,40,12,20);g.livre((-18,-18,-3),(18,18,3),dente(11,8),pix((ACOE,ACO,ACOC)),METAL,var=0);o.solto['n4gira2']=(g,(-1,64,9),None)
    o.n(5);bloco_(o,0,-32,56,38,72,24);lage(o,0,-32,56,38,96,14,.4);[o.f('f',q*17,78,-13,-6,6,0,12,-1,1,BRASA,LUZ) for q in(-1,0,1)];[(o.c(s*64,-36,10,78,34,GR),o.c(s*64,-36,12,106,6,DO,METAL),o.c(s*64,-36,8,112,2,BRASA,LUZ)) for s in(-1,1)];traco(o.g,[(-30,84,-20),(-52,84,-20),(-58,70,-10),(-58,40,-3)],3.6,3.6,PAL['cobre'][2],METAL)
def altarh(o):
    o.n(1).chao(136,130,PA);[o.b(0,0,w,w*.9,y,6,GR if i%2 else GRC) for i,(w,y) in enumerate(((92,0),(74,6)))];o.esc(0,33,24,4,3,5,GRC);AB=met('acoesc',30);o.b(0,-2,30,18,12,10,AB,METAL);o.b(0,-2,18,12,22,10,AB,METAL);o.b(0,-2,46,20,32,12,pix((ACOE,ACO,ACO,ACOC)),METAL);o.g.cap((-22,38,-2),(-38,41,-2),6,2,ACO,METAL,var=0);friso(o,0,-2,47,21,36,2);o.runa('f',0,24,4.5,'S',RUNA)
    o.n(2);[(lanterna(o,a*40,c*34,22)) for a in(-1,1) for c in(-1,1)]
    o.n(3);o.g.cap((10,46,-2),(30,86,-2),2.6,2.6,VIGA,var=0);[o.b(0,0,0,0,0,0,DO)] if 0 else 0;o.b(6,-2,14,24,44,14,pix((ACOE,ACO,ACOC)),METAL);friso(o,6,-2,15,25,49,3);o.runa('f',6,1,1,'X') if 0 else 0;[o.b(np.cos(a)*18,-2+np.sin(a)*8,2,2,44+(a%2)*3,2,'#ffb53a',LUZ) for a in np.arange(0,6,.8)]
    o.n(4);[marco(o,s*54,-20,1.25,0,'elmo') for s in(-1,1)];o.b(0,-46,80,12,0,56,GR);friso(o,0,-46,84,14,56,3);[o.ban('f',s*24,22,-40,13,28) for s in(-1,1)]
    o.n(5);o.b(0,-46,56,12,59,20,GR);friso(o,0,-46,60,14,79,3);[o.runa('f',q*15,62,-40,k,RUNA,e=2) for q,k in((-1,'Y'),(0,'T'),(1,'X'))];[o.fogo(s*40,30,34,5,18) for s in(-1,1)];o.cu(0,-46,14,82,12,DO,METAL);[(o.b(s*36,-46,12,14,59,20,GRC),o.fogo(s*36,79,-46,5,18)) for s in(-1,1)]
def torre(o):
    o.n(1).chao(80,80,PA);bloco_(o,0,0,38,38,0,46);o.b(0,0,48,48,44,6,GRC);friso(o,0,0,49,49,49,2);o.ame(0,0,48,48,51,GRC,8,6);o.porta('f',0,0,19,13,19,marco=GRC);canhao(o,0,2,50,1,'ferro')
    o.n(2);[o.runa(l,LADO[l][0]*19,30,LADO[l][1]*19,k,RUNA,e=1.6) for l,k in zip('fdet','TXYS')];[lanterna(o,s*20,32,10) for s in(-1,1)]
    o.n(3);[o.b(a*20,c*20,7,7,51,30,GRC) for a in(-1,1) for c in(-1,1)];o.b(0,-20,40,6,51,30,GR);lage(o,0,0,46,46,81,14,.4)
    o.n(4);[(o.c(s*28,0,13,0,34,GR),o.c(s*28,0,15,32,4,DO,METAL),canhao(o,s*28,0,34,.7)) for s in(-1,1)];o.ban('f',0,26,20,1,1) if 0 else 0
    o.n(5);bloco_(o,0,0,24,24,100,14);lage(o,0,0,24,24,114,12,.2,az=.7);[o.jan(l,LADO[l][0]*12,103,LADO[l][1]*12,8,9,A_['luz'],cx='#2f333b') for l in'ftde'];o.b(0,0,4,4,132,8,DO,METAL);[o.ban('f',s*20,58,24,8,20) for s in(-1,1)];canhao(o,0,8,50,1.25)
def runas(o):
    o.n(1).chao(140,130,PA);bloco_(o,-10,-20,60,42,0,32);lage(o,-10,-20,60,42,32,14,.4);portao(o,-10,1,18,22);[o.runa('f',-10+s*23,12,1.5,k,RUNA,e=1.6) for s,k in((-1,'X'),(1,'S'))];o.b(42,20,12,18,0,8,GR);o.b(42,20,10,22,8,6,pix((ACOE,ACO)),METAL)
    o.n(2);[(o.b(x,42,12,5,0,20,GRC),o.runa('f',x,7,44.5,k,RUNA,e=1.6)) for x,k in((-50,'T'),(-34,'Y'),(-18,'S'))]
    o.n(3);o.c(44,-22,16,0,14,GR);o.c(44,-22,13,12,3,'#7fe8ff',LUZ);o.fogo(44,14,-22,9,26,FA);[(o.b(44+a*17,-22+c*17,5,5,0,42,GRC)) for a in(-1,1) for c in(-1,1)];lage(o,44,-22,36,36,42,10,.5)
    o.n(4);bloco_(o,-10,-24,38,28,51,18);[o.jan('f',-10+q*9,56,-10,8,9,('#5ac8ff','#9ae4ff','#dcf6ff'),cx='#2f333b') for q in(-1,1)];o.ban('f',-10,22,3,1,1) if 0 else 0;[lanterna(o,x,26) for x in(-28,8)];o.n(4,4);lage(o,-10,-24,38,28,69,12)
    o.n(5);lage(o,-10,-24,38,28,69,6,.8);o.b(-10,-24,26,12,77,40,GR);friso(o,-10,-24,28,14,117,4);o.runa('f',-10,84,-18,'T',RUNA,e=4.4);g=G(70,20,70,10);[g.caixa((np.cos(a)*28-3,-5,np.sin(a)*28-3),(np.cos(a)*28+3,5,np.sin(a)*28+3),RUNA,LUZ) for a in np.arange(0,6.2,1.05)];o.solto['n5helice']=(g,(-10,100,-24),None);marco(o,56,48,.75,0,'pilar')
def fundicao(o):
    LV=lambda X,Y,Z:mist('#ff8a10','#fff08a',np.round(acaso(np.floor(X/2),np.floor(Y/3),np.floor(Z/2))*3)/3)
    o.n(1).chao(144,130,PA);bloco_(o,-16,-24,56,44,0,34);lage(o,-16,-24,56,44,34,12,.5);o.f('f',-16,0,-2,-13,13,0,22,-14,4,'#120c08',0,'-');o.f('f',-16,0,-13,-12,12,0,20,-1,1,BRASA,LUZ);[o.f('f',-16,0,-2,a,b,0,24,-1,3,GRC) for a,b in((-17,-13),(13,17))];o.f('f',-16,22,-2,-17,17,0,4,-1,3,GRC);chami(o,-32,-34,46,22,7);o.b(-16,18,10,38,0,4,GRC);o.b(-16,18,6,36,3,2,LV,LUZ);o.b(-16,42,22,14,0,6,GRC);o.b(-16,42,18,10,5,2,LV,LUZ)
    o.n(2);[o.b(18+i*9,48,8,14,0,5,DO,METAL) for i in range(3)];[o.b(22+i*9,48,8,14,5,5,DO,METAL) for i in range(2)];chami(o,0,-34,46,22,7);o.carrinho(-52,30)
    o.n(3)   # cadinho despejando
    [o.b(46+s*16,-8,6,6,0,56,GRC) for s in(-1,1)];o.b(46,-8,44,8,54,6,GR);friso(o,46,-8,46,10,60,2);[o.b(46+s*9,-8,2,2,42,14,ACOE,METAL) for s in(-1,1)];o.c(46,-8,11,28,16,met('ferro',8),METAL,r2=13);o.c(46,-8,10.5,42,2.4,LV,LUZ);o.b(46,5,5,4,6,36,LV,LUZ);o.b(46,8,24,18,0,7,GRC);o.b(46,8,20,14,6,2,LV,LUZ)
    o.n(4);bloco_(o,-16,-28,40,30,51,20);o.f('f',-16,56,-13,-12,12,0,10,-1,1,BRASA,LUZ);lage(o,-16,-28,40,30,71,12);[lanterna(o,x,22) for x in(-46,14)] if 0 else [lanterna(o,-44,8)];o.ban('f',-36,8,-1,8,22)
    o.n(5);o.c(-54,-30,14,0,84,GR);o.c(-54,-30,16,80,6,DO,METAL);o.c(-54,-30,11,86,2,BRASA,LUZ);o.fogo(-54,86,-30,8,20);[o.c(-54,-30,15.4,y,3,DO,METAL) for y in(20,50)];[o.b(26+i*9,48,8,14,10,5,DO,METAL) for i in range(1)];o.ouro(50,40,0,13,14);traco(o.g,[(-54,64,-18),(-54,64,0),(-54,20,6),(-54,4,8)],3.4,3.4,PAL['cobre'][2],METAL);marco(o,58,-44,1.1,0,'martelo')
F=dict(sede=sede,garimpo=garimpo,lar=lar,loja=loja,quartel=quartel,arcano=arcano,arsenal=arsenal,colosso=colosso,altarh=altarh,torre=torre,runas=runas,fundicao=fundicao)
if __name__=='__main__':roda('anao',F,sys.argv[1:])
