# Construções em blocos, montadas em camadas: o nível 2 é o 1 com peças a mais, e assim até o 5.
# o.n(k) escolhe a camada; tudo o que vier depois só aparece do nível k em diante (o.n(1,2): aparece do 1 ao 2)
from racas2 import *
from predio2 import f_pedra,f_tabua,f_telha
import leve
EB=1/16
# ---- materiais: funções de posição -> cor
def T4(c):return PAL[c] if isinstance(c,str) and c in PAL else (c,) if isinstance(c,str) else c
def ped(c=('#6d7077','#7d8087','#898c92','#96999e'),j='#4c4f57'):
    f=lambda X,Y,Z:f_pedra(X,Y,Z,c,j);f.topo=lambda X,Y,Z:piso(c,j,11)(X,Y,Z);return f
CLARA=ped(('#92959a','#9fa2a6','#abadaf','#b5b6b7'),'#6b6e74');PEDRA=ped()
def tab(c=('#6f4524','#7c4f2a','#895a31','#95653a'),l=4,v=0):return (lambda X,Y,Z:f_tabua(Y,X+Z,0*Z,c,l)) if v else (lambda X,Y,Z:f_tabua(X,Y,Z,c,l))
TAB=tab();TABV=tab(v=1)
def tro(ax=0,c=('#3d2413','#4c2e19','#5a3820','#684327')):   # 0 em pé, 1 deitado
    return lambda X,Y,Z:np.stack([H(q) for q in c])[np.clip((acaso((Y if ax==0 else X+Z),np.floor((X+Z if ax==0 else Y)/5+acaso(Y if ax==0 else X+Z,1)*3))*4).astype(int),0,3)]
VIGA=tro(0);VIGAH=tro(1)
def reb(c=('#d5c49c','#dfcfa9','#e6d8b5','#ece0c1')):return lambda X,Y,Z:np.stack([H(q) for q in c])[np.clip((acaso(np.floor(X/2),np.floor(Y/2),np.floor(Z/2))*2+acaso(X,Y,Z)*2).astype(int),0,3)]
REB=reb()
def tel(c=('#234f9f','#2b5cb4','#336ac8','#3f7ad9')):
    def f(X,Y,Z):
        U=np.floor(X+Z);L=np.floor(Y);r=np.floor(L/4);u=U+(r%2)*4;C=np.stack([H(q) for q in c])[(acaso(np.floor(u/8),r,2)*4).astype(int)]*(.95+.1*acaso(X,Y,Z))[...,None];C=np.where((L%4==3)[...,None],C*1.18,C);return np.where(((u%8==0)|(L%4==0))[...,None],C*.66,C)
    return f
TELHA=tel()
def pal(c=('#a07a34','#bd9444','#d0a852','#e4c270')):return lambda X,Y,Z:np.stack([H(q) for q in c])[np.clip((acaso(np.floor(X+Z*1.3),np.floor(Y/5+acaso(np.floor(X+Z),3)))*3.2+.8*(np.floor(Y)%5>3)).astype(int),0,3)]*np.where(np.floor(Y)%5<1,.72,1)[...,None]
PALHA=pal()
def cou(c=('#7a5230','#8f633c','#a37548','#b88a58'),k=11):   # couro remendado e costurado
    def f(X,Y,Z):
        U=np.floor(X+Z);r=np.floor((Y+acaso(np.floor(U/k),5)*4)/k);u=np.floor((U+(r%2)*5)/k);C=np.stack([H(q) for q in c])[(acaso(u,r,7)*4).astype(int)]*(.94+.12*acaso(X,Y,Z))[...,None];j=(np.floor(Y+acaso(np.floor(U/k),5)*4)%k<1)|((U+(r%2)*5)%k<1);return np.where((j&((U+np.floor(Y))%3<2))[...,None],H('#33200f'),C)
    return f
def lis(a,b,l=7,ax=0):   # pano listrado
    A,B=pix(T4(a)),pix(T4(b));return lambda X,Y,Z:np.where((np.floor((X if ax==0 else Z if ax==1 else Y)/l)%2<1)[...,None],A(X,Y,Z),B(X,Y,Z))
CREME=('#dcd6c6','#ece7da','#f8f5ec');TOLDO=lis(TA,CREME)
def met(c='aco',k=12):   # chapas com rebites
    q=pix(T4(c));return lambda X,Y,Z:q(X,Y,Z)*np.where((np.floor(X+Z)%k<1)|(np.floor(Y)%k<1),.62,np.where((np.floor(X+Z)%k==2)&(np.floor(Y)%k==2)|(np.floor(X+Z)%k==k-2)&(np.floor(Y)%k==k-2),1.5,1))[...,None]
def cas(c='casca'):P=T4(c);return lambda X,Y,Z:np.stack([H(q) for q in P])[np.clip((acaso(np.floor((X+Z)/2+np.sin(Y*.13)*1.5),np.floor(Y/7))*2.6+acaso(X,np.floor(Y/3),Z)*1.4).astype(int),0,3)]
CASCA=cas()
def fol(c=('#2a6426','#35792d','#429034','#57a83f')):return lambda X,Y,Z:np.stack([H(q) for q in c])[np.clip((acaso(X,Y,Z)*2.4+acaso(np.floor(X/4),np.floor(Y/4),np.floor(Z/4))*1.8).astype(int),0,3)]
def man(c,k=3):P=T4(c);return lambda X,Y,Z:np.stack([H(q) for q in P])[np.clip((acaso(np.floor(X/k),np.floor(Y/k),np.floor(Z/k))*(len(P)*.65)+acaso(X,Y,Z)*(len(P)*.35)).astype(int),0,len(P)-1)]   # manchas: terra, rocha, gelo
TERRA=man(('#5a4028','#6b4d31','#7a5a3a','#8a6846'));ROCHA=man(('#5c5f66','#6c6f76','#7c7f86','#8f9298'),4);BRASA=lambda X,Y,Z:mist('#ff5a10','#ffd860',np.round(acaso(X,Y,Z)*2)/2)
def tijolo(c,j='#2a2420'):return ped(T4(c),j)
def piso(c=('#7a7a78','#8a8a87','#989894','#a5a5a0'),j='#5c5a55',k=9):   # lajes no chão, de tamanhos variados
    C=np.stack([H(q) for q in c])
    def f(X,Y,Z):
        r=np.floor(Z/k);u=X+acaso(r,4)*k*1.3;n=np.floor(u/(k*1.35));t=C[(acaso(n,r,9)*len(c)).astype(int)]*(.93+.14*acaso(X,Y,Z))[...,None];return np.where(((Z-r*k<1)|(u-n*k*1.35<1))[...,None],H(j),t)
    return f
AZP=lambda X,Y,Z:pix(TA)(np.floor(X/2),np.floor(Y/2),np.floor(Z/2))
class GO(G):   # caixa grande: só a casca precisa de cor
    def caixa(s,a,b,cor,t=0,modo='+',var=.05,quina=0,sim=0):
        d=[b[i]-a[i] for i in range(3)]
        if modo!='+' or quina or min(d)<9 or d[0]*d[1]*d[2]<30000:return G.caixa(s,a,b,cor,t,modo,var,quina,sim)
        k=3;m=lambda i,p,q:([a[j] if j!=i else p for j in range(3)],[b[j] if j!=i else q for j in range(3)]);G.caixa(s,[q+k-1 for q in a],[q-k+1 for q in b],'#3a3430',0,'+',0)
        for i in range(3):
            for p,q in((a[i],a[i]+k),(b[i]-k,b[i])):A,B=m(i,p,q);G.caixa(s,A,B,cor,t,modo,var)
        return s
LADO=dict(f=(0,1),t=(0,-1),d=(1,0),e=(-1,0))
class Obra:
    def __init__(s,W=170,Hh=190,D=170,raca='humano'):s.dim=(W,Hh,D);s.K={};s.raca=raca;s.solto={};s.n(1)
    def n(s,k,ate=0):
        q=f'n{k}'+(f'a{ate}' if ate else '')
        if q not in s.K:s.K[q]=GO(*s.dim,6)
        s.g=s.K[q];return s
    # ---- formas; x,z = centro, w,d = largura e fundo, y = base, h = altura
    def b(s,x,z,w,d,y,h,m,t=0,modo='+'):
        s.g.caixa((x-w/2,y,z-d/2),(x+w/2,y+h,z+d/2),m,t,modo,var=.04 if isinstance(m,str) else 0)
        if hasattr(m,'topo') and min(w,d)>9 and h>2:s.g.caixa((x-w/2,y+h-1,z-d/2),(x+w/2,y+h,z+d/2),m.topo,t,'pinta',var=0)
        return s
    def m(s,x,z,w,d,y,h,n,e=0):mat(s.g,(x-w/2,y,z-d/2),(x+w/2,y+h,z+d/2),n,e,1 if min(w,d,h)>2 else 0);return s   # bloco sombreado (metal, madeira, pano)
    def c(s,x,z,r,y,h,m,t=0,r2=None,oco=0,modo='+',zx=1,p=2.):   # cilindro ou cone
        r2=r if r2 is None else r2;R=max(r,r2)+1;s.g.livre((x-R,y,z-R*max(1,zx)),(x+R,y+h,z+R*max(1,zx)),lambda X,Y,Z:(lambda q,u:(q<u)&(q>u-oco if oco else True)&(Y>y)&(Y<y+h))((abs(X-x)**p+abs((Z-z)/zx)**p)**(1/p),r+(r2-r)*(Y-y)/h),m,t,modo,var=0)
        if hasattr(m,'topo') and not oco and r2>9:s.g.livre((x-r2-1,y+h-1,z-r2-1),(x+r2+1,y+h,z+r2+1),lambda X,Y,Z:abs(X-x)**p+abs(Z-z)**p<(r2+1)**p,m.topo,t,'pinta',var=0)
        return s
    def cu(s,x,z,r,y,h,m,t=0,oco=0):   # cúpula
        s.g.livre((x-r,y,z-r),(x+r,y+h,z+r),lambda X,Y,Z:(lambda q:(q<1)&(q>(1-oco/r)**2 if oco else True)&(Y>y))(((X-x)/r)**2+((Z-z)/r)**2+((Y-y)/h)**2),m,t,var=0);return s
    def bola(s,x,y,z,r,m,t=0):s.g.elip((x,y,z),(r,r,r) if np.isscalar(r) else r,m,t,var=0);return s
    def pir(s,x,z,w,d,y,h,m,k=4,p=1.,topo=0):   # telhado de quatro águas em degraus; p>1 fica curvo como pagode
        for i in range(0,int(h),k):u=(1-i/h)**p*(1-topo)+topo;s.b(x,z,w*u,d*u,y+i,min(k,h-i),m)
        return s
    def duas(s,x,z,w,d,y,h,m,emp=REB,ax='x',k=3,esp=5,rec=4,p=1.):   # duas águas; ax = direção da cumeeira
        f=lambda X,Y,Z:(X-x,Z-z) if ax=='x' else (Z-z,X-x);L,B=(w,d) if ax=='x' else (d,w)
        def den(X,Y,Z):a,b=f(X,Y,Z);r=B/2*(1-np.floor((Y-y)/k)*k/h)**p;return (abs(b)<r)&(Y>y)&(Y<y+h)&((abs(b)>r-esp-B/h*k)|(abs(a)<L/2-rec))&(abs(a)<L/2)
        def cor(X,Y,Z):a,b=f(X,Y,Z);r=B/2*(1-np.floor((Y-y)/k)*k/h)**p;return np.where((abs(b)>r-esp-B/h*k)[...,None],m(X,Y,Z),emp(X,Y,Z))
        s.g.livre((x-w/2,y,z-d/2),(x+w/2,y+h,z+d/2),den,cor,var=0);return s
    def beiral(s,x,z,w,d,y,h,ax='x',k=3,m=None):   # tábua da ponta do telhado de duas águas
        L,B=(w,d) if ax=='x' else (d,w);m=m or VIGAH
        for i in range(0,int(h),k):
            r=B/2*(1-i/h)
            for a in(-1,1):
                for q in(-1,1):A=a*L/2;bz=q*(r-1.5);(s.b(x+A,z+bz,4,4+B/h*k,y+i-1,k+3,m) if ax=='x' else s.b(x+bz,z+A,4+B/h*k,4,y+i-1,k+3,m))
        (s.b(x,z,w+6,5,y+h-2,5,m) if ax=='x' else s.b(x,z,5,d+6,y+h-2,5,m));return s
    def f(s,l,x,y,z,a0,a1,b0,b1,p0,p1,m,t=0,modo='+'):   # caixa numa fachada: a = ao longo da parede, b = altura, p = para fora
        if l in 'ft':q=1 if l=='f' else -1;A=sorted((x+a0*q,x+a1*q));P=sorted((z+p0*q,z+p1*q));s.g.caixa((A[0],y+b0,P[0]),(A[1],y+b1,P[1]),m,t,modo,var=0 if callable(m) else .04)
        else:q=1 if l=='d' else -1;A=sorted((z-a0*q,z-a1*q));P=sorted((x+p0*q,x+p1*q));s.g.caixa((P[0],y+b0,A[0]),(P[1],y+b1,A[1]),m,t,modo,var=0 if callable(m) else .04)
        return s
    def jan(s,l,x,y,z,w=12,h=14,luz=('#ffb23e','#ffc65a','#ffd97c'),cx='#4c2e19',arco=0,cruz=1):   # janela acesa
        L=w/2;s.f(l,x,y,z,-L,L,0,h,-1,1,pix(luz),LUZ);[s.f(l,x,y,z,*q,-1,2,cx) for q in((-L-1,L+1,-2,0),(-L-1,L+1,h,h+2),(-L-1,-L+1,0,h),(L-1,L+1,0,h))]
        if cruz:s.f(l,x,y,z,-1,1,0,h,0,1.9,cx);s.f(l,x,y,z,-L,L,h/2-1,h/2+1,0,1.9,cx)
        if arco:[s.f(l,x,y,z,a,b,h-k,h,-1,1.9,cx) for a,b,k in((-L,-L+2,4),(L-2,L,4),(-L,-L+4,2),(L-4,L,2))]
        return s
    def porta(s,l,x,y,z,w=18,h=26,m=None,marco=CLARA,arco=1,fer=1,luz=0):
        L=w/2;s.f(l,x,y,z,-L-4,L+4,0,h+5,-2,3,marco);s.f(l,x,y,z,-L,L,0,h,-2,3.5,'#1a120c',0,'-');s.f(l,x,y,z,-L,L,0,h,-3,0,(m or tab(v=1)) if not luz else pix(luz),LUZ if luz else 0)
        if arco:[s.f(l,x,y,z,a,b,h-k,h,-2,3,marco) for a,b,k in((-L,-L+3,6),(L-3,L,6),(-L,-L+6,3),(L-6,L,3))]
        if fer and not luz:[s.f(l,x,y,z,-L,L,q,q+2,0,1,ACOE,METAL) for q in(h*.25,h*.62)];s.f(l,x,y,z,-1,1,0,h,0,1,'#2a180c');[s.f(l,x,y,z,a,a+2,h*.42,h*.5+1,0,2,OURO,METAL) for a in(-4,2)]
        return s
    def ban(s,l,x,y,z,w=14,h=30,emb=1,ponta=1):   # estandarte na cor do time com o desenho da raça
        L=w/2;s.f(l,x,y,z,-L,L,0,h,0,1,lambda X,Y,Z:pix(TA)(np.floor((X+Z)/2),np.floor(Y/2),0*Z));[s.f(l,x,y,z,a,a+1,0,h,0,1.9,OURO,METAL) for a in(-L,L-1)];s.f(l,x,y,z,-L-2,L+2,h,h+2,-1,3,OURO,METAL)
        if ponta:[s.f(l,x,y,z,a,b,-q,0,0,1,pix(TA)) for a,b,q in((-L,-L/3,4),(L/3,L,4),(-L,-L*.6,7),(L*.6,L,7))]
        if emb and w>=11:
            D=EMB[s.raca];n=len(D[0]);yy=h/2+len(D)/2
            for i,q in enumerate(D):[s.f(l,x,y,z,a-n/2,a+1-n/2,yy-i-1,yy-i,1,2,OUROC if v=='#' else OUROE,METAL) for a,v in enumerate(q) if v!='.']
        return s
    def mastro(s,x,z,y,h,w=20,m=VIGA,k=1,hb=11):   # bandeira do time ao vento
        s.b(x,z,3,3,y,h,m);s.b(x,z,4,4,y+h,3,OURO,METAL);s.g.livre((x+1.5,y+h-hb-4,z-3),(x+1.5+w,y+h,z+3),lambda X,Y,Z:(abs(Z-z-np.sin((X-x)*.35)*1.2)<1)&(abs(Y-(y+h-2-hb/2)+np.sin((X-x)*.3)*.9)<hb/2-(X-x>w*.7)*(abs(Y-(y+h-2-hb/2))<2)*hb),lambda X,Y,Z:pix(TA)(np.floor(X/2),np.floor(Y/2),0*Z),var=0);return s
    def toc(s,l,x,y,z):s.f(l,x,y,z,-1,1,0,6,1,4,'#4c2e19');s.f(l,x,y,z,-2,2,5,8,1,5,ACOE,METAL);q=LADO[l];chama(s.g,(x+q[0]*3,y+8,z+q[1]*3),2.6,8);return s
    def lamp(s,l,x,y,z,cor='#ffcf62'):s.f(l,x,y,z,-2,2,8,10,0,5,ACOE,METAL);s.f(l,x,y,z,-2,2,2,8,1,5,cor,LUZ);s.f(l,x,y,z,-2,2,0,2,1,5,ACOE,METAL);return s
    def poste(s,x,z,h=26,cor='#ffcf62',m=VIGA):s.b(x,z,3,3,0,h,m);s.b(x,z,7,7,h,2,ACOE,METAL);s.b(x,z,5,5,h+2,6,cor,LUZ);s.b(x,z,7,7,h+8,2,ACOE,METAL);return s
    def fogo(s,x,y,z,r=4,h=12,cs=None):chama(s.g,(x,y,z),r,h,*((cs,) if cs else ()));return s
    def fogueira(s,x,z,r=6,y=0,cs=None):[s.g.cap((x+np.cos(a)*r,y,z+np.sin(a)*r),(x,y+6,z),1.6,1.4,'#4c2e19') for a in np.arange(0,6.2,1.05)];[s.b(x+np.cos(a)*(r+3),z+np.sin(a)*(r+3),4,4,y,3,ROCHA) for a in np.arange(.3,6.3,.7)];s.fogo(x,y+3,z,r*.75,r*2.6,cs);return s
    def barril(s,x,z,y=0,r=4.5,h=11,m='couroclaro'):s.c(x,z,r,y,h,lambda X,Y,Z:pix(T4(m))(np.floor((X-x)/2),np.floor(Y/6),np.floor((Z-z)/2)));[s.c(x,z,r+.6,y+q,2,ACOE,METAL) for q in(2,h-4)];return s
    def caixote(s,x,z,l=11,y=0,a=0):s.b(x,z,l,l,y,l,TAB);[s.b(x+p*(l/2-1),z+q*(l/2-1),2.6,2.6,y,l+.6,'#5a3820') for p in(-1,1) for q in(-1,1)];[s.b(x,z,l+1,l+1,y+q,2,'#5a3820') for q in(0,l-1.6)];return s
    def saco(s,x,z,y=0,r=4,c=('#b89a62','#c9ad74','#d6bc86','#e6d0a0')):s.bola(x,y+r*.85,z,(r,r,r),pix(c));s.b(x,z,3,3,y+r*1.7,3,c[0]);return s
    def ouro(s,x,z,y=0,r=7,h=6):
        s.g.livre((x-r,y,z-r),(x+r,y+h+1,z+r),lambda X,Y,Z:(Y-y)<h*(1-np.hypot(X-x,Z-z)/r)*(.75+.5*acaso(X,Z)),pix((OUROE,OURO,OURO,OUROC)),METAL,var=0);return s
    def pepitas(s,x,z,y,r,n=5,k=3):[s.b(x+np.cos(i*2.4)*r*(.4+.6*((i*7)%5)/5),z+np.sin(i*2.4)*r*(.4+.6*((i*7)%5)/5),k,k,y,k,OUROC if i%2 else OURO,METAL) for i in range(n)];return s
    def rocha(s,x,z,r,h=None,m=ROCHA,y=-1,s0=0):
        h=h or r*1.1;s.g.livre((x-r-2,y,z-r-2),(x+r+2,y+h+2,z+r+2),lambda X,Y,Z:(abs(X-x)/r)**2.6+(abs(Z-z)/r)**2.6+(np.maximum(Y-y,0)/h)**2.2<1.05-.35*acaso(np.floor((X+s0)/5),np.floor(Y/5),np.floor((Z+s0)/5)),m,var=0);return s
    def veio(s,q=.8,k=3,cor=None,t=METAL):   # ouro na pedra já colocada nesta camada
        g=s.g;I=np.argwhere(g.f);P=I+.5-g.o;m=acaso(np.floor(P[:,0]/k),np.floor(P[:,1]/k),np.floor(P[:,2]/k))>q;C=cor or pix((OUROE,OURO,OUROC,OUROC))
        if m.any():
            u=np.abs(g.c[tuple(I.T)].max(1)-g.c[tuple(I.T)].min(1))<.10;m&=u&(P[:,1]>3);I=I[m];P=P[m];g.c[tuple(I.T)]=C(*P.T);g.t[tuple(I.T)]=t
        return s
    def arv(s,x,z,h=50,r=16,tp=0,c=None,y=0):   # árvore redonda ou pinheiro
        s.b(x,z,5,5,y,h*.55,VIGA);F=fol(c) if c else fol()
        if tp==0:s.copa(x,y+h*.72,z,r,F)
        else:[s.g.livre((x-r,y+h*(.25+.14*i),z-r),(x+r,y+h*(.25+.14*i)+h*.13,z+r),lambda X,Y,Z,w=r*(1-i*.17):np.hypot(X-x,Z-z)<w*(.85+.3*acaso(X,Z)),fol(c or ('#1d4a38','#255a42','#2f6c4d','#418560')),var=0) for i in range(6)]
        return s
    def copa(s,x,y,z,r,m=None,k=.32):   # copa de folhas em tufos
        r=(r,r*.78,r) if np.isscalar(r) else r;s.g.livre((x-r[0]*1.2,y-r[1]*1.2,z-r[2]*1.2),(x+r[0]*1.2,y+r[1]*1.2,z+r[2]*1.2),lambda X,Y,Z:((X-x)/r[0])**2+((Y-y)/r[1])**2+((Z-z)/r[2])**2<1+k-2*k*acaso(np.floor(X/5),np.floor(Y/5),np.floor(Z/5))-.12*acaso(X,Y,Z),m or fol(),var=0);return s
    def mato(s,x,z,r=5,h=5,c=None,flor=None):
        s.g.livre((x-r,0,z-r),(x+r,h+2,z+r),lambda X,Y,Z:(Y<h*acaso(X,Z)*1.4*(1-np.hypot(X-x,Z-z)/r*.7))&(np.hypot(X-x,Z-z)<r),fol(c) if c else fol(),var=0)
        if flor:[s.b(x+np.cos(i*2.3)*r*.6,z+np.sin(i*2.3)*r*.6,2,2,h*.8,2,flor) for i in range(4)]
        return s
    def cerca(s,x0,z0,x1,z1,h=12,m=VIGA,k=12):
        L=np.hypot(x1-x0,z1-z0);n=max(1,int(L//k));[s.b(x0+(x1-x0)*i/n,z0+(z1-z0)*i/n,4,4,0,h,m) for i in range(n+1)];[s.g.cap((x0,q,z0),(x1,q,z1),1.3,1.3,VIGAH,var=0) for q in(h*.4,h*.78)];return s
    def pali(s,x0,z0,x1,z1,h=26,r=3.4,m=VIGA,ponta='#c8a878',s0=0):   # estacas pontudas
        L=np.hypot(x1-x0,z1-z0);n=max(1,int(L/(r*2-.4)))
        for i in range(n+1):x,z=x0+(x1-x0)*i/n,z0+(z1-z0)*i/n;q=h+np.floor(acaso(i,s0,3)*6);s.c(x,z,r,-1,q,m);s.c(x,z,r-.4,q-1,5,ponta if callable(ponta) else pix((ponta,ponta)),r2=.8)
        return s
    def ame(s,x,z,w,d,y,m=CLARA,p=7,h=7):   # ameias
        for a,b in((w,d),):
            nx=max(2,int(a//(p*2)));nz=max(2,int(b//(p*2)))
            for i in range(nx+1):[s.b(x-a/2+p/2+(a-p)*i/nx,z+q*(b/2-p/2),p,p,y,h,m) for q in(-1,1)]
            for i in range(nz+1):[s.b(x+q*(a/2-p/2),z-b/2+p/2+(b-p)*i/nz,p,p,y,h,m) for q in(-1,1)]
        return s
    def torre(s,x,z,w,y,h,par=PEDRA,q=CLARA,teto=TELHA,ht=None,am=1,jan=1,luz=('#ffb23e','#ffc65a','#ffd97c')):   # torre quadrada
        s.b(x,z,w+6,w+6,y-2 if y<2 else y,8,par);s.b(x,z,w,w,y,h,par);[s.b(x+a*(w/2-3),z+c*(w/2-3),8,8,y,h,q) for a in(-1,1) for c in(-1,1)];s.b(x,z,w+7,w+7,y+h-3,6,q);yt=y+h+3
        if am:s.ame(x,z,w+7,w+7,yt,q,6,6)
        if teto:
            s.b(x,z,w-6,w-6,yt,12,VIGA);[s.f(l,x+LADO[l][0]*(w/2-3),yt+2,z+LADO[l][1]*(w/2-3),-w*.2,w*.2,0,8,-1,.9,pix(luz),LUZ) for l in 'ftde'];s.b(x,z,w+4,w+4,yt+11,2,VIGAH);ht=ht or w*1.25;s.pir(x,z,w+4,w+4,yt+13,ht,teto);s.b(x,z,3,3,yt+12+ht,6,OURO,METAL)
        if jan:[s.f(l,x+LADO[l][0]*w/2,y+h*.55,z+LADO[l][1]*w/2,-2,2,0,11,-1,.6,'#14151a') for l in 'ftde']
        return s
    def redonda(s,x,z,r,y,h,par,teto=None,ht=None,borda=None,luz=('#ffb23e','#ffc65a','#ffd97c'),jan=1):   # torre redonda
        s.c(x,z,r+3,y-2 if y<2 else y,7,par);s.c(x,z,r,y,h,par);s.c(x,z,r+3,y+h-3,5,borda or par)
        if teto:ht=ht or r*2.6;s.c(x,z,r+5,y+h+2,ht,teto,r2=.6);s.b(x,z,3,3,y+h+ht,6,OURO,METAL)
        if jan:[s.f(l,x+LADO[l][0]*r,y+h*.6,z+LADO[l][1]*r,-3,3,0,10,-3,.9,pix(luz),LUZ) for l in 'ftde']
        return s
    def esc(s,x,z,w,n=3,h=3,p=5,m=CLARA,y=0):[s.b(x,z+p*(i+.5),w,p,y-2,h*(n-i)+2,m) for i in range(n)];return s   # degraus na frente
    def cris(s,x,z,y=0,h=16,cor=('#38a4f0','#7cd0ff','#d2f3ff'),n=4,r=4,t=CRISTAL,s0=0):
        for i in range(n):a=i*2.4+s0;q=h*(1-.18*i);dx,dz=np.cos(a)*(r if i else 0),np.sin(a)*(r if i else 0);s.g.cap((x+dx*.5,y,z+dz*.5),(x+dx*1.5,y+q,z+dz*1.5),max(1.2,r*.6-(i>0)*.5),.5,lambda X,Y,Z:np.stack([H(c) for c in cor])[np.clip((acaso(X,Y,Z)*1.6+(Y-y)/h*1.6).astype(int),0,len(cor)-1)],t,var=0)
        return s
    def cav(s,x,y,z,k=2,luz=None,chif=1):caveira(s.g,x,y,z,k,chif,luz);return s
    def crn(s,x,y,z,e=1,c='osso',ab=8,al=14):
        e=min(e,1.5+max(0,e-1.5)*.25);[traco(s.g,[(x+q*4*e,y,z),(x+q*ab*e,y+1,z+1),(x+q*(ab+3)*e,y+al*.5*e,z+2),(x+q*(ab+1)*e,y+al*e,z+3)],2.1*e,.6*e,T4(c)[2]) for q in(-1,1)];return s   # par de chifres
    def tri(s,x,z0,z1):[s.b(x,z,18,3,-.5,1.5,VIGAH) for z in np.arange(z0,z1,7)];[s.b(x+q*5,(z0+z1)/2,2,z1-z0,1,2,ACO,METAL) for q in(-1,1)];return s
    def carrinho(s,x,z,y=3,ouro=1):s.b(x,z,14,18,y+3,9,met('ferro',9),METAL);s.b(x,z,10,14,y+6,9,0,0,'-');s.b(x,z,16,20,y+11,2,ACOE,METAL);[s.f(l,x+LADO[l][0]*5,y,z+q,-3,3,0,6,0,2,ACOC,METAL) for l in 'de' for q in(-5,5)];ouro and s.ouro(x,z,y+8,8,8);return s
    def runa(s,l,x,y,z,k,cor='#8fe6ff',t=LUZ,e=1):
        D=RUNAS[k]
        for i,q in enumerate(D):[s.f(l,x,y,z,(a-2.5)*e,(a-1.5)*e,(4-i)*e,(5-i)*e,-.6,1,cor,t) for a,v in enumerate(q) if v=='#']
        return s
    def des(s,l,x,y,z,D,P,e=1,p=1):   # desenho por linhas numa fachada; P: letra -> (cor, tipo)
        for i,q in enumerate(D):[s.f(l,x,y,z,(a-len(q)/2)*e,(a+1-len(q)/2)*e,(len(D)-1-i)*e,(len(D)-i)*e,-.5,p,*P[v]) for a,v in enumerate(q) if v in P]
        return s
    def casa(s,x,z,w,d,y,h,St,jan=1,porta=1,pos='fted',nj=None):   # corpo de casa no jeito da raça
        s.b(x,z,w+4,d+4,y-3 if y<2 else y,5,St['base']);s.b(x,z,w,d,y,h,St['par']);q=St.get('quina')
        if q:[s.b(x+a*(w/2-2.5),z+c*(d/2-2.5),7,7,y,h,q) for a in(-1,1) for c in(-1,1)]
        v=St.get('viga')
        if v:[s.b(x,z,w+2,d+2,y+q_,4,v) for q_ in((h-4,) if h<34 else(h-4,h*.45))]
        for l in pos:
            L=w if l in 'ft' else d;n=nj if nj is not None else max(1,int(L//34));A=LADO[l]
            for i in range(n):
                p=(i-(n-1)/2)*L/n*.86
                if l=='f' and porta and abs(p)<14:continue
                if jan:s.jan(l,x+(A[0]*w/2 if A[0] else p),y+h*.32,z+(A[1]*d/2 if A[1] else p),*St.get('jt',(11,13)),luz=St.get('luz',('#ffb23e','#ffc65a','#ffd97c')),cx=St.get('cx','#4c2e19'))
        if porta:s.porta('f',x,y,z+d/2,St.get('pw',16),min(24,h*.78),marco=St.get('marco',CLARA),m=St.get('pm'))
        return s
    def salva(s,nome,E=EB):
        P={};oc=None
        for q in sorted(s.K,key=lambda k:int(k[1])):
            g=s.K[q]
            if not g.f.any():continue
            if oc is not None:g.f&=~oc
            g.viz=oc.copy() if oc is not None else None;P[q]=(g,(0,0,0),None)
            if 'a' not in q:oc=g.f.copy() if oc is None else oc|g.f
        P.update(s.solto);chao=0;r=leve.salva(nome,[(P,dict(parado=({},E,(0,0,0))))],fixo=1);return r
EMB=dict(humano=["#..#..#","#.###.#","#######",".#####.",".#####.","......."," ".strip() or ".#####."],
 orc=["#.....#","##...##",".##.##.","..###..",".##.##.","##...##","#.....#"],morto=[".#####.","#######","#..#..#","#######",".##.##.",".#.#.#."],elfo=["...#...","..###..",".##.##.",".#.#.#.",".##.##.","..###..","...#..."],anao=["#######","#######","##.#.##","...#...","...#...","...#...","...#..."],
 demonio=["#.....#","#..#..#","##.#.##",".#####.",".##.##.","..###..","...#..."],goblin=["..#.#..",".#####.","###.###",".#...#.","###.###",".#####.","..#.#.."],troll=["#..#..#",".#.#.#.",".#####.",".#.#.#.",".#####.","..#.#..","..###.."],mino=["#.....#","#.....#","##...##",".#####.","..###..","..###..","...#..."])
def _chao(s,w,d,m=TERRA,y=-1,h=2,q=.5,x=0,z=0):   # pedaço de chão pisado, de borda irregular
    s.g.livre((x-w/2-4,y,z-d/2-4),(x+w/2+4,y+h,z+d/2+4),lambda X,Y,Z:(abs((X-x)/(w/2))**4+abs((Z-z)/(d/2))**4)<1.1-q*acaso(np.floor(X/5),np.floor(Z/5)),m,var=0);return s
def _faixa(s,x,z,larg,d,y,h,ax='x',m=AZP):   # pano do time por cima de um telhado de duas águas
    (s.duas(x,z,larg,d+3,y,h+1.5,m,m,'x',rec=0) if ax=='x' else s.duas(x,z,d+3,larg,y,h+1.5,m,m,'z',rec=0));return s
def _cruz(s,x,z,w,d,y,h,larg,k=4,p=1.,m=AZP):   # panos do time descendo pelos quatro lados de um telhado
    for i in range(0,int(h*.9),k):u=(1-i/h)**p;s.b(x,z,min(larg,w*u+2),d*u+2,y+i,k+.5,m);s.b(x,z,w*u+2,min(larg,d*u+2),y+i,k+.5,m)
    return s
def _espeto(s,l,x,y,z,k=9,m=None):   # espinho de ferro para fora
    q=LADO[l];s.g.cap((x,y,z),(x+q[0]*k,y+k*.35,z+q[1]*k),2.2,.7,m or ACO,METAL if m is None else 0,var=.06);return s
def _tenda(s,x,z,r,y,h,m,faixa=1,porta='f',luz='#ffb23e'):   # tenda de couro com as varas para fora
    s.c(x,z,r,y,h,m,r2=r*.12);faixa and s.c(x,z,r*.62+1.2,y+h*.42,h*.13,AZP,r2=r*.5+1.2)
    for a in np.arange(.4,6.4,1.26):s.g.cap((x+np.cos(a)*r*.1,y+h*.9,z+np.sin(a)*r*.1),(x-np.cos(a)*r*.3,y+h*1.18,z-np.sin(a)*r*.3),1.4,1.1,'#5a3820')
    if porta:
        q=LADO[porta]
        for i in range(0,int(h*.5),2):L=r*.34*(1-i/(h*.5));p=r*(1-i/h*.88);s.f(porta,x+q[0]*p,y+i,z+q[1]*p,-L-2,L+2,0,2,-4,1,'#5a3820');s.f(porta,x+q[0]*p,y+i,z+q[1]*p,-L,L,0,2,-3,1.6,'#2a1608' if i>4 else luz,0 if i>4 else LUZ)
    return s
Obra.chao=_chao;Obra.faixa=_faixa;Obra.cruz=_cruz;Obra.espeto=_espeto;Obra.tenda=_tenda
def roda(raca,F,argv,sai=None):
    import time
    for k in(argv or F):
        t=time.time();o=Obra(raca=raca);F[k](o);r=o.salva(f'{raca}_{k}');print(f'{raca}_{k}',r[0],'tri',r[1]//1024,'KB',f'{time.time()-t:.1f}s',flush=True)
