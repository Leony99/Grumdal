# Estilo 2 (blocos) para as outras raças: corpos de qualquer proporção, cabeças de criatura, roupas e armas
from gente2 import *
PAL.update(roxo=('#5a2a72','#6f3888','#7f4498','#a066b8'),verde=('#1f5a2a','#2b7236','#368442','#54a45c'),verdeesc=('#17361f','#204628','#285430','#3a6c42'),folha=('#2f6420','#437f2a','#5a9a34','#8fc04a'),osso=('#b3a27c','#cdbd97','#dccda8','#f2e8cc'),pedra=('#6f7276','#85898d','#94989c','#b4b8ba'),rocha=('#1b191e','#272329','#312c33','#454047'),cobre=('#7a3f1f','#96522a','#a65f32','#cc8850'),latao=('#8a6420','#a87c2c','#ba8c34','#e0ba62'),ferro=('#262a30','#343a42','#414850','#5d6670'),carmim=('#7a1620','#9a202a','#b02a32','#cf4e4c'),pelom=('#46291a','#5c3a24','#6e472c','#8f6644'),pelob=('#b8b2a4','#d2cdbf','#e0dccf','#f8f5ee'),pelop=('#1c2026','#262b33','#30363f','#454c57'),laranja=('#a84a14','#c8601c','#da7226','#f09a48'),gelo=('#6ab8d4','#8ed0e4','#aee4f2','#e0f8ff'),casca=('#4a3220','#5f422a','#725236','#94714c'),cinza=('#4a4c52','#5c5e65','#6b6e75','#888b92'),bege=('#8f7450','#a88a62','#b89a70','#d0b48c'),fogo=('#c8380c','#f06a14','#ffa02a','#ffe070'))
METAIS|={'cobre','latao','ferro'}
PELO.update(cinza=('#6d6d70','#858588','#97979a','#b6b6b8'),fogo=('#d8400c','#f26a12','#ff9420','#ffc850'),laranja=('#b84a10','#d8621a','#ea7a26','#ff9e48'),vermelho=('#8a1c10','#ac2a16','#c23a1e','#e05a34'),gelo=('#6cc0dc','#94d8ec','#b8ecf8','#e8fbff'),verde=('#2f6420','#437f2a','#5a9a34','#8fc04a'),magenta=('#8a2060','#ac2e7a','#c43e8e','#e468b0'),turquesa=('#14786c','#1e9484','#2cae9a','#5cd2bc'),osso=PAL['osso'])
PELES.update(orc=('#456a20','#5c862c','#6c9834','#8eb84e'),orcesc=('#38571c','#4a7026','#587f2d','#76a044'),orcama=('#66772a','#7f9236','#90a440','#b0c25c'),orcazul=('#256a4c','#328260','#3e9470','#62b48e'),goblin=('#64881e','#82aa2a','#95bd34','#bbdc58'),gobesc=('#547420','#6e922a','#7fa433','#a2c450'),gobama=('#86941e','#a4b22c','#b5c338','#d4de60'),troll=('#256c7c','#338898','#4099a8','#6cbcc6'),trollv=('#1f6e5c','#2c8a74','#3a9c86','#66bea6'),trollr=('#6a4080','#825498','#9264a8','#b48cc6'),morto=('#66785a','#7f9270','#90a37e','#b0c29c'),mortocl=('#948c78','#aca48e','#bab29c','#d6d0bc'),carne=('#7c8a4e','#95a462','#a5b46e','#c4d08c'),demonio=('#84180f','#a62618','#ba301f','#dc5638'),demesc=('#651510','#811e16','#93281c','#b44830'),osso=PAL['osso'],pedra=PAL['pedra'],rocha=PAL['rocha'],fantasma=('#a8c4cc','#c4dce2','#d2e8ec','#eefafc'),minom=('#4e2e1b','#663f27','#764b2f','#966646'),minop=('#241a18','#332624','#3e302d','#594642'),minob=('#b4aa98','#cbc2b0','#d8d0c0','#f0eadc'),minor=('#6e3416','#8a4620','#9c542a','#bc7442'),elfo=('#c89a78','#deb28e','#e4ba96','#f6d6b6'),elfov=('#a87c58','#c0946c','#caa07a','#e0bc98'))
OSSO=PAL['osso'];RUB,ESM,AZG='#e23a34','#4fe08a','#9fe6ff'
def bx(g,s,a,b,cor,t=0,**k):   # caixa espelhada: x contado para fora do corpo no lado s
    x=sorted((s*a[0],s*b[0]));return g.caixa((x[0],a[1],a[2]),(x[1],b[1],b[2]),cor,t,**k)
def mx(g,s,a,b,n,e=0,borda=1,modo='+'):x=sorted((s*a[0],s*b[0]));mat(g,(x[0],a[1],a[2]),(x[1],b[1],b[2]),n,e,borda,modo)
def traco(g,P,r0,r1,cor,t=0,sim=0,var=.05):   # chifres, galhos e presas: linha que vai afinando
    n=len(P)-1
    for i in range(n):a,b=r0+(r1-r0)*i/n,r0+(r1-r0)*(i+1)/n;g.cap(P[i],P[i+1],a,b,cor,t,sim=sim,var=var)
def pele(g,a,b,pl,s=0,borda=0,modo='+'):bloco(g,a,b,pl,0,borda,s,modo)
def franja(g,a,b,n,k=2.5,s=0,modo='+'):   # pelo com a barra de baixo desigual
    C=PAL[n] if n in PAL else n;f=pix(C,s);g.livre(a,b,lambda X,Y,Z:(X>a[0])&(X<b[0])&(Z>a[2])&(Z<b[2])&(Y<b[1])&(Y>a[1]+acaso(X,Z,s)*k),lambda X,Y,Z:f(X,np.floor(Y/2),Z)*(.86+.14*np.clip((Y-a[1])/(b[1]-a[1]),0,1))[...,None],modo=modo,var=.04)
def felpa(g,q=.10,s=0):   # tufos soltos na superfície do pelo
    F=g.f.copy()
    for i,d in enumerate(((1,0,0),(-1,0,0),(0,0,1),(0,0,-1),(0,-1,0))):
        v=np.roll(F,d,(0,1,2));m=v&~F;I=np.argwhere(m);I=I[acaso(I[:,0]+s,I[:,1],I[:,2]+i*7)<q]
        if len(I):O=I-np.array(d);g.f[tuple(I.T)]=1;g.c[tuple(I.T)]=np.clip(g.c[tuple(O.T)]*1.07,0,1);g.t[tuple(I.T)]=g.t[tuple(O.T)]
def chama(g,c,r,h,cs=('#e8400c','#ff7a18','#ffb52e','#fff0a0'),s=0):   # fogo em cubinhos; o miolo é mais claro
    x0,y0,z0=c;C=[H(q) for q in cs]
    def f(X,Y,Z):
        v=np.clip((Y-y0)/h,0,1);on=np.sin(Y*.9+s)*.7*v;return (Y>y0)&(np.hypot(X-x0-on,Z-z0)<r*(1.05-v)**.75*(.72+.5*acaso(X,Z,s))+.35*(v<.5))
    def cor(X,Y,Z):
        v=np.clip((Y-y0)/h,0,1);k=np.clip(3.2-(np.hypot(X-x0,Z-z0)/max(r,.1)*1.6+v*2.6)+acaso(X,Y,Z)*.7,0,3).astype(int);return np.stack(C)[k]
    g.livre((x0-r-2,y0,z0-r-2),(x0+r+2,y0+h,z0+r+2),f,cor,LUZ,var=0)
FV=('#1c8a3a','#3cc85a','#8cf08a','#e8ffd0');FA=('#2a9cc8','#5cc8ea','#a8ecfa','#f0ffff')
def pedras(g,a,b,cores,junta,k=5,tj=0,s=0,modo='+'):   # corpo de pedra: blocos com fresta (a fresta pode brilhar)
    f=pix(cores,s);g.caixa(a,b,lambda X,Y,Z:f(X,Y,Z)*(.86+.24*acaso(np.floor((X+s)/k),np.floor((Y+s)/k),np.floor((Z+s)/k)))[...,None],0,modo,var=0)
    q=lambda X,Y,Z:((np.floor(Y+s)%k)<1)|((np.floor(X+s+(np.floor((Y+s)/k)%2)*(k//2))%k)<1)&(abs(Z-a[2])<1.1)|((np.floor(X+s+(np.floor((Y+s)/k)%2)*(k//2))%k)<1)&(abs(Z-b[2])<1.1)|((np.floor(Z+s+(np.floor((Y+s)/k)%2)*(k//2))%k)<1)&((abs(X-a[0])<1.1)|(abs(X-b[0])<1.1))
    g.livre(a,b,lambda X,Y,Z:q(X,Y,Z)&(X>a[0])&(X<b[0])&(Y>a[1])&(Y<b[1])&(Z>a[2])&(Z<b[2])&((acaso(X//3,Y//3,Z//3)>.35) if tj else True),junta if not tj else lambda X,Y,Z:mist(junta[0],junta[1],np.round(acaso(X,Y,Z)*2)/2),tj,'pinta',var=0)
RUNAS=dict(T=["#####","..#..",".###.","..#..","..#.."],Y=["#.#.#","#.#.#",".###.","..#..","..#.."],X=["#...#",".#.#.","..#..",".#.#.","#...#"],S=["..#..",".###.","#.#.#","..#..","..#.."],N=["#...#","##..#","#.#.#","#..##","#...#"],V=["#...#","#...#",".#.#.",".###.","..#.."],O=[".###.","#...#","#.#.#","#...#",".###."])
def runa(g,k,x,y,z,cor=OUROC,t=METAL):arte(g,RUNAS[k],x-2,y,z-1,z,{'#':(cor,t)})
def caveira(g,x,y,z,k=1,chif=1,luz=None,c=OSSO):   # caveira virada para a frente; k=1 fivela, 2 ombro ou cajado
    if k==1:
        g.caixa((x-3,y-1,z),(x+3,y+4,z+3),pix(c),var=0);g.caixa((x-2,y-3,z),(x+2,y-1,z+3),pix(c),var=0);[g.caixa((x+q,y+1,z+2),(x+q+1,y+2.9,z+3),luz or '#1c1612',LUZ if luz else 0,'pinta',var=0) for q in(-2,1)];[g.caixa((x+q,y-3,z+2),(x+q+1,y-2,z+3),'#5a4a34',0,'pinta',var=0) for q in(-1,0)]
        if chif:[g.caixa((x+a,y+b,z+1),(x+a+1,y+b+2,z+2),OSSO[0]) for a,b in((-4,2),(-5,3),(-6,4),(3,2),(4,3),(5,4))]
    else:
        g.caixa((x-4,y-1,z-4),(x+4,y+6,z+4),pix(c),var=0);g.caixa((x-3,y-4,z-1),(x+3,y-1,z+4),pix(c,2),var=0);[g.caixa((x+a,y+1,z+2),(x+b,y+4,z+4),luz or '#1c1612',LUZ if luz else 0,'pinta',var=0) for a,b in((-3,-1),(1,3))];g.caixa((x-.5,y,z+3),(x+.5,y+1,z+4),'#2a211a',0,'pinta',var=0);[g.caixa((x+q,y-4,z+3),(x+q+1,y-2,z+4),'#5a4a34',0,'pinta',var=0) for q in(-2,0,2)]
        if chif:[traco(g,[(x+s*4,y+4,z),(x+s*8,y+5,z),(x+s*10,y+10,z+1)],1.7,.7,OSSO[1]) for s in(-1,1)]
F_=lambda **k:dict(dict(w=6,d=4,q=14,h=14,b=3,la=8,lf=8,lm=4,t=5,p=3,cz=0),**k)
FIS=dict(humano=F_(),anao=F_(w=7,d=5,q=9,h=13,la=7,lf=6,t=3),anaog=F_(w=8,d=5,q=9,h=14,b=4,la=7,lf=7,t=3),orc=F_(w=7,d=5,q=13,h=15,b=4,la=9,lf=8,lm=5,t=5,cz=2),ogro=F_(w=10,d=7,q=12,h=17,b=5,la=10,lf=9,lm=6,t=4,p=4,cz=3),goblin=F_(w=5,d=4,q=8,h=10,b=2,la=6,lf=6,lm=3,t=3,p=2),troll=F_(w=6,d=4,q=17,h=15,b=3,la=11,lf=10,lm=5,t=8,p=3,cz=4),mino=F_(w=8,d=5,q=15,h=16,b=4,la=9,lf=9,lm=5,t=6,p=3,cz=2),demonio=F_(w=6,d=4,q=15,h=14,b=3,la=9,lf=8,lm=4,t=6),demonio_g=F_(w=8,d=5,q=15,h=16,b=4,la=9,lf=9,lm=5,t=6,p=4),elfo=F_(w=5,d=4,q=16,h=14,b=2,la=8,lf=8,lm=4,t=7,p=2),osso=F_(w=5,d=3,q=14,h=14,b=1,la=8,lf=8,lm=4,t=6,p=1),golem=F_(w=11,d=7,q=11,h=17,b=5,la=11,lf=9,lm=6,t=4,p=4,cz=2),diabrete=F_(w=5,d=3,q=9,h=10,b=2,la=6,lf=6,lm=3,t=4,p=2))
def fivela(g,k,y,z):
    if k=='rubi' or k=='esm':ouro(g,(-2,y,z),(2,y+3,z+1));g.caixa((-1,y+1,z),(1,y+2,z+1),RUB if k=='rubi' else ESM,CRISTAL)
    elif k=='argola':g.caixa((-2,y-1,z),(2,y+3,z+1),ACO,METAL);g.caixa((-1,y,z),(1,y+2,z+1),COUROE)
    elif k=='caveira':caveira(g,0,y,z-1)
def corpo(o):
    F=o['f']=FIS[o['f']] if isinstance(o['f'],str) else o['f'];w,d,q,h=[F[k] for k in 'wdqh'];Y=lambda k:q+int(round(k*h/14));y1=q+h;g=G(110,100,90,14);P={};pl=PELES[o['pele']];tr=o.get('tr','pele')
    if o.get('ossos'):
        f=pix(T('osso'));B_=lambda a,b:g.caixa(a,b,f,var=.03);B_((-1,q-1,-d),(1,y1+3,-d+2));B_((-4,q-2,-2),(4,q+1,2));g.caixa((-2,q-2,-1),(2,q,1.9),0,modo='-')
        for i,yy in enumerate(range(y1-2,q+4,-2)):r=w+.0-(i>3)*1;[B_(a,b) for a,b in(((-r,yy,-d),(r,yy+1,-d+1)),((-r,yy,-d),(-r+1,yy+1,d)),((r-1,yy,-d),(r,yy+1,d)),((-r,yy,d-1),(-1.0,yy+1,d)),((1,yy,d-1),(r,yy+1,d)))]
        B_((-1,Y(6),d-1),(1,y1,d));B_((-w-1,y1-1,-1),(w+1,y1,1))
    elif o.get('pedra'):
        c,j,tj=o['pedra'];pedras(g,(-w+2,q,-d+1),(w-2,Y(6),d-1),c,j,5,tj);pedras(g,(-w,Y(6),-d),(w,y1,d),c,j,6,tj,2)
    elif tr=='pele':   # peito e barriga marcados
        a=o.get('forte',0);pele(g,(-w+a,q,-d+a),(w-a,Y(8),d-a),pl);pele(g,(-w-a,Y(7),-d),(w+a,y1,d+a),pl,1);z=d+a;E,C=mist(pl[0],pl[1],.45),pl[3];m=lambda a_,b_,c,z_=z:g.caixa((a_[0],a_[1],z_-1),(b_[0],b_[1],z_),c,0,'pinta',var=.03)
        m((-w-a+1,Y(7),0),(w+a-1,Y(7)+1,0),E);m((-.5,Y(7),0),(.5,y1-1,0),E);[m((s*w*.55-2,Y(11),0),(s*w*.55+2,Y(11)+1,0),C) for s in(-1,1)]
        for k in(2,4.5):m((-w*.55,Y(k),0),(w*.55,Y(k)+1,0),E,d-a)
        m((-.5,q+1,0),(.5,Y(6),0),E,d-a)
    else:mat(g,(-w,q,-d),(w,y1,d),tr)
    if o.get('barriga'):b=o['barriga'];c_=pl if tr=='pele' else T(tr);bloco(g,(-w+1,q-1,d-1),(w-1,Y(8),d+b),c_,0,0,3);bloco(g,(-w+3,q,d+b),(w-3,Y(6),d+b+1),c_,0,0,4);g.caixa((-1,Y(3),d+b),(1,Y(3)+1,d+b+1),c_[0],0,'pinta')
    fz=d+o.get('barriga',0)+(1 if o.get('barriga') else 0)
    if o.get('ossos'):pass
    elif tr=='pele' or o.get('pedra'):pele(g,(-3,y1-1,-3),(3,y1+2,3+F['cz']/2),pl)
    else:g.caixa((-4,y1,-3),(4,y1+2,3),T(tr)[1] if tr!='malha' else malhinha,0,var=.04)
    if o.get('ro'):   # robe em degraus
        n=o['ro'];L=[(1,int(q*.42)),(int(q*.42),int(q*.78)),(int(q*.78),q+2)]
        for i,(a,b) in enumerate(L):mat(g,(-w-3+i,a,-d-3+i),(w+3-i,b,d+3-i),n,i,0)
        ouro(g,(-w-3,1,-d-3),(w+3,2,d+3));mat(g,(-w,q,-d),(w,y1,d),n,3,0);o['L']=L
        if not o.get('flutua') and not o.get('passo'):[bx(g,s,(1,0,d-1),(w,3,d+6),pix(T('couro')),var=0) for s in(-1,1)]
        if o.get('ro2'):[mx(g,s,(4,a,-d-3+i),(w+4-i,b,d+4-i),o['ro2'],i+4,0) for s in(-1,1) for i,(a,b) in enumerate(L[1:],1)];[bx(g,s,(4,a,d+3-i),(5,b,d+4-i),OURO,METAL,var=.03) for s in(-1,1) for i,(a,b) in enumerate(L[1:],1)]
    if o.get('ombreira_pele'):pass
    n=o.get('co')
    if n:   # colete aberto
        mat(g,(-w-1,Y(1),-d-1),(w+1,y1,-d+1),n)
        for s in(-1,1):mx(g,s,(max(2,w*.4),Y(1),-d-1),(w+1,y1,d+1),n,s);bx(g,s,(max(2,w*.4),Y(1),d),(max(2,w*.4)+1,y1,d+1),T(n)[3],var=.03)
    n=o.get('cor')
    if n:
        mat(g,(-w-.0,Y(2),-d-1),(w,Y(o.get('cort',12)),d+1),n)
        if o.get('laco',1):[g.caixa((x,y,d),(x+1,y+1,d+1.9),'#e2cfa4') for i,y in enumerate(range(Y(4),Y(o.get('cort',12))-1)) for x in((-2,1) if i%2 else(-1,0))]
    n=o.get('pe')
    if n:
        e=o.get('pe2','acoesc');mat(g,(-w-1,Y(7),-d-1),(w+1,y1,d+1),n,2);mat(g,(-w+1,Y(8),d),(w-1,Y(13),d+2),n,4);mat(g,(-w,Y(2),-d-1),(w,Y(7),d+1),e,5)
        [ouro(g,(-w-.0,Y(k),-d-1),(w,Y(k)+1,d+1)) for k in(4,)];ouro(g,(-w-1,Y(7),-d-1),(w+1,Y(7)+1,d+1));ouro(g,(-w+1,Y(7),d),(w-1,Y(8),d+2));ouro(g,(-w+2,Y(13),d-1),(w-2,y1,d+2));ouro(g,(-1,Y(8),d),(1,Y(13),d+2.0))
    if o.get('faixa'):   # correia atravessada
        n=o['faixa'];zf=fz;g.livre((-w-1,q,-d-1),(w+1,y1+1,zf+1),lambda X,Y_,Z:(abs((Y_-q)-(X+w)*h/(2*w)*o.get('fs',1)-(0 if o.get('fs',1)>0 else h))<1.6)&((Z>d-.5)|(Z<-d)|(Y_>y1-1))&(Z<np.where(Y_<Y(8),zf+1,d+(o.get('forte',0) if tr=='pele' else 0)+1)),lambda X,Y_,Z:pix(T(n))(X,Y_,Z),mt(n),var=0)
    if o.get('ta'):mat(g,(-4,q,d),(4,Y(13),d+1),o['ta'][0]);[ouro(g,(x,q,d),(x+1,Y(13),d+1)) for x in(-4,3)];o['ta'][1] and runa(g,o['ta'][1],0,Y(11),d+1)
    ci=o.get('cinto')
    if ci:
        r=1 if not o.get('ro') else 2;y=q-1 if not o.get('ro') else q+1;mat(g,(-w-r,y,-d-r),(w+r,y+3,max(fz,d)+r),ci[0]);fivela(g,ci[1],y,max(fz,d)+r)
        if ci[0]=='couro':[g.caixa((x,y+1,max(fz,d)+r-1),(x+1,y+2,max(fz,d)+r+.0),OUROC,METAL,'pinta') for x in range(-w,w,3)]
    if o.get('sa') and not o.get('ro'):
        n,L=o['sa'][:2];y0=q-1-L;R=o['sa'][2] if len(o['sa'])>2 else 0
        if n in('pelo','pelom','pelob','folha'):franja(g,(-w-1-R,y0-1,-d-1-R),(w+1+R,q,d+1+R),n,3)
        elif n=='trapo':
            for x in range(-w-1,w+1,3):yy=y0+int(acaso(x,3)*4);[mat(g,(x,yy,a),(x+3,q,b),('couro','marrom','couro')[x%3],x,0) for a,b in((-d-1,-d+1),(d-1,d+1))]
            [mat(g,(a,y0+2,-d),(b,q,d),'marrom',1,0) for a,b in((-w-1,-w+1),(w-1,w+1))]
        else:
            for a,b,c,e in((-w-R,w+R,d-1,d+1+R),(-w-R,w+R,-d-1-R,-d+1),(-w-1-R,-w+1,-d-R,d+R),(w-1,w+1+R,-d-R,d+R)):
                mat(g,(a,y0,c),(b,q,e),n,3);(ouro if n not in('creme','marrom','couro') else lambda g,a,b:mat(g,a,b,'couroclaro',0,0))(g,(a,y0,c),(b,y0+1,e))
        if o['sa'][-1]=='barra':franja(g,(-w-2-R,y0-2,-d-2-R),(w+2+R,y0+2,d+2+R),'pelo',2)
    zt=max(fz,d)+(1 if not o.get('ro') else 2)+(o['sa'][2] if o.get('sa') and len(o['sa'])>2 and isinstance(o['sa'][2],int) else 0)
    if o.get('tanga'):   # pano da frente, com a cor do time e a runa
        n,L,ru=o['tanga'];lw=o.get('tw',3)
        if o.get('ro'):
            for i,(a,b) in enumerate(o['L']):mat(g,(-lw,max(a,3),d+1),(lw,b,d+4-i),n,i,0);[ouro(g,(x,max(a,3),d+1),(x+1,b,d+4-i)) for x in(-lw,lw-1)]
            ouro(g,(-lw,3,d+1),(lw,4,d+4));ru and runa(g,ru,0,o['L'][1][1]-1,d+3)
        else:mat(g,(-lw,q-1-L,d),(lw,q-1,zt+1),n,2);[ouro(g,a,b) for a,b in(((-lw,q-1-L,d),(lw,q-L,zt+1)),((-lw,q-1-L,d),(-lw+1,q-1,zt+1)),((lw-1,q-1-L,d),(lw,q-1,zt+1)))];ru and runa(g,ru,0,q-3 if L>7 else q-2,zt+1)
    if o.get('bolsa'):[mx(g,s,(w-2,q-4,d-1),(w+2,q+1,d+3),'couro',2) for s in o['bolsa']]
    if o.get('avental'):mat(g,(-3,q-7,d),(3,q-1,zt+1),o['avental'],2)
    n=o.get('manto')
    if n:
        if n in('pelo','pelom','folha','pelob'):franja(g,(-w-2,Y(9),-d-3),(w+2,y1+2,d+3),n,4,2);franja(g,(-w,y1-1,-d-3),(w,y1+4,-d+2),n,2,5);g.caixa((-3,y1+1,-2),(3,y1+5,d+3),0,modo='-') if 0 else None
        else:mat(g,(-w-2,Y(9),-d-2),(w+2,y1+1,d+2),n);mat(g,(-w,y1+1,-d-1),(w,y1+2,d+1),n,2);ouro(g,(-w-2,Y(9)-1,-d-2),(w+2,Y(9),d+2))
    if o.get('gola'):
        n=o['gola'];f=pix(T(n));g.livre((-w-2,y1-3,-d-3),(w+2,y1+5,d+3),lambda X,Y_,Z:(((abs(X)>5)|(Z<-d+1)|(Y_<y1))&(Y_+acaso(X,Z)*2<y1+4)&(Y_-acaso(X,Z,4)*2>y1-3)),lambda X,Y_,Z:f(X,np.floor(Y_/2),Z),var=0)
    n=o.get('cp')
    if n:
        yb=o.get('cpy',4)
        for a,b,z,ww in((yb,max(yb+4,q-3),-d-5,w+2),(max(yb+4,q-3),Y(5),-d-4,w+2),(Y(5),y1,-d-2,w+1)):mat(g,(-ww,a,z),(ww,b,z+2),n,a,0);[ouro(g,(x,a,z),(x+1,b,z+2)) for x in(-ww,ww-1)]
        ouro(g,(-w-2,yb,-d-5),(w+2,yb+1,-d-3))
    if o.get('colar'):
        for i in range(-4,5):y=Y(11)+int(abs(i)*.7);zc=d+(o.get('forte',0) if tr=='pele' and not o.get('co') else 0)+(1 if o.get('cor') or o.get('co') else 0);g.caixa((i-.5,y-(1 if i%2 else 2),zc-.5),(i+.5,y+1,zc+1),OSSO[2+i%2],var=.02)
    if o.get('x'):o['x'](g,F,Y)
    P['tronco']=(g,(0,q,0),None);P['pescoco']=(G(2,2,2),(0,y1+1.5,F['cz']),'tronco');return P
def ombro(a,b,n,s,k=0):   # b = meia largura do braço
    r=b+1
    if n=='caveira':franja(a,(-r-1,-3,-r-1),(r+1,3,r+1),'pelo',3);caveira(a,0,5,0,2)
    elif n in('pelo','pelom','folha','pelob'):franja(a,(-r-1,-4,-r-1),(r+1,4,r+1),n,4,s)
    elif n=='pedra':pedras(a,(-r-1,-5,-r-1),(r+1,5,r+1),T('pedra'),T('pedra')[0],6,0,s)
    else:
        m=n if n!='espinho' else 'aco';mat(a,(-r,-2,-r),(r,3,r),m,2);ouro(a,(-r,-3,-r),(r,-2,r));mat(a,(-r+1,3,-r+1),(r-1,4,r-1),m)
        if n=='espinho':[(a.caixa((s*x-1,3,z-1),(s*x+1,6,z+1),OSSO[1]),a.caixa((s*x-.5,6,z-.5),(s*x+.5,9,z+.5),OSSO[3])) for x,z in((0,-2.5),(2.5,0),(0,2.5))]
        elif m in METAIS:a.caixa((-1,4,-1),(1,5,1),RUB,CRISTAL)
def membros(o,P):
    F=o['f'];w,q,h,b,la,lf,lm,t,p=[F[k] for k in('w','q','h','b','la','lf','lm','t','p')];pl=PELES[o['pele']]
    for s,l in((-1,'D'),(1,'E')):
        a=G(60,60,44,30);mg=o.get('mg','pele')
        if o.get('pedra'):c,j,tj=o['pedra'];pedras(a,(-b,-la,-b),(b,2,b),c,j,5,tj,s)
        elif mg=='pele':pele(a,(-b,-la,-b),(b,1,b),pl);o.get('forte') and pele(a,(-b if s>0 else -b-1,-la+2,-b),(b+1 if s>0 else b,-1,b+1),pl,2)
        else:mat(a,(-b,-la,-b),(b,1,b),mg)
        om=o.get('om'+l,o.get('om'));om and ombro(a,b,om,s)
        if o.get('mangac') and mg!='pele':pele(a,(-b,-la,-b),(b,-la+3,b),pl)
        o.get('ossos') and pele(a,(-b-1,-la,-b-1),(b+1,-la+2,b+1),pl);n=o.get('an','pele');B=G(60,70,60,40)
        if o.get('pedra'):pedras(B,(-b-1,-lf,-b-1),(b+1,-1,b+1),c,j,5,tj,s+3);o.get('pulso') and [ouro(B,(-b-2,y,-b-2),(b+2,y+1,b+2)) for y in(-lf+1,-2)];o.get('pulso') and mat(B,(-b-2,-lf+2,-b-2),(b+2,-2,b+2),o['pulso'],1,0)
        elif n=='pele':pele(B,(-b,-lf,-b),(b,0,b),pl)
        else:
            mat(B,(-b,-lf,-b),(b,0,b),n,4)
            if mt(n):ouro(B,(-b,-1,-b),(b,0,b));ouro(B,(-b,-lf,-b),(b,-lf+1,b))
            elif n=='couro':[B.caixa((-b,y,-b),(b,y+1,b),COUROC) for y in(-2,-lf+1)];[B.caixa((x,-lf//2,b-.9),(x+1,-lf//2+1,b+.0),OUROC,METAL,'pinta') for x in(-2,1)]
        if o.get('munheca'):mat(B,(-b-1,-lf,-b-1),(b+1,-lf//2,b+1),o['munheca'],3);mt(o['munheca']) or [B.caixa((x,-lf*.75-.5,b),(x+1,-lf*.75+.5,b+1.9),OUROC,METAL) for x in(-2,1)]
        if o.get('boca_manga'):mat(B,(-b-1,-lf,-b-1),(b+1,-lf//2,b+1),n,1,0);ouro(B,(-b-1,-lf-1,-b-1),(b+1,-lf,b+1))
        mo=o.get('mo','pele');zm=-lf-lm
        if o.get('pedra'):pedras(B,(-b,zm-1,-b),(b,-lf,b+1),c,j,4,tj,s)
        elif mo=='pele':pele(B,(-b,zm,-b),(b,-lf,b),pl)
        else:mat(B,(-b,zm,-b),(b,-lf,b),mo,1)
        o.get('ossos') and pele(B,(-b-1,zm,-b-1),(b+1,-lf,b+1),pl,2)
        if o.get('garra'):[B.caixa((x,zm-2,b-1),(x+1,zm+1,b+1),o['garra']) for x in range(-b,b,2)]
        if o.get('ombro_x'):o['ombro_x'](a,s)
        P['braco'+l]=(a,(s*(w+b+o.get('forte',0)*(tr_:=o.get('tr','pele')=='pele')),q+h-1.6,0),'tronco');P['ante'+l]=(B,(0,-la+.4,0),'braco'+l)
        if o.get('passo'):pe=G(30,50,50,36);d_=F['d'];pe.caixa((-3,1-q,-2),(3,5-q,d_+6),pix(T('couro')),var=0);P['perna'+l]=(pe,(s*(w/2+.5),q,0),None)   # manto com pés soltos, para dar o passo
        if o.get('ro'):continue
        c_=G(30,40,30,24);k=G(30,40,40,26);ca,bt=o.get('ca','pele'),o.get('bo','pele');L=q-t;f=lambda g,a_,b_,e=0:pele(g,a_,b_,pl,e) if ca=='pele' else mat(g,a_,b_,ca,e,0)
        if o.get('pedra'):pedras(c_,(-p,-t-1,-p),(p,1,p),c,j,5,tj,s);pedras(k,(-p-1,-L,-p-1),(p+1,1,p+1),c,j,5,tj,s+1);pedras(k,(-p-1,-L,-p),(p+1,-L+4,p+4),c,j,4,tj,s+2)
        else:
            f(c_,(-p,-t-1,-p),(p,1,p))
            if mt(bt):mat(k,(-p,-L,-p),(p,0,p),bt,3);k.caixa((-p,-2,p),(p,1,p+1),ACOC,METAL);ouro(k,(-p,0,-p),(p,1,p));k.caixa((-p,-L+3,-p),(p,-L+4,p),COUROE);mat(k,(-p,-L,-p),(p,-L+3,p+3),bt,6);ouro(k,(-p,-L+2,p+1),(p,-L+3,p+2))
            elif bt=='pele':   # pé descalço
                f(k,(-p,-L+2,-p),(p,1,p),2);pele(k,(-p,-L,-p),(p,-L+3,p+2),pl,3);[k.caixa((x,-L,p+2),(x+max(1,p-1),-L+2,p+3),pl[1]) for x in((-p,1) if p>2 else(-p,1))];[k.caixa((x,-L,p+3),(x+1,-L+1,p+4),OSSO[1]) for x in range(-p,p,2)]
            elif bt=='casco':f(k,(-p,-L+3,-p),(p,1,p),2);franja(k,(-p-1,-L+2,-p-1),(p+1,-L+6,p+1),o.get('pelo_pe','pelom'),2);bloco(k,(-p-1,-L,-p-1),(p+1,-L+3,p+2),T('preto'))
            else:f(k,(-p,-3,-p),(p,1,p));mat(k,(-p,-L,-p),(p,-1,p),bt,3);mat(k,(-p-1,-2,-p-1),(p+1,0,p+1),bt,2);k.caixa((-p,-4,-p),(p,-3,p+1),COUROC);ouro(k,(-1,-4,p),(1,-3,p+1));mat(k,(-p,-L,-p),(p,-L+3,p+3),bt,6)
            o.get('ossos') and bt=='pele' and (pele(k,(-p-1,-1,-p-1),(p+1,2,p+1),pl),pele(k,(-p-1,-L,-p-1),(p+1,-L+1,p+4),pl))
            if o.get('bp'):franja(k,(-p-2,-5,-p-2),(p+2,1,p+2),'pelo',3)
            if bt not in('pele','casco'):k.caixa((-p-1,-L-1,-p-1),(p+1,-L,p+4),'#2e1c10' if not mt(bt) else COUROE)
        P['perna'+l]=(c_,(s*(w-p+.3),q,0),None);P['canela'+l]=(k,(0,-t,0),'perna'+l)
def cabeca(o):
    c=o['c'];hw,hh,hz=c.get('w',5),c.get('h',10),c.get('d',5);h=G(110,110,90,40);pl=PELES[c.get('pele',o['pele'])];E,M,C=pl[0],pl[1],pl[3]
    if c.get('sem'):c['x'](h);return h
    if c.get('pedra'):pedras(h,(-hw,0,-hz),(hw,hh,hz),*c['pedra'][:2],5,c['pedra'][2])
    else:pele(h,(-hw,0,-hz),(hw,hh,hz),pl)
    h.caixa((-3,-2,-3),(3,0,3),E)
    def px(x0,x1,y0,y1,cor,t=0,l=(1,-1),z=hz,v=0.):
        for s in l:bx(h,s,(x0,y0,z-1),(x1,y1,z),cor,t,modo='pinta',var=v)
    ye=c.get('ye',5);ol=c.get('olho','#7a5a30');to=c.get('to','normal');sc=c.get('sobc') or (PELO[c['cab'][0]][1] if c.get('cab') else(PELO[c['barba'][0]][1] if c.get('barba') else '#3a2a1a'))
    if to=='normal':px(2,4,ye,ye+2,'#f4f0ea');px(1,3,ye,ye+2,ol);px(1,2,ye,ye+1,'#16161c')
    elif to=='amarelo':px(1,4,ye,ye+2,'#ffd23c');px(2,3,ye,ye+2,'#1a1408');px(3,4,ye+1,ye+2,E)
    elif to=='brilho':px(1,4,ye-1,ye+2,mist(E,'#100c0a',.75));px(1,3,ye,ye+1.9,ol,LUZ)
    elif to=='fundo':px(1,4,ye-1,ye+3,'#17120f');px(2,3,ye,ye+2,ol,LUZ)
    elif to=='oco':px(1,4,ye-1,ye+2,'#17120f');px(2,3,ye,ye+1,ol,LUZ);px(0,1,ye-2,ye,'#2a211a')
    elif to=='cego':px(1,4,ye,ye+2,'#e8f2f0')
    elif to=='fenda':px(1,4,ye,ye+1,ol);px(2,3,ye,ye+1,'#120c08')
    sb=c.get('sob',1)
    if sb and to not in('fundo','oco'):
        px(1,5 if sb>1 else 4,ye+2,ye+3,sc)
        if sb>1:px(4,min(5,hw),ye+1,ye+2,sc) if c.get('triste') else px(3,min(5,hw),ye+3,ye+4,sc)
        if sb>2:[bx(h,s,(0,ye+2,hz),(hw,ye+3+(sb>3),hz+1),pl[1] if sb>3 else sc,var=.05) for s in(-1,1)]
    if c.get('bochecha',1):px(3,min(5,hw),ye-2,ye,mist(M,'#d86a50',.22) if c.get('bochecha',1)==1 else c['bochecha'])
    if c.get('rugas'):px(0,4,hh-2,hh-1,mist(M,E,.8));px(3,4,ye-1,ye,E);px(1,2,ye-2,ye-1,mist(M,E,.5))
    for a,y0,y1_,z in c.get('nariz',[]):h.caixa((-a/2,y0,hz),(a/2,y1_,hz+z),C if z<3 else M,var=.04)
    zf=hz
    if c.get('queixo'):a,y0,y1_,z=c['queixo'];pele(h,(-a,y0,hz-3),(a,y1_,hz+z),pl,4);zf=hz+z
    if c.get('focinho'):
        a,y0,y1_,z,co=c['focinho'];co=PELES.get(co) or PAL.get(co) or co;pele(h,(-a,y0,hz-1),(a,y1_,hz+z),co,5);zf=hz+z;[bx(h,s,(1,y1_-2,zf-1),(2.0,y1_-1,zf),'#1a1210',modo='pinta',var=0) for s in(-1,1)];h.caixa((-a+1,y0+1,zf-1),(a-1,y0+2,zf),mist(co[0],'#1a1010',.4),0,'pinta',var=0)
        if c.get('argola'):h.caixa((-2,y0-1,zf),(2,y1_-2,zf+1),OURO,METAL,var=0);h.caixa((-1,y0,zf),(1,y1_-3+1,zf+1),0,modo='-')
    by=c.get('by',2);b=c.get('boca','linha');bc=c.get('bc','#8f4c3a')
    if not c.get('focinho'):
        if b=='linha':px(0,2,by,by+1,bc,z=zf)
        elif b=='larga':px(0,4,by,by+1,mist(E,'#1a1010',.45),z=zf)
        elif b=='dentes':px(0,4,by-1,by+1,'#2a0f0c',z=zf);px(0,4,by,by+1,'#efe8d0',z=zf);px(1,2,by,by+1,'#8a7a5a',z=zf);px(3,4,by-1,by,'#efe8d0',z=zf)
        elif b=='riso':px(0,4,by,by+1,'#efe8d0',z=zf);px(4,5,by+1,by+2,'#2a0f0c',z=zf);px(0,3,by-1,by,'#2a0f0c',z=zf)
        elif b=='sorriso':px(0,2,by,by+1,'#f0e6dc',z=zf);px(2,3,by+1,by+2,bc,z=zf)
        elif b=='seria':px(0,3,by,by+1,bc,z=zf);px(3,4,by-1,by,bc,z=zf)
        elif b=='labio':px(0,1,by,by+1,c.get('bc','#c04848'),z=zf);px(0,2,by+.0,by+1,c.get('bc','#c04848'),z=zf)
    if c.get('presas'):
        for i,(x,y0,L,g_) in enumerate(c['presas']):[ (bx(h,s,(x,y0,zf-.0),(x+g_,y0+L,zf+g_),OSSO[2]),bx(h,s,(x,y0+L-1,zf),(x+g_,y0+L,zf+g_),OSSO[3])) for s in(-1,1)]
    if c.get('orelha'):
        L,so,al=c['orelha'][:3];zo=c.get('oz',-1)
        for i in range(L):
            a=max(1,al*(1-i/L*.85));y=ye+1+i*so
            for s in(-1,1):bx(h,s,(hw+i,y-a/2,zo-1),(hw+i+1,y+a/2,zo+1),M if i%3 else pl[2]);a>2.4 and i>0 and bx(h,s,(hw+i,y-a/2+1,zo),(hw+i+1,y+a/2-1,zo+1),mist(E,'#c86a5a',.35),modo='pinta',var=.03)
        if c.get('brinco'):s=c['brinco'];bx(h,s,(hw+L*.4,ye-2+L*.4*so,zo),(hw+L*.4+2,ye+L*.4*so,zo+1),OUROC,METAL)
    if c.get('cic'):
        s=c['cic'];px(3,4,1,hh-1,mist(C,'#d88a7a',.5),l=(s,));px(2,3,ye+3,ye+5,mist(C,'#d88a7a',.5),l=(s,))
    if c.get('pint'):
        k,co=c['pint']
        if k=='faixa':px(0,hw,ye,ye+2,co) if 0 else px(1,hw,ye-1,ye,co)
        elif k=='risco':[px(x,x+1,ye-3,ye,co) for x in(2,4)]
        elif k=='testa':px(0,1,ye+3,hh,co);px(2,3,ye+4,hh,co)
        elif k=='meia':px(0,hw,0,ye-1,co)
        elif k=='mascara':px(0,hw,ye-1,ye,co);px(4,hw,ye-1,ye+3,co);px(0,1,ye,ye+3,co)
    ca=c.get('cab')
    if ca:
        f=fio(ca[0]);k=ca[1]
        if k in('curto','longo','franja','trancas'):
            h.caixa((-hw-1,hh-2,-hz-1),(hw+1,hh+2,hz+1),f,var=0);h.caixa((-hw,hh+2,-hz),(hw,hh+3,hz),f,var=0);h.caixa((-hw-1,2 if k=='curto' else 0,-hz-1),(hw+1,hh-1,-1),f,modo='novo',var=0);h.caixa((-hw-1,hh-5,-1),(hw+1,hh-1,2),f,modo='novo',var=0);h.livre((-hw-1,hh-4,hz-1),(hw+1,hh-1,hz+1),lambda X,Y,Z:(Z>hz)&(Y>hh-3+acaso(X,2)*(1.6 if k!='franja' else 2.4)),f,var=0)
        if k=='longo':L=ca[2] if len(ca)>2 else 10;h.livre((-hw-2,-L,-hz-3),(hw+2,hh-1,-hz+3),lambda X,Y,Z:(Y>-L+acaso(X,Z)*3),f,var=0);[h.livre((s*(hw+.5)-1.5,-L+4,-hz),(s*(hw+.5)+1.5,hh-1,hz),lambda X,Y,Z:(Y>-L+5+acaso(X,Z)*3)&((Z<hz-1)|(Y<hh-2)),f,modo='novo',var=0) for s in(-1,1)]
        if k=='trancas':
            L=ca[2] if len(ca)>2 else 12
            for s in(-1,1):bx(h,s,(hw-1,0,0),(hw+2,hh-2,hz+1),f,var=0,modo='novo');bx(h,s,(hw-2,-L,1),(hw+2,1,hz+1),lambda X,Y,Z:f(X,Y,Z)*np.where((np.floor(Y+Z)%4<1)[...,None],.72,1),var=0);bx(h,s,(hw-2,-L-1,1),(hw+2,-L+1,hz+1),OURO,METAL);bx(h,s,(hw-1,-L-4,2),(hw+1,-L-1,hz),f,var=0)
        if k=='moicano':L=ca[2] if len(ca)>2 else 6;h.livre((-2,hh-1,-hz-3),(2,hh+L+3,hz),lambda X,Y,Z:(abs(X)<2)&(Y<hh+L-abs(Z+1)*.55+acaso(Z,2)*2)|(Z<-hz)&(Y>3)&(abs(X)<2),f,var=0)
        if k=='coque':h.caixa((-3,hh,-hz),(3,hh+1,2),f,var=0);h.caixa((-2,hh+1,-6),(2,hh+3,-2),COUROC,var=.05);[h.cap(a,b,r,q,f,var=0) for a,b,r,q in(((0,hh+2,-4),(0,hh+3,-7),1.9,2.3),((0,hh+3,-7),(0,hh,-10),2.3,2.1),((0,hh,-10),(0,hh-9,-11),2.1,.9))]   # rabo preso no alto que cai para trás
        if k=='lados':h.livre((-hw-2,ye-3,-hz-2),(hw+2,ye+4,1),lambda X,Y,Z:((abs(X)>hw)|(Z<-hz))&(Y>ye-3+acaso(X,Z)*2)&(Y<ye+4-acaso(X,Z,2)*2),f,var=0)
        if k=='espeto':h.caixa((-hw-1,hh-2,-hz-1),(hw+1,hh+1,hz),f,var=0);h.livre((-hw-2,hh,-hz-2),(hw+2,hh+(ca[2] if len(ca)>2 else 6),hz+1),lambda X,Y,Z:(Y<hh+1+(ca[2] if len(ca)>2 else 6)*acaso(X//2,Z//2,3)*(1-np.hypot(X,Z)/(hw*2.3))),f,var=0);h.caixa((-hw-1,ye-1,-hz-1),(hw+1,hh,-2),f,modo='novo',var=0)
    ba=c.get('barba')
    if ba:
        f=fio(ba[0]);k=ba[1];L=ba[2] if len(ba)>2 else 0;W=hw+1
        if k in('cheia','longa','trancas','curta'):
            h.caixa((-W,0,-2),(W,ye,hz-2),f,modo='novo',var=0);h.livre((-W,-2,hz-2),(W,ye,hz+2),lambda X,Y,Z:((Y<2)|(abs(X)>hw-1)|((Y>3)&(Y<4)&(abs(X)<4)))&((Z<hz+1)|(abs(X)<4)),f,var=0);[bx(h,s,(1,3,hz),(4,4,hz+2),f,var=0) for s in(-1,1)];h.caixa((-2,2,hz-1),(2,3,hz+1),'#8f4c3a',modo='pinta',var=0)
        if k in('cheia','longa','trancas'):h.caixa((-W+1,-4,hz-3),(W-1,0,hz+2),f,var=0)
        if k in('longa','trancas'):L=L or 10;[h.caixa((-r,-4-b_,hz-2),(r,-4-a_,hz+2),f,var=0) for r,a_,b_ in((W-1,0,L*.35),(W-2,L*.35,L*.7),(max(1,W-4),L*.7,L))]
        if k=='trancas':
            for s in(-1,1):bx(h,s,(2,-L-5,hz-1),(5,-3,hz+3),lambda X,Y,Z:f(X,Y,Z)*np.where((np.floor(Y+X)%4<1)[...,None],.7,1),var=0);bx(h,s,(2,-L-6,hz-1),(5,-L-4,hz+3),OURO,METAL);bx(h,s,(3,-L-8,hz),(4,-L-6,hz+2),f,var=0)
        if k=='bigode':
            for s in(-1,1):bx(h,s,(0,by+1,zf),(4,by+2,zf+2),f,var=0);bx(h,s,(4,by-2,zf-1),(5,by+2,zf+2),f,var=0);bx(h,s,(5,by-5,zf-1),(6,by,zf+1),f,var=0)
        if k=='cavanhaque':h.caixa((-2,-3-L,zf-2),(2,by-1,zf+1),f,var=0);h.caixa((-1,-6-L,zf-2),(1,-3-L,zf),f,var=0)
    for q in c.get('ch',[]):chapeu(h,q,hw,hh,hz,ye)
    for q in c.get('chifre',[]):chifre(h,q,hw,hh,hz)
    if c.get('x'):c['x'](h)
    return h
def chifre(h,q,hw,hh,hz):
    k,cor=q[0],q[1];e=q[2] if len(q)>2 else 1;C=PAL.get(cor,[cor]*4)[2] if cor in PAL else cor;y=q[3] if len(q)>3 else hh-2
    if k=='touro':traco(h,[(hw-.5,y,0),(hw+4*e,y,1),(hw+7*e,y+3*e,2),(hw+7.5*e,y+8*e,3)],2.0,.8,C,sim=1)
    elif k=='viking':traco(h,[(hw,y,0),(hw+4*e,y+1,0),(hw+6*e,y+6*e,1),(hw+5*e,y+10*e,2)],1.9,.7,C,sim=1)
    elif k=='diabo':traco(h,[(hw-2,hh-1,1),(hw-1,hh+3*e,1),(hw,hh+7*e,-1)],1.6,.6,C,sim=1)
    elif k=='alto':traco(h,[(hw-1,hh-2,0),(hw+3*e,hh+1,-1),(hw+5*e,hh+6*e,-1),(hw+2*e,hh+13*e,1)],2.1,.7,C,sim=1)
    elif k=='carneiro':traco(h,[(hw-1,hh-1,0),(hw+2,hh+2,-3),(hw+4,hh-1,-6),(hw+4,hh-6,-5),(hw+5,hh-7,-1),(hw+6,hh-4,2)],2.0,.8,C,sim=1)
    elif k=='tras':traco(h,[(hw-2,hh-1,0),(hw-1,hh+3*e,-3),(hw,hh+5*e,-8*e)],1.8,.7,C,sim=1)
    elif k=='galhada':
        for a,b,r in(((hw-2,hh-1,-1),(hw+1,hh+6*e,-2),1.3),((hw+1,hh+6*e,-2),(hw+4*e,hh+12*e,-1),1.1),((hw+4*e,hh+12*e,-1),(hw+4*e,hh+17*e,1),.8),((hw+1,hh+5*e,-2),(hw+5*e,hh+7*e,2),.9),((hw+3*e,hh+10*e,-1),(hw+8*e,hh+13*e,1),.8),((hw,hh+3*e,-1),(hw+1,hh+6*e,3),.8)):h.cap(a,b,r,r*.8,C,sim=1)
def chapeu(h,q,hw,hh,hz,ye):
    k=q[0];n=q[1] if len(q)>1 else None;y=hh-2;W,D=hw+1,hz+1
    if k=='elmo':mat(h,(-W,y,-D),(W,hh+2,D),n);mat(h,(-hw,hh+2,-hz),(hw,hh+4,hz),n,1);mat(h,(-hw+2,hh+4,-hz+2),(hw-2,hh+5,hz-2),n,2);ouro(h,(-W-1,y,-D-1),(W+1,y+1,D+1));h.caixa((-1,y,-D),(1,hh+5,D+1),OURO,METAL);h.caixa((-W,2,-D),(W,y,-1),malhinha,METAL,modo='novo',var=0) if len(q)>2 else None
    elif k=='nasal':h.caixa((-1,ye-1,hz+1),(1,y+1,hz+3),ACOC,METAL)
    elif k=='minerador':mat(h,(-W,y+1,-D),(W,hh+3,D),'latao');mat(h,(-hw,hh+3,-hz),(hw,hh+4,hz),'latao');mat(h,(-W-2,y,-D-2),(W+2,y+1,D+2),'cobre');h.caixa((-2,hh-1,D),(2,hh+3,D+2),ACOE,METAL);h.caixa((-1,hh,D+1),(1,hh+2,D+3),'#fff0b0',LUZ)
    elif k=='aba':mat(h,(-W-5,y+1,-D-4),(W+5,y+2,D+4),n);mat(h,(-W,y+2,-D),(W,hh+5,D),n);h.caixa((-W,y+2,-D),(W,y+4,D),AZUL,modo='pinta',var=.06);[bx(h,s,(W+4,y+2,-D-3),(W+5,y+3,D+3),T(n)[3]) for s in(-1,1)];h.caixa((W-1,y+3,-3),(W+1,hh+9,-1),'#f4f1ea')
    elif k=='pontudo':
        mat(h,(-W-3,y+1,-D-3),(W+3,y+2,D+3),n);ouro(h,(-W-3,y+.0,-D-3),(W+3,y+1,D+3)) if 0 else ouro(h,(-W,y+2,-D),(W,y+3,D))
        for i,(r,a) in enumerate(((W,3),(W-1,3),(W-2,3),(W-3,3),(W-4,3))):r>0 and mat(h,(-r,y+(3 if i==0 else 2)+i*3,-r-i),(r,y+5+i*3,r-i),n,i,0)
    elif k=='gorro':mat(h,(-W,y,-D),(W,hh+1,D),n);mat(h,(-hw,hh+1,-hz),(hw,hh+2,hz),n);mat(h,(-W,y-1,-D-2),(-W+4,y+2,-D+1),n)
    elif k=='aviador':h.caixa((-W,1,-D),(W,hh+1,hz-2),pix(T('couro')),modo='novo',var=0);mat(h,(-W,y+1,-D),(W,hh+1,D),'couro');mat(h,(-hw,hh+1,-hz),(hw,hh+2,hz),'couro')
    elif k in('oculos','oculos_t'):   # nos olhos ou na testa
        yo=ye if k=='oculos' else hh-1;h.caixa((-W,yo,-D),(W,yo+1.9,D),COUROE,modo='novo' if k=='oculos' else '+');[ (bx(h,s,(0.5,yo-1,D-1),(4.5,yo+3,D+1),T('latao')[2],METAL),bx(h,s,(1.5,yo,D),(3.5,yo+2,D+2),q[2] if len(q)>2 else '#ffc63c',CRISTAL)) for s in(-1,1)]
    elif k=='redondo':[(bx(h,s,(0,ye-1,hz),(4,ye+3,hz+1),OURO,METAL,var=0),bx(h,s,(1,ye,hz),(3,ye+2,hz+1),0,modo='-')) for s in(-1,1)]
    elif k=='monoculo':bx(h,1,(0,ye-1,hz),(4,ye+3,hz+1),OURO,METAL,var=0);bx(h,1,(1,ye,hz),(3,ye+2,hz+1),0,modo='-');bx(h,1,(4,-3,hz),(5,ye,hz+1),OUROC,METAL)
    elif k=='tapa':s=q[2] if len(q)>2 else 1;bx(h,s,(0,ye-1,hz),(4,ye+3,hz+1),'#1a1614');h.caixa((-W,ye+2,-D),(W,ye+3,hz+.5),'#1a1614',modo='novo')
    elif k=='cartola':mat(h,(-W-3,y+1,-D-3),(W+3,y+2,D+3),'preto');mat(h,(-hw,y+2,-hz),(hw,hh+9,hz),'preto');mat(h,(-W,hh+7,-D),(W,hh+10,D),'preto',2);h.caixa((-hw,y+2,-hz),(hw,y+4,hz),AZUL,modo='pinta',var=.06)
    elif k=='coroa':
        c=q[2] if len(q)>2 else OURO;t=METAL if c in(OURO,ACO) else 0;h.caixa((-W,y,-D),(W,y+2,D),c,t);h.caixa((-hw,y,-hz),(hw,y+3,hz),0,modo='-') if 0 else None
        for x in range(-W,W,3):[h.caixa((x,y+2,z),(x+1+(x+W)%2,y+4+((x+W)//3)%2*2,z+1),c,t) for z in(-D,D-1)]
        for z in range(-D,D,3):[h.caixa((x,y+2,z),(x+1,y+4+((z+D)//3)%2*2,z+1),c,t) for x in(-W,W-1)]
        h.caixa((-1,y,D),(1,y+2,D+1),n or RUB,CRISTAL)
    elif k=='tiara':h.caixa((-W,y,-D),(W,y+1,D),n or OURO,METAL);h.caixa((-1,y-1,D),(1,y+2,D+1),q[2] if len(q)>2 else ESM,CRISTAL)
    elif k=='capuz':
        f=pix(T(n));h.livre((-W-1,-2,-D-1),(W+1,hh+2,hz+1),lambda X,Y,Z:((abs(X)>hw)|(Y>hh)|(Z<-hz)),f,var=0);mat(h,(-hw,hh+2,-D),(hw,hh+3,hz-1),n);mat(h,(-hw+1,hh-2,-D-3),(hw-1,hh+2,-D),n);cb=q[2] if len(q)>2 else OURO;h.livre((-W-1,-2,hz),(W+1,hh+2,hz+2),lambda X,Y,Z:((abs(X)>hw)|(Y>hh))&((abs(X)<W)&(Y<hh+1)|(Z<hz+1)),cb,METAL if cb==OURO else 0,var=.03);h.caixa((-hw,hh-2,hz-1),(hw,hh,hz),mist('#0a0a10',PELES['orc'][0],0.) if 0 else '#1a1820',modo='pinta')
    elif k=='pelete':franja(h,(-W-1,y-1,-D-1),(W+1,hh+3,D+1),'pelo',2);caveira(h,0,hh,D,1,0)
    elif k=='bandana':mat(h,(-W,y,-D),(W,y+2,D),n);mat(h,(W-1,y-5,-D),(W+1,y+1,-D+2),n)
    elif k=='crista':[bloco(h,(-1,hh+3 if z0>-7 else hh+1,z0),(1,yy,z1),TA,s=5) for z0,z1,yy in((0,4,hh+11),(-4,0,hh+12),(-7,-4,hh+11),(-10,-7,hh+8))]
    elif k=='asas':[bx(h,s,(hw+1+i*.6,hh-1+i*2,-2-i),(hw+2+i*.6,hh+5+i*2.4,1-i),('#f0c050','#fff0c8','#e0a63a','#f7dc8c')[i]) for s in(-1,1) for i in range(4)]
    elif k=='folhas':f=pix(T('folha'));h.livre((-W-1,y+1,-D-1),(W+1,y+4,D+1),lambda X,Y,Z:(acaso(X,Y,Z)>.45)&((abs(X)>hw)|(abs(Z)>hz)),f,var=.04)
