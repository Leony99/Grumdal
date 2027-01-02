# construções dos elfos: árvores vivas, madeira clara, telhas de folha, flores azuis e luz da lua
from p_morto import *
CAE=cas(('#6a4c34','#7a593d','#8b6847','#9c7852'));BET=cas(('#c8bfa8','#d6cdb6','#e2dac5','#efe8d6'));FLR=lambda X,Y,Z:np.where((acaso(np.floor(X/3),np.floor(Y/3),np.floor(Z/3))>.86)[...,None],AZP(X,Y,Z),fol()(X,Y,Z));FLC=lambda X,Y,Z:np.where((acaso(np.floor(X/3),np.floor(Y/3),np.floor(Z/3))>.8)[...,None],AZP(X,Y,Z),fol(('#4a8a34','#5a9c3c','#6cb048','#84c45a'))(X,Y,Z))
FT=tel(('#2f6e34','#3a8040','#48934c','#5aa65a'));GRA=man(('#4c7a34','#58893c','#659a46','#74a852'));MCL=tab(('#a88a5c','#b89a6a','#c8ab7a','#d6bb8c'),5,1);LUA=('#5cb4ee','#86d0f8','#bfe8fc');OU=pix((OUROE,OURO,OUROC));PEL=ped(('#9aa49c','#a8b2a9','#b6bfb6','#c4ccc3'),'#6e7a70');SOL=('#f8c860','#ffd984','#ffe8ac')
E_=dict(base=PEL,par=MCL,quina=BET,marco=BET,luz=SOL,cx='#7a5a34',viga=None)
def tronco(o,x,z,h,r,r2=None,m=CAE,y=0,raiz=1,torto=0):   # tronco com raízes
    r2=r2 or r*.62;o.g.livre((x-r-4,y,z-r-4),(x+r+4,y+h,z+r+4),lambda X,Y,Z:np.hypot(X-x-torto*np.sin((Y-y)/h*3),Z-z)<(r+(r2-r)*((Y-y)/h)**.7)*(1+.12*np.sin(np.arctan2(Z-z,X-x)*5+Y*.06)),m,var=0)
    if raiz:[traco(o.g,[(x+np.cos(a)*r*.7,y+r*.9,z+np.sin(a)*r*.7),(x+np.cos(a)*r*1.4,y+r*.4,z+np.sin(a)*r*1.4),(x+np.cos(a+.2)*r*2.1,y,z+np.sin(a+.2)*r*2.1)],r*.34,r*.12,'#7a593d') for a in np.arange(.3,6.4,1.05)]
    return o
def galho(o,P,r=4,m='#7a593d'):traco(o.g,P,r,r*.45,m);return o
def casinha(o,x,z,r,y,h,ht=None,luz=SOL,porta=1,az=1):   # casa redonda de madeira clara com telhado de folhas em bico
    o.c(x,z,r+2,y-1 if y<2 else y,4,PEL if y<2 else CAE);o.c(x,z,r,y,h,MCL);[o.b(x+np.cos(a)*r,z+np.sin(a)*r,3,3,y,h,BET) for a in np.arange(.39,6.4,.785)];ht=ht or r*1.7
    for i in range(0,int(ht),3):q=(1-i/ht)**1.45;o.c(x,z,(r+7)*q+.6,y+h+i,3,FT)
    if az:[[o.b(x+np.cos(a)*(r+6)*(1-i/ht)**1.45,z+np.sin(a)*(r+6)*(1-i/ht)**1.45,5,5,y+h+i+1,3.4,AZP) for i in range(0,int(ht*.7),3)] for a in(.785,2.356,3.927,5.498)]
    o.b(x,z,2,2,y+h+ht-2,7,OU,METAL);[o.jan(l,x+LADO[l][0]*r,y+h*.34,z+LADO[l][1]*r,6,h*.4,luz,cruz=0,arco=0,cx='#7a5a34') for l in('de' if porta else 'fde')];porta and o.porta('f',x,y,z+r-1,9,h*.72,marco=BET,m=MCL,fer=0,luz=0);return o
def luzinha(o,x,y,z,c=SOL[1],r=2.4):o.g.elip((x,y,z),(r,r*1.3,r),c,LUZ);return o
def cogu(o,x,z,h=10,r=6,c=('#3a78e0','#5a96f0')):o.c(x,z,r*.36,0,h,pix(CREME));o.cu(x,z,r,h,r*.8,lambda X,Y,Z:np.where((acaso(np.floor(X/2),np.floor(Y/2),np.floor(Z/2))>.86)[...,None],H('#f4f8ff'),pix(c)(X,Y,Z)));return o
def flor(o,x,z,n=5,r=7,c='#5a96f0'):o.mato(x,z,r,6);[(o.b(x+np.cos(i*2.4)*r*.6,z+np.sin(i*2.4)*r*.6,1,1,0,7+i%3,'#3f8a38'),o.b(x+np.cos(i*2.4)*r*.6,z+np.sin(i*2.4)*r*.6,3,3,7+i%3,2,c),o.b(x+np.cos(i*2.4)*r*.6,z+np.sin(i*2.4)*r*.6,1,1,9+i%3,1,'#ffe07a')) for i in range(n)];return o
def pedra(o,x,z,h,w=11,m=None):o.g.livre((x-w,0,z-w),(x+w,h+2,z+w),lambda X,Y,Z:(abs(X-x)<w/2*(1-Y/h*.22)-acaso(np.floor(Y/5),3)*.8)&(abs(Z-z)<w*.36*(1-Y/h*.15))&(Y<h-abs(X-x)*.35),m or man(('#7e8a82','#8c988f','#9aa69d','#a9b4ab'),4),var=0);return o
def lua(o,x,y,z,r,c=LUA,t=LUZ,e=3):o.g.livre((x-r,y-r,z-e/2),(x+r,y+r,z+e/2),lambda X,Y,Z:(np.hypot(X-x,Y-y)<r)&(np.hypot(X-x-r*.42,Y-y-r*.22)>r*.82),pix(c) if t==LUZ else c,t,var=0);return o
def coroa(o,x,y,z,R,H,rz=None,base=None,mg='#7a593d',n=0):   # copa redonda e larga: três andares de tufos, com os galhos que os seguram; cada nível tem a sua, mais larga que a de antes
    rz=rz or R;n=n or max(6,int(R/7));by=y-R*.5 if base is None else base
    for i in range(n):
        a=.35+i*6.2832/n;q=.36+.05*np.sin(i*2.7);dy=H*.07*np.sin(i*1.9);px,pz=x+np.cos(a)*R*.66,z+np.sin(a)*rz*.66;traco(o.g,[(x,by,z),(x+np.cos(a)*R*.3,(by+y)/2+R*.05,z+np.sin(a)*rz*.3),(px,y+dy,pz)],R*.075,R*.04,mg)
        o.copa(px,y+dy,pz,(R*q,R*q*.62,rz*q),FLR);o.copa(px-R*.03,y+dy+R*q*.34,pz+rz*.04,(R*q*.66,R*q*.44,rz*q*.66),FLC)
    o.copa(x,y+H*.24,z,(R*.66,H*.36,rz*.66),FLR)
    for i in range(max(5,n-2)):a=.9+i*6.2832/max(5,n-2);o.copa(x+np.cos(a)*R*.38,y+H*(.44+.05*np.sin(i*2.3)),z+np.sin(a)*rz*.38,(R*.33,H*.25,rz*.33),FLC if i%2 else FLR)
    o.copa(x,y+H*.68,z,(R*.36,H*.3,rz*.36),FLR);o.copa(x-R*.08,y+H*.8,z+rz*.06,(R*.22,H*.2,rz*.22),FLC);return o
def sede(o):
    o.n(1).chao(150,144,GRA);tronco(o,0,-22,96,20,13);o.porta('f',0,0,-2,18,28,marco=BET,m=MCL,fer=0);[o.jan('f',x,y,-4,8,11,SOL,cruz=0,cx='#7a5a34') for x,y in((-3,42),)];[o.ban('f',s*16,6,0,9,22) for s in(-1,1)];[flor(o,x,z) for x,z in((-44,40),(46,36))]
    o.n(1,2);coroa(o,0,98,-22,36,40,base=72)
    o.n(3,4);coroa(o,0,110,-22,54,46,base=78)
    o.n(2);casinha(o,-44,2,15,0,24);casinha(o,44,-4,15,0,24);[pedra(o,x,z,8,14) for x,z in((-14,34),(12,40))]
    o.n(3);o.c(0,-22,34,54,4,TABV if 0 else MCL,oco=20);[o.b(np.cos(a)*32,-22+np.sin(a)*32,2,2,58,8,BET) for a in np.arange(0,6.2,.4)];o.c(0,-22,34,65,2,BET,oco=3);casinha(o,0,8,10,58,18,porta=0);
    o.n(4)   # pontes e casas nos galhos
    casinha(o,-46,-40,12,62,18,porta=0);casinha(o,46,-38,12,66,18,porta=0);tronco(o,-46,-40,60,7,6,BET);tronco(o,46,-38,64,7,6,BET);[o.b(s*30,-34,18,8,60+(s>0)*2,2,MCL) for s in(-1,1)];[luzinha(o,s*x,58-abs(x-30)*.4,-29) for s in(-1,1) for x in(24,30,36)];[(o.b(s*24,50,8,8,0,26,BET),luzinha(o,s*24,31,50,SOL[1],4)) for s in(-1,1)]
    o.n(5);tronco(o,0,-22,24,13.5,10,raiz=0,y=92);coroa(o,0,118,-22,76,54,60,base=86);lua(o,0,132,40,17);[o.ban('f',s*20,64,13,9,22) for s in(-1,1)] if 0 else 0;o.c(0,42,14,0,5,PEL,oco=3);o.c(0,42,11,2,2.4,pix(LUA),LUZ);[flor(o,x,z,6,8) for x,z in((-58,44),(58,50),(-26,58),(30,62))];[o.ban('d' if s>0 else 'e',s*13,30,-22,10,26) for s in(-1,1)]
def garimpo(o):
    o.n(1).chao(140,130,GRA);M=man(('#6a7a68','#788874','#869682','#95a490'),4);rochedo(o,M);o.veio(.92);[traco(o.g,[(s*13,0,16),(s*15,20,14),(s*8,33,12),(0,36,12)],4.4,3.4,'#7a593d') for s in(-1,1)];[traco(o.g,[(s*8,34,12),(s*26,44,-4),(s*36,24,6),(s*40,0,14)],4,2.4,'#8b6847') for s in(-1,1)];o.tri(0,16,60);o.carrinho(0,46);flor(o,-34,44)
    o.n(2);tronco(o,-6,-26,40,11,7,raiz=0,y=38);[cogu(o,x,z,h) for x,z,h in((30,34,10),(40,28,14),(34,46,7))];o.ouro(28,54,0,8,8)
    o.n(2,3);coroa(o,-6,86,-26,33,32,base=66)
    o.n(4,4);coroa(o,-6,90,-26,44,36,base=68)
    o.n(3);casinha(o,48,-2,14,0,24);[(o.b(s*22,34,3,3,0,20,BET),luzinha(o,s*22,23,34)) for s in(-1,1)]
    o.n(4);[o.cris(x,z,y,18,('#ffb52e','#ffd860','#fff0a8'),s0=x,t=METAL) for x,y,z in((-34,22,0),(22,34,-8),(-52,0,20))];galho(o,[(-6,70,-26),(-30,74,-10),(-44,70,14)],5);o.b(-44,14,1.4,1.4,24,46,'#c9b98a');o.c(-44,14,8,16,9,MCL,oco=2);o.ouro(-44,14,20,7,7);o.ban('f',0,38,14,10,18)
    o.n(5);tronco(o,-6,-26,20,8,7,raiz=0,y=74);coroa(o,-6,98,-26,60,42,52,base=74);o.veio(2);[luzinha(o,x,y,z) for x,y,z in((-20,66,-2),(16,74,0),(28,70,-6),(-32,62,10))];[flor(o,x,z,6) for x,z in((54,40),(-56,40))];tronco(o,20,-40,60,6,4,BET,raiz=0);lua(o,2,72,4,11,OU,METAL)
def lar(o):
    o.n(1).chao(130,126,GRA);tronco(o,0,-14,64,14,9);
    for i in range(0,26,2):o.b(-34,20,24*(1-i/26)+1.5,22,i,2,AZP if i%8<4 else pix(CREME))
    o.f('f',-34,0,31,-4,4,0,14,-1,1,pix(SOL),LUZ);o.fogueira(6,34,5)
    o.n(1,2);coroa(o,0,70,-14,33,32,base=48)
    o.n(3,4);coroa(o,0,80,-14,45,36,base=54);tronco(o,0,-14,14,9,8,raiz=0,y=62)
    o.n(2);casinha(o,34,14,14,0,22);[(o.b(x,z,2,2,0,18,BET),luzinha(o,x,20,z)) for x,z in((-14,46),(20,46))]
    o.n(3);o.c(0,-14,27,38,3,MCL,oco=16);[o.b(np.cos(a)*25,-14+np.sin(a)*25,2,2,41,7,BET) for a in np.arange(0,6.2,.5)];o.c(0,-14,27,47,1.6,BET,oco=2.5);casinha(o,-4,12,10,41,16,porta=0);[o.b(14,14-i*0,7,2,i*4,1.6,BET) for i in range(10)];[o.b(14+s*3.6,14,1.4,1.4,0,40,'#c9b98a') for s in(-1,1)]
    o.n(4);tronco(o,-46,-30,52,8,6,BET);casinha(o,-46,-30,13,50,18,porta=0);[o.b(-24-i*3,-22-i*.6,2.4,7,44+abs(i-3)*.8,2,MCL) for i in range(6)];tronco(o,46,-32,44,8,6,BET);casinha(o,46,-32,13,42,18,porta=0);[o.b(24+i*3,-22-i*.8,2.4,7,42+abs(i-3)*.6,2,MCL) for i in range(5)]
    o.n(5);tronco(o,0,-14,36,9.5,8,raiz=0,y=62);coroa(o,0,100,-14,66,46,56,base=72);casinha(o,2,-14,12,62,16,porta=0) if 0 else 0;[luzinha(o,np.cos(a)*24,34,-14+np.sin(a)*24) for a in np.arange(.2,3.3,.5)];[flor(o,x,z,6) for x,z in((-52,34),(54,36),(0,56))];o.ban('f',-4,20,1,10,20) if 0 else o.ban('f',0,14,0,10,22);lua(o,0,108,42,13)
def loja(o):
    o.n(1).chao(140,120,GRA);P=lis(TA,CREME,6);[o.b(a*26,-8+c*14,4,4,0,34,BET) for a in(-1,1) for c in(-1,1)];[o.b(0,-8,(66-i*3.4),(44-i*2.4),34+i,1.2,P) for i in range(0,16)];o.b(0,8,50,9,0,11,MCL);o.b(0,8,54,12,11,2,BET);[o.cris(x,8,13,h,c,n=3,r=2.4,s0=x) for x,h,c in((-18,10,LUA),(0,13,('#4fe08a','#a0ffc4','#e0ffee')),(18,10,('#c07aff','#dcb0ff','#f6e8ff')))]
    o.n(2);[(o.b(-48+s*11,24,3,3,0,26,BET)) for s in(-1,1)];[o.b(-48,24,32-i*3,24-i*2.4,26+i*1.4,1.6,lis('#4aa050',CREME,5)) for i in range(9)];o.b(-48,30,26,8,0,10,MCL);frutas(o,-48,30,10,['#d83a5a','#e8a030','#8a5ad0','#5ac0d0']);flor(o,-24,40)
    o.n(3);tronco(o,0,-42,60,11,7);[(o.b(x,20,1,1,46-abs(x)*.1,10,'#c9b98a'),luzinha(o,x,44,20)) for x in()]
    o.n(3,4);coroa(o,0,72,-42,38,34,34,base=48)
    o.n(4);casinha(o,48,-8,15,0,26);[o.g.cap((x,40-6*np.sin((x+44)/88*np.pi),34),(x+8,40-6*np.sin((x+52)/88*np.pi),34),.7,.7,'#c9b98a',var=0) for x in range(-44,44,8)];[luzinha(o,x,36-6*np.sin((x+44)/88*np.pi),34,c) for x,c in zip(range(-36,44,12),('#ffe08a','#8ad8ff','#ffb0d0')*3)];[o.b(s*46,34,3,3,0,42,BET) for s in(-1,1)]
    o.n(5);tronco(o,0,-42,26,7.5,6,raiz=0,y=58);coroa(o,0,86,-42,60,42,38,base=62);o.c(12,46,12,0,5,PEL,oco=3);o.c(12,46,9,2,2.4,pix(LUA),LUZ);[o.cris(x,z,0,26,LUA,s0=x) for x,z in((-60,-10),(62,24))];o.ban('f',0,18,-30,10,20) if 0 else 0;lua(o,0,92,-2,13);[cogu(o,x,z,h) for x,z,h in((-34,48,12),(-42,52,8),(56,44,13))];casinha(o,-44,-34,14,0,34)
def rosto(o,x,y,z,k=1.,luz='#ffd860',c='#4a3422'):   # rosto de árvore antiga na frente do tronco
    [(o.b(x+s*8*k,z,7*k,3,y,5*k,'#22160e'),o.b(x+s*8*k,z+1,4*k,3,y+1,3*k,luz,LUZ),o.g.cap((x+s*2*k,y+6*k,z+1),(x+s*14*k,y+9*k,z),2.2*k,1.8*k,CAE,var=0)) for s in(-1,1)];o.g.cap((x,y+3*k,z),(x,y-7*k,z+4*k),2.6*k,3.4*k,CAE,var=0);o.b(x,z+.5,16*k,3,y-15*k,4*k,'#22160e');o.g.livre((x-13*k,y-36*k,z-3),(x+13*k,y-14*k,z+4*k),lambda X,Y,Z:(Y>y-(16+18*acaso(np.floor((X-x)/2.4),4)*(1-abs(X-x)/(18*k)))*k)&(abs(X-x)<12*k)&~((abs(X-x)<8*k)&(Y>y-15*k)),fol(('#5a7a4a','#688a56','#789a64','#8aac74')),var=0);return o
def quartel(o):
    o.n(1).chao(150,136,GRA);tronco(o,0,-20,66,21,15);rosto(o,0,44,-1);suporte(o,48,26);alvo(o,-50,30)
    o.n(1,2);coroa(o,0,76,-20,36,34,base=54)
    o.n(3,4);coroa(o,0,82,-20,47,38,base=56)
    o.n(2);[galho(o,[(s*14,40,-16),(s*36,48,-4),(s*42,34,8),(s*40,22,16)],7) for s in(-1,1)];[o.copa(s*36,56,-6,12,FLR) for s in(-1,1)];flor(o,-26,46)
    o.n(3);casinha(o,-52,-30,14,0,30);casinha(o,52,-30,14,0,30);[o.ban('f',s*36,14,10,1,1) if 0 else None for s in(1,)]
    o.n(4);[(pedra(o,s*24,46,30,12),o.runa('f',s*24,12,50,'Y','#8ad8ff',e=1.4)) for s in(-1,1)];boneco(o,-50,52);[(o.b(s*60,34,3,3,0,26,BET),luzinha(o,s*60,30,34)) for s in(-1,1)]
    o.n(5);tronco(o,0,-20,26,15,11,raiz=0,y=64);coroa(o,0,94,-20,68,48,56,base=66);[traco(o.g,[(s*16,112,4),(s*31,134,10),(s*27,150,12)],3.6,1.6,'#c8bfa8') for s in(-1,1)];[traco(o.g,[(s*28,129,8),(s*42,142,12)],2.6,1.2,'#c8bfa8') for s in(-1,1)];[o.ban('f',s*40,0,18,11,20) for s in(-1,1)];[flor(o,x,z,6) for x,z in((30,60),(0,58))];o.cris(-64,50,0,20,LUA);o.cris(64,52,0,20,LUA)
def arcano(o):
    o.n(1).chao(140,130,GRA);tronco(o,0,-26,58,18,12,BET);rosto(o,0,40,-9,.9,'#8ad8ff');RX=fol(('#4a5ab0','#5a70c8','#6c88dc','#8aa4ee'));o.FR=RX;o.c(0,34,20,0,6,PEL,oco=4);o.c(0,34,16,2,2.6,pix(LUA),LUZ);o.c(0,34,4,2,12,PEL);o.c(0,34,8,13,3,PEL);o.bola(0,18,34,3,LUA[2],LUZ)
    o.n(1,2);coroa(o,0,68,-26,34,32,base=48,mg='#c8bfa8')
    o.n(3,4);coroa(o,0,75,-26,45,36,base=50,mg='#c8bfa8')
    o.n(2);[(pedra(o,x,z,h,11),o.runa('f',x,h*.4,z+4,k,'#8ad8ff',e=1.3)) for x,z,h,k in((-40,22,26,'T'),(40,22,26,'S'))];flor(o,-26,54);flor(o,28,54)
    o.n(3);casinha(o,-46,-24,14,0,28,luz=LUA);casinha(o,46,-24,14,0,28,luz=LUA)
    o.n(4);[traco(o.g,[(s*30,0,46),(s*32,30,44),(s*18,50,42),(0,56,42)],3.6,2.4,'#d6cdb6') for s in(-1,1)];[o.copa(s*22,50,42,7,FLR) for s in(-1,1)];lua(o,0,48,44,8);[o.cris(x,z,0,18,LUA,s0=x) for x,z in((-60,10),(60,10))]
    o.n(5);tronco(o,0,-26,28,12,9,BET,raiz=0,y=56);coroa(o,0,88,-26,64,46,50,base=60,mg='#c8bfa8');g=G(100,20,100,10);[g.elip((np.cos(a)*40,3*np.sin(a*2),np.sin(a)*40),(3,4,3),LUA[1],LUZ) for a in np.arange(0,6.2,.785)];o.solto['n5helice']=(g,(0,70,-26),None);lua(o,0,104,26,15);[luzinha(o,x,y,z,LUA[1]) for x,y,z in((-18,50,0),(18,52,0),(-26,58,-10))]
def semente(o,x,z,k=1.,luz='#b8ffb8'):   # semente gigante de onde nasce um Ent, num berço de raízes
    g=o.g;[traco(g,[(x+np.cos(a)*9*k,1,z+np.sin(a)*9*k),(x+np.cos(a+.5)*13*k,4*k,z+np.sin(a+.5)*13*k),(x+np.cos(a+1.1)*14*k,2*k,z+np.sin(a+1.1)*14*k),(x+np.cos(a+1.5)*19*k,0,z+np.sin(a+1.5)*19*k)],3.2*k,1.2*k,'#7a593d') for a in np.arange(.2,6.4,.9)]
    g.elip((x,17*k,z),(10.6*k,14*k,10.6*k),pix(('#b8904e','#c8a05c','#d6b06c','#e2c080')),var=0);o.runa('f',x,11*k,z+10.6*k,'Y',luz,e=1.3*k)
    g.livre((x-13*k,22*k,z-13*k),(x+13*k,35*k,z+13*k),lambda X,Y,Z:((X-x)/12.4/k)**2+((Y-22*k)/11/k)**2+((Z-z)/12.4/k)**2<1,man(('#5a4028','#6e4f32','#82603e','#96724c'),2),var=0);traco(g,[(x,32*k,z),(x+2*k,38*k,z),(x-1*k,44*k,z+1)],1.8*k,1*k,'#5a8a34');[g.elip((x+s*5*k,(44+s)*k,z+1),(5*k,1.6*k,3*k),fol(('#4a8a34','#5a9c3c','#6cb048','#84c45a')),var=0) for s in(-1,1)];return o
class Ancia:   # árvore retorcida: cordões de madeira que se enrolam num tronco só e se abrem em galhos
    def __init__(s,o,x,z,H,r0,r1,n,giro,e0,e1,cs,vao=0,fase=.3):s.o,s.x,s.z,s.H,s.r0,s.r1,s.n,s.giro,s.e0,s.e1,s.cs,s.vao,s.fase=o,x,z,H,r0,r1,n,giro,e0,e1,cs,vao,fase
    def p(s,i,t,f=0):
        a=s.fase+i*6.2832/s.n+s.giro*t;r=s.r1+(s.r0-s.r1)*(1-min(t,1))**2.4+np.sin(t*9+i*2.1)*s.e0*.22+f;k=s.r0*.22
        return (s.x+np.sin(t*4.4)*k+np.cos(a)*r,s.H*t,s.z+np.cos(t*3.7)*k*.6-k*.6+np.sin(a)*r)
    def tronco(s,t0,t1,q=9):
        for i in range(s.n):
            T=np.linspace(t0,t1,q);e=lambda t:(s.e0+(s.e1-s.e0)*t)*(1+.16*np.sin(t*14+i*1.7))
            [s.o.g.cap(s.p(i,a),s.p(i,b),e(a),e(b),s.cs[i%len(s.cs)],var=.09) for a,b in zip(T,T[1:])]
        m=lambda X,Y,Z:np.hypot(X-s.x-np.sin(Y/s.H*4.4)*s.r0*.22,Z-s.z)<(s.r1+(s.r0-s.r1)*np.clip(1-Y/s.H,0,1)**2.4)*.86
        s.o.g.livre((s.x-s.r0-4,s.H*t0,s.z-s.r0-4),(s.x+s.r0+4,s.H*t1,s.z+s.r0+4),m,s.cs[-1],var=.1);return s
    def enrola(s,t0,t1,n,giro,e,fora,cs,fase=0):   # cipós grossos que se cruzam por cima, no sentido contrário
        for i in range(n):
            T=np.linspace(t0,t1,16);P=[]
            for t in T:a=fase+i*6.2832/n+giro*t+.35*np.sin(t*11+i);r=s.r1+(s.r0-s.r1)*(1-min(t,1))**2.4+fora+1.6*np.sin(t*13+i*2);k=s.r0*.22;P.append((s.x+np.sin(t*4.4)*k+np.cos(a)*r,s.H*t,s.z+np.cos(t*3.7)*k*.6-k*.6+np.sin(a)*r))
            [s.o.g.cap(a,b,e*(1+.25*np.sin(j*1.3+i)),e*(1+.25*np.sin((j+1)*1.3+i)),cs[i%len(cs)],var=.09) for j,(a,b) in enumerate(zip(P,P[1:]))]
        return s
    def raizes(s,L):   # cada cordão continua pelo chão, serpenteando e se dividindo
        for i in range(s.n):
            x,_,z=s.p(i,0);a=np.arctan2(z-s.z,x-s.x)
            if abs(np.angle(np.exp(1j*(a-np.pi/2))))<s.vao:a+=s.vao*(1 if a>np.pi/2 else -1)
            l=L*(.8+.2*((i*3)%4)/3);P=[(s.x+np.cos(a+b)*r,y,s.z+np.sin(a+b)*r) for r,y,b in((s.r0*.8,s.e0*1.6,0),(s.r0+l*.25,s.e0*.8,.1),(s.r0+l*.55,s.e0*.45,-.1),(s.r0+l*.8,.6,.06),(s.r0+l,-1.5,-.08))]
            traco(s.o.g,P,s.e0*.95,s.e0*.25,s.cs[i%len(s.cs)],var=.09)
            for k,b in((1,.3),(2,-.32)):q=P[k];c=a+b*1.6;traco(s.o.g,[q,(q[0]+np.cos(c)*l*.22,q[1]*.5,q[2]+np.sin(c)*l*.22),(q[0]+np.cos(c-b)*l*.42,-1,q[2]+np.sin(c-b)*l*.42)],s.e0*.5,s.e0*.16,s.cs[(i+1)%len(s.cs)],var=.09)
        return s
    def galhos(s,t,ids,L,h,r,m,m2,gros=.8,meio=.7):   # galho torto com uma forquilha e um tufo em cada ponta
        for j,i in enumerate(ids):
            A=s.p(i,t);B=s.p(i,t-.04);a=np.arctan2(A[2]-s.z,A[0]-s.x);l=L*(.86+.14*((j*2)%3));e=(s.e0+(s.e1-s.e0)*t)*gros;d=lambda u,b,y:(A[0]+np.cos(a+b)*l*u,A[1]+h*y,A[2]+np.sin(a+b)*l*u);v=.5 if j%2 else -.5
            P=[B,d(.22,v*.3,.3),d(.5,v,.34),d(.76,v*.5,.72),d(1,v*.15,1)];traco(s.o.g,P,e,e*.35,s.cs[j%len(s.cs)],var=.09);F=d(.82,v*2,.95);traco(s.o.g,[P[2],d(.66,v*1.7,.5),F],e*.6,e*.28,s.cs[(j+1)%len(s.cs)],var=.09)
            for q,k in((P[-1],1),(F,.8),(P[3],meio),(d(.95,-v*1.5,1.25),.62)):s.o.copa(q[0],q[1]+r*.3*k,q[2],(r*k,r*.6*k,r*k),m);s.o.copa(q[0]-r*.12,q[1]+r*.62*k,q[2]+r*.1,(r*.66*k,r*.44*k,r*.66*k),m2)
        return s
def cipo(o,x,y,z,L,c='#b8ffb8'):   # cipó com uma luz na ponta
    o.g.livre((x-2.5,y-L,z-2.5),(x+2.5,y,z+2.5),lambda X,Y,Z:(abs(X-x)<.7)&(abs(Z-z)<.7)|(np.hypot(X-x,Z-z)<2.2)&(acaso(np.floor(Y/3),np.floor(X),np.floor(Z))>.72),fol(('#4a8a34','#5a9c3c','#6cb048','#84c45a')),var=0);return luzinha(o,x,y-L-1,z,c,1.9)
def arsenal(o):   # a árvore anciã, mãe dos Ents: cordões de raiz embolados num tronco só, com a porta de luz
    CS=('#5a3c26','#8a6644','#6b4a30','#a07a52','#4a3220');CV=('#b08c5e','#7a5a3a','#94703f');A=Ancia(o,0,-14,112,23,11,7,3.4,7,4.8,CS,.62,.2);o.n(1).chao(150,140,GRA);A.tronco(0,.42).enrola(.0,.42,5,-3.6,3.1,5.4,CV,.5).raizes(38);[o.g.elip(A.p(i+.5,t,3),(5.4,4.6,5.4),CS[i%5],var=.1) for i,t in((3,.2),(5,.3),(1,.33),(6,.12))]
    o.g.livre((-9,0,-4),(9,30,34),lambda X,Y,Z:(abs(X)<8.4)&(Y<17)|(np.hypot(X,(Y-17)*.72)<8.4)&(Y>=17),0,0,'-',var=0);o.g.livre((-9,0,-5),(9,30,-2.5),lambda X,Y,Z:(abs(X)<8.4)&(Y<17)|(np.hypot(X,(Y-17)*.72)<8.4)&(Y>=17),pix(('#8aff9a','#b8ffb8','#eaffd8')),LUZ,var=0)
    [(traco(o.g,[(s*15,0,18),(s*11.4,9,15),(s*12,18,11),(s*6,28,8),(-s*3,34,5)],3.6,2,'#a07a4e',var=.1),traco(o.g,[(s*20,0,15),(s*14,12,14),(s*14,24,9),(s*9,36,6)],3,1.6,CS[1],var=.1)) for s in(-1,1)]
    o.n(1,2);A.galhos(.42,(0,1,2,3,4,5,6),21,14,16,FLR,FLC);o.copa(0,68,-14,(24,16,24),FLR);o.copa(-3,79,-11,(16,10,16),FLC)
    o.n(2);semente(o,46,36,.95);[cogu(o,x,z,h) for x,z,h in((-38,44,12),(-46,50,8),(-30,52,7))]
    o.n(3);A.tronco(.4,.68).enrola(.4,.68,5,-3.6,2.9,4.6,CV,.5).galhos(.62,(0,1,2,3,4,5,6),35,18,18,FLR,FLC,.95);o.copa(0,100,-14,(34,17,34),FLR);o.copa(14,112,-20,(18,11,18),FLC);o.copa(-13,114,-10,(20,12,20),FLC)
    o.n(4);casinha(o,-58,-38,12,0,26);semente(o,-50,24,1.1);[(o.b(s*27,34,3,3,0,31,BET),o.ban('f',s*27,9,35.5,11,20)) for s in(-1,1)]
    for i in(1,3,5):P=[A.p(i+.5+.3*np.sin(t*24+i),t,6) for t in np.linspace(.3,.66,16)];[o.g.cap(a,b,1,1,'#9affaa',LUZ,var=0) for a,b in zip(P,P[1:])]
    o.n(5);A.tronco(.66,1,7).galhos(.84,(0,1,2,3,4,5,6),42,22,20,FLR,FLC,.95).galhos(.97,(0,2,3,5,6),28,28,18,FLR,FLC,.9);o.copa(0,132,-14,(42,20,42),FLR);o.copa(0,152,-14,(28,15,28),FLR);o.copa(-4,164,-11,(18,11,18),FLC);[o.copa(np.cos(a)*30,140+5*np.sin(a*2),-14+np.sin(a)*30,(15,10,15),FLC) for a in(.4,1.5,2.7,3.9,5.2)]
    [cipo(o,np.cos(a)*r,y,-14+np.sin(a)*r,L) for a,r,y,L in((.5,46,92,22),(1.15,40,90,16),(1.9,42,92,24),(2.6,50,94,18),(3.5,46,94,22),(5.9,48,92,18))]
    g=G(110,24,110,12);[g.elip((np.cos(a)*44,5*np.sin(a*3),np.sin(a)*44),(2.2,3,2.2),'#b8ffb8',LUZ) for a in np.arange(0,6.2,.7)];o.solto['n5helice']=(g,(0,58,-14),None)
    [pedra(o,x,z,24,11) for x,z in((-20,60),(20,60))];[o.runa('f',x,9,64,k,'#8aff9a',e=1.3) for x,k in((-20,'S'),(20,'Y'))];casinha(o,60,-38,12,0,26);[flor(o,x,z,6) for x,z in((66,12),(-68,0))]
def colosso(o):   # clareira: espelho d'água redondo, pedras em roda e a galhada do Cervo no meio
    o.n(1).chao(150,140,GRA);AG=pix(('#4aa8e0','#6cc4f0','#9adcf8'));o.c(0,-4,44,0,2,PEL);o.c(0,-4,40,1,2,AG);o.c(0,-4,41,0,4,PEL,oco=3.6);o.c(0,-4,19,0,5,PEL);o.b(0,24,16,26,0,4.4,PEL);[o.b(0,z,16,1,3.6,1.2,'#8d978f') for z in(16,24,32)]
    [pedra(o,np.cos(a)*56,-6+np.sin(a)*50,h,14) for a,h in zip(np.radians((196,222,246,294,318,344)),(28,38,46,46,38,28))];flor(o,-46,44);flor(o,46,44)
    o.n(2);g=o.g;GA=pix(('#b8923e','#cfa94e','#e4c26a'))
    o.c(0,-4,14,5,5,BET);o.c(0,-4,11,10,8,PEL,r2=8);o.c(0,-4,12,18,3,BET);o.c(0,-4,12.6,20.6,1.4,OU,METAL,oco=2);o.runa('f',0,10,6,'Y','#8ad8ff',e=1);g.elip((0,25,-4),(7,5,6),GA,METAL,var=0)
    for s in(-1,1):traco(g,[(s*3,26,-4),(s*13,33,-6),(s*23,46,-6),(s*24,62,-4),(s*17,74,-2)],3.6,1.1,GA,METAL);traco(g,[(s*13,33,-6),(s*16,42,2),(s*13,50,7)],2.3,.9,GA,METAL);traco(g,[(s*23,46,-6),(s*33,53,-4),(s*35,64,-3)],2.5,.9,GA,METAL);traco(g,[(s*24,60,-4),(s*31,69,-4),(s*31,78,-4)],2,.8,GA,METAL)
    o.n(3);[(Ancia(o,s*58,18,50,6.5,2.6,4,s*2.6,2.9,1.8,('#c8bfa8','#d9d0ba','#b8ad94','#e6dfcc','#a89c82'),0,s*.4+.9).tronco(0,1,10).raizes(9).galhos(.7,(0,1,2,3),12,8,9.5,FLR,FLC).galhos(.95,(0,1,2,3),10,10,11,FLR,FLC),o.copa(s*58,62,18,(15,10,15),FLR),o.copa(s*57,70,20,(10,7,10),FLC)) for s in(-1,1)];[o.runa('f',x,12,z,k,'#8ad8ff',e=1.5) for x,z,k in((-37.4,-34.2,'T'),(37.4,-34.2,'Y'))];[(o.c(x,z,4,2.4,1.2,pix(('#4a8a34','#6cb048'))),o.bola(x,4.6,z,1.8,'#f4f8ff')) for x,z in((-28,6),(27,-14),(-24,-22),(30,10))];o.bola(0,45,-5,7.4,LUA[2],LUZ)
    o.n(4);AG_=Ancia(o,0,-54,100,13,6.5,6,2.4,5,3.4,('#c8bfa8','#d9d0ba','#b8ad94','#e6dfcc','#a89c82'),0,.5);AG_.tronco(0,.8,12).raizes(18).galhos(.74,(0,1,2,3,4,5),30,16,16,FLR,FLC,.9);o.copa(0,98,-54,(32,16,24),FLR);o.copa(-4,110,-50,(20,11,17),FLC);[flor(o,x,z,6,8) for x,z in((-24,52),(24,52),(62,-4))]
    o.n(5);o.g.livre((-30,34,-16),(30,96,-11),lambda X,Y,Z:(np.hypot(X,Y-66)<27)&(np.hypot(X,Y-73)>25)&(Y<80),pix(LUA),LUZ,var=0) if 0 else lua(o,0,96,-14,17);AG_.tronco(.78,1,5).galhos(.93,(0,1,2,3,4,5),29,22,17,FLR,FLC,.95);o.copa(0,122,-54,(34,17,24),FLR);o.copa(0,138,-54,(23,13,20),FLR);o.copa(-3,148,-51,(15,9,14),FLC);[cipo(o,x,y,z,L,LUA[1]) for x,y,z,L in((-40,84,-44,20),(-27,82,-34,14),(28,82,-34,18),(42,84,-46,14))];g=G(100,16,100,8);[g.elip((np.cos(a)*40,3*np.sin(a*3),np.sin(a)*40),(2.2,3,2.2),LUA[1],LUZ) for a in np.arange(0,6.2,.785)];o.solto['n5helice']=(g,(0,30,-4),None);[(o.b(s*40,54,3,3,0,30,BET),o.ban('f',s*40,8,55.5,11,20)) for s in(-1,1)];[o.cris(x,z,0,22,LUA,s0=x) for x,z in((-66,0),(66,2))]
def altarh(o):
    o.n(1).chao(130,126,GRA);[o.c(0,0,r,y,5,PEL) for r,y in((44,0),(34,5))];o.c(0,-2,12,10,12,PEL,r2=9);o.c(0,-2,15,21,3,PEL);lua(o,0,46,-2,20);o.b(0,-2,4,4,23,5,OU,METAL)
    o.n(2);[(o.c(a*32,c*28,4,5,30,BET),luzinha(o,a*32,40,c*28,LUA[1],4)) for a in(-1,1) for c in(-1,1)]
    o.n(3);[traco(o.g,[(s*44,0,-30),(s*48,40,-32),(s*30,76,-30),(0,90,-30)],6,3.4,'#d6cdb6') for s in(-1,1)];[o.copa(s*38,64,-31,12,FLR) for s in(-1,1)];o.copa(0,92,-30,13,FLR);[o.ban('f',s*24,34,-27,1,1) if 0 else None for s in(1,)];[flor(o,x,z,6) for x,z in((-50,30),(50,30))]
    o.n(4);[(pedra(o,s*54,4,34,13),o.runa('f',s*54,14,9.5,k,'#8ad8ff',e=1.5)) for s,k in((-1,'S'),(1,'X'))];o.g.livre((-40,10,-40),(40,11.4,40),lambda X,Y,Z:(abs(np.hypot(X,Z)-26)<1.4),LUA[1],LUZ);[(o.b(s*20,44,3,3,0,28,BET),o.ban('f',s*20,6,45.6,10,20)) for s in(-1,1)]
    o.n(5);[tronco(o,s*50,-46,66,8,5,BET) for s in(-1,1)];[coroa(o,s*51,76,-46,31,30,base=56,mg='#c8bfa8') for s in(-1,1)];g=G(100,16,100,8);[g.livre((np.cos(a)*34-4,-6,np.sin(a)*34-4),(np.cos(a)*34+4,6,np.sin(a)*34+4),lambda X,Y,Z,a=a:abs(X-np.cos(a)*34)+abs(Z-np.sin(a)*34)<np.minimum(3.4,np.minimum(Y+6,6-Y)),pix(LUA),LUZ,var=0) for a in np.arange(0,6.2,.785)];o.solto['n5helice']=(g,(0,46,-2),None);o.g.livre((-4,96,-26),(4,112,-22),lambda X,Y,Z:abs(X)+abs(Y-104)*.6<4,pix(LUA),LUZ,var=0)
def torre(o):
    o.n(1).chao(84,84,GRA);tronco(o,0,0,56,14,11);rosto(o,0,42,13,.72);[galho(o,[(s*9,44,0),(s*22,52,2),(s*26,64,6)],5) for s in(-1,1)];o.bola(26,69,6,7,ROCHA)
    o.n(1,1);coroa(o,0,62,-2,26,25,base=50);o.copa(0,60,0,(17,9,17),FLR)
    o.n(2,3);coroa(o,0,76,-4,36,29,base=56);tronco(o,0,0,20,11,8,raiz=0,y=54)
    o.n(4,4);tronco(o,0,0,24,11,8,raiz=0,y=54);coroa(o,0,80,-4,43,33,base=58)
    o.n(2);[cogu(o,x,z,h,5) for x,z,h in((-26,20,9),(-20,27,6))];o.bola(-27,68,6,6,ROCHA)
    o.n(3);o.c(0,0,22,20,3,MCL,oco=10);[o.b(np.cos(a)*20,np.sin(a)*20,2,2,23,6,BET) for a in np.arange(0,6.2,.6)];o.c(0,0,22,28,1.6,BET,oco=2.4);[luzinha(o,np.cos(a)*21,17,np.sin(a)*21) for a in np.arange(.3,6.2,1.05)];[o.ban('f',s*13,0,14,1,1) if 0 else None for s in(1,)]
    o.n(4);[(pedra(o,s*30,18,22,10),o.runa('f',s*30,8,22,k,'#8ad8ff')) for s,k in((-1,'T'),(1,'S'))]
    o.n(5);tronco(o,0,0,34,11.5,8,raiz=0,y=54);coroa(o,0,86,-4,52,38,base=62);[traco(o.g,[(s*9,112,2),(s*21,134,4),(s*17,150,6)],3.4,1.4,'#e2dac5') for s in(-1,1)];[traco(o.g,[(s*19,129,4),(s*31,140,6)],2.4,1.2,'#e2dac5') for s in(-1,1)];lua(o,0,140,2,11);[o.cris(x,z,0,20,LUA,s0=x) for x,z in((-26,-24),(26,-24))];[(o.b(s*22,30,3,3,0,26,BET),o.ban('f',s*22,6,31.6,9,18)) for s in(-1,1)]
def poco(o):
    o.n(1).chao(120,120,GRA);o.c(0,0,30,0,10,PEL,oco=6);o.c(0,0,25,3,4,pix(LUA),LUZ);[flor(o,x,z) for x,z in((-42,28),(40,30))]
    o.n(2);[o.c(np.cos(a)*30,np.sin(a)*30,4,0,16,PEL) for a in np.arange(.785,6.3,1.57)];[luzinha(o,np.cos(a)*30,20,np.sin(a)*30,LUA[1],3.4) for a in np.arange(.785,6.3,1.57)]
    o.n(3);[traco(o.g,[(s*34,0,-6),(s*38,34,-8),(s*24,58,-8),(0,68,-8)],5,3,'#d6cdb6') for s in(-1,1)];[o.copa(s*30,50,-8,10,FLR) for s in(-1,1)];lua(o,0,56,-6,12);[cogu(o,x,z,h) for x,z,h in((46,-12,12),(50,0,8))]
    o.n(4);[(pedra(o,np.cos(a)*50,np.sin(a)*46,28,12),) for a in(3.6,4.3,5.1,5.8)];o.c(0,0,8,4,16,PEL,r2=5);o.c(0,0,12,19,3,PEL);o.c(0,0,9,21.4,1.4,pix(LUA),LUZ);[o.b(np.cos(a)*11,np.sin(a)*11,2,2,6,15,LUA[1],LUZ) for a in np.arange(0,6.2,.785)]
    o.n(5);tronco(o,0,-48,64,9,6,BET);coroa(o,0,80,-48,54,38,34,base=54,mg='#c8bfa8');g=G(90,16,90,8);[g.elip((np.cos(a)*36,0,np.sin(a)*36),(2.6,3.6,2.6),LUA[1],LUZ) for a in np.arange(0,6.2,.785)];o.solto['n5helice']=(g,(0,36,0),None);[(o.b(s*22,48,3,3,0,26,BET),o.ban('f',s*22,6,49.6,10,18)) for s in(-1,1)];[o.cris(x,z,0,20,LUA,s0=x) for x,z in((-54,34),(56,30))]
def bosque(o):
    o.n(1).chao(130,126,GRA);tronco(o,0,-8,50,12,8,BET);FRU=['#ff8a5a','#ffd860','#ff6a8a'];fruta=lambda R,y,rz,n:[o.bola(np.cos(a)*R,y+2*np.sin(i*2.2),-8+np.sin(a)*rz,3.2,pix((FRU[i%3],)*2)) for i,a in enumerate(np.linspace(.25,2.9,n))]
    o.n(1,2);coroa(o,0,60,-8,31,30,base=40,mg='#c8bfa8');fruta(22,49,22,4)
    o.n(3,4);tronco(o,0,-8,24,10,8,BET,raiz=0,y=46);coroa(o,0,78,-8,52,40,base=50,mg='#c8bfa8');fruta(38,64,38,6)
    o.n(2);o.c(0,-8,28,0,5,PEL,oco=4);[flor(o,x,z,6) for x,z in((-44,24),(42,26),(0,44))]
    o.n(3);[luzinha(o,x,y,z) for x,y,z in((-30,54,4),(30,56,6),(0,60,14))]
    o.n(4);[(tronco(o,s*48,-34,38,6,4,BET),o.copa(s*48,50,-34,17,FLR)) for s in(-1,1)];[(pedra(o,s*30,44,24,11),o.runa('f',s*30,9,48.5,k,'#8aff9a',e=1.3)) for s,k in((-1,'Y'),(1,'S'))]
    o.n(5);tronco(o,0,-8,84,14.5,10,BET);coroa(o,0,98,-8,76,54,66,base=62,mg='#c8bfa8');fruta(56,79,50,9);[cipo(o,np.cos(a)*50,84,-8+np.sin(a)*44,L,SOL[1]) for a,L in((.5,16),(1.1,12),(2.05,14),(2.65,18))];g=G(120,20,120,10);[g.elip((np.cos(a)*50,4*np.sin(a*3),np.sin(a)*50),(2.6,3.6,2.6),SOL[1],LUZ) for a in np.arange(0,6.2,.63)];o.solto['n5helice']=(g,(0,46,-8),None);o.g.livre((-8,20,2),(8,40,10),lambda X,Y,Z:(abs(X)/6)**2+((Y-29)/9)**2<1,pix(SOL),LUZ,var=0);[(o.b(s*14,52,3,3,0,26,BET),o.ban('f',s*14,6,53.6,10,18)) for s in(-1,1)]
F=dict(sede=sede,garimpo=garimpo,lar=lar,loja=loja,quartel=quartel,arcano=arcano,arsenal=arsenal,colosso=colosso,altarh=altarh,torre=torre,poco=poco,bosque=bosque)
if __name__=='__main__':roda('elfo',F,sys.argv[1:])
