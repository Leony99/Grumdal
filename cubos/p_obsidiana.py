# obsidiana, lava, espinhos, correntes e braseiros: peças que Demônios, Goblins, Trolls e Minotauros usam nas construções
from p_elfo import *
OB=ped(('#3a2830','#46303a','#533a45','#614551'),'#ff6a1a' if 0 else '#1c1218');OBC=ped(('#6a4a50','#7a565c','#8a6268','#9a7076'),'#38242a');RC=man(('#3c2a2e','#4a3438','#583e42','#684a4e'),5);SAN=tel(('#6a1a20','#7f2228','#942c30','#a8383a'));LAV=lambda X,Y,Z:np.stack([H(q) for q in('#e8400c','#ff7a18','#ffb52e','#ffe070')])[np.clip((acaso(np.floor(X/3),np.floor(Y/3),np.floor(Z/3))*2.6+acaso(X,Y,Z)*1.2).astype(int),0,3)];PD=man(('#4a3034','#573a3c','#654446','#744f50'),6);ESP=pix(('#2a1a20','#382229','#4a2e35'));FG=('#ff7a18','#ffa52e','#ffd870')
D_=dict(base=OB,par=OB,quina=OBC,marco=OBC,luz=FG,cx='#24161c',pm=tab(('#3a1a1c','#4a2224','#5a2a2a','#6a3432'),4,1))
def racha(o,P,r=2.2):   # rachadura de lava no chão
    [o.g.livre((min(a[0],b[0])-r-2,.5,min(a[1],b[1])-r-2),(max(a[0],b[0])+r+2,2,max(a[1],b[1])+r+2),lambda X,Y,Z,a=a,b=b:(lambda t:np.hypot(X-a[0]-(b[0]-a[0])*t,Z-a[1]-(b[1]-a[1])*t)<r*(.6+.8*acaso(np.floor(X/3),np.floor(Z/3))))(np.clip(((X-a[0])*(b[0]-a[0])+(Z-a[1])*(b[1]-a[1]))/max(1,(b[0]-a[0])**2+(b[1]-a[1])**2),0,1)),LAV,LUZ,var=0) for a,b in zip(P,P[1:])];return o
def espinho(o,x,z,h,r=6,inc=0,y=-1,m=ESP,ang=None):   # espinho de rocha curvo
    a=np.arctan2(z,x) if ang is None else ang;dx,dz=np.cos(a),np.sin(a);n=9
    for i in range(n):t0,t1=i/n,(i+1)/n;f=lambda t:(x+dx*inc*t*t,y+h*t,z+dz*inc*t*t);o.g.cap(f(t0),f(t1),r*(1-t0*.9),r*(1-t1*.9),m,var=0)
    return o
def torrei(o,x,z,w,y,h,ht=22,luz=FG,az=1):   # torre de obsidiana com coroa de espinhos
    o.b(x,z,w+7,w+7,y-1 if y<2 else y,8,OB);o.b(x,z,w,w,y,h,OB);[o.b(x+a*(w/2-1.5),z+c*(w/2-1.5),5,5,y,h,OBC) for a in(-1,1) for c in(-1,1)];o.b(x,z,w+6,w+6,y+h-4,6,OBC);[espinho(o,x+a*(w/2),z+c*(w/2),ht*.8,3.4,-3 if 0 else 5,y+h+1,ang=np.arctan2(c,a)) for a in(-1,1) for c in(-1,1)];o.pir(x,z,w-1,w-1,y+h+2,ht,SAN,p=1.2);az and o.cruz(x,z,w-1,w-1,y+h+2,ht,max(4,w*.3),p=1.2)
    [o.f(l,x+LADO[l][0]*w/2,y+h*.4,z+LADO[l][1]*w/2,-2.5,2.5,0,h*.3,-1,1,pix(luz),LUZ) for l in 'ftde'];return o
def corr(o,a,b,cai=8,n=10):   # corrente pendurada
    [o.b(a[0]+(b[0]-a[0])*t,a[2]+(b[2]-a[2])*t,3 if i%2 else 1.6,1.6 if i%2 else 3,a[1]+(b[1]-a[1])*t-np.sin(t*np.pi)*cai-1.5,3.4,ACOE,METAL) for i,t in enumerate(np.linspace(0,1,n))];return o
def pira(o,x,z,h=10,r=5,y=0):o.c(x,z,r*.7,y,h,OBC,r2=r*.5);o.c(x,z,r*.6,y+h,4,OB,r2=r+1);o.c(x,z,r,y+h+3,1.4,LAV,LUZ);o.fogo(x,y+h+4,z,r*.8,r*2.8);return o
