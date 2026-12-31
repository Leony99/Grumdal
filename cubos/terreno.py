# Chão da partida nos três estilos: mato, estrada de terra, um lago e um degrau no fundo
from nucleo import *
import estilo3
LX,LZ=54,42
def estrada(X,Z):return abs(Z-(1.6+1.1*np.sin(X*.23)))-1.9
def lago(X,Z):return np.hypot((X-9.6)/4.6,(Z-8.6)/2.3)-1
def ramo(X,Z):   # caminhos até as portas
    a=np.where(Z<1.6,abs(X-(-10+(Z+3)*.12))-1.1,9);b=np.where(Z<1.6,abs(X-(10.6-(Z+3)*.12))-1.1,9);return np.minimum(a,b)+np.where(Z<-1.6,9,0)
def dados(X,Z,rx,rz):   # rx,rz: posição usada nas bordas (por célula ou por bloco)
    n=ruido(rx,0*rx,rz,1.1)-.5;e=np.minimum(estrada(rx,rz),ramo(rx,rz))+n*.9;l=lago(rx,rz)+n*.16;fundo=rz<-10.5-1.6*np.sin(rx*.31)+n*1.2;return e,l,fundo
def malha(HT,C,T,cel,topo_y,lado,nome,alt):   # HT: altura em níveis; alt: altura de um nível
    M=Malha();nx,nz=HT.shape;I,J=np.meshgrid(np.arange(nx),np.arange(nz),indexing='ij');x0=-nx*cel/2;z0=-nz*cel/2
    def quads(P,N,c,t):
        k=len(P);uv=np.zeros((k,4,2),np.float32);uv[:]=[(0,0),(1,0),(1,1),(0,1)];M.junta(P.reshape(-1,3).astype(np.float32),np.repeat(np.array(N,np.float32)[None],k*4,0),np.concatenate([np.repeat(c[:,None],4,1),np.ones((k,4,1))],2).reshape(-1,4).astype(np.float32),uv.reshape(-1,2),np.stack([np.repeat(t,4),np.zeros(k*4)],1).astype(np.float32),(np.arange(k)[:,None]*4+np.array([0,2,1,0,3,2])).ravel())
    i,j=I.ravel(),J.ravel();h=HT.ravel()*alt;x,z=x0+i*cel,z0+j*cel;quads(np.stack([np.stack([x+a*cel,h,z+b*cel],1) for a,b in((0,1),(1,1),(1,0),(0,0))],1),(0,1,0),C.reshape(-1,3),T.ravel())
    for dx,dz,cs in((1,0,((1,1),(1,0))),(-1,0,((0,0),(0,1))),(0,1,((0,1),(1,1))),(0,-1,((1,0),(0,0)))):
        V=np.full_like(HT,-10**6);sx=slice(max(0,-dx),nx-max(0,dx));sz=slice(max(0,-dz),nz-max(0,dz));tx=slice(max(0,dx),nx-max(0,-dx));tz=slice(max(0,dz),nz-max(0,-dz));V=HT.copy();V[sx,sz]=HT[tx,tz];d=np.clip(HT-V,0,None).ravel()
        q=np.repeat(np.arange(len(d)),d);
        if not len(q):continue
        k=np.arange(len(q))-np.repeat(np.cumsum(d)-d,d);y=(HT.ravel()[q]-k)*alt;x,z=x0+i[q]*cel,z0+j[q]*cel
        P=np.stack([np.stack([x+cs[a][0]*cel,y-(alt if b==0 else 0),z+cs[a][1]*cel],1) for a,b in((0,0),(1,0),(1,1),(0,1))],1);quads(P,(dx,0,dz),lado(i[q],HT.ravel()[q]-k,j[q],k,C.reshape(-1,3)[q]),np.zeros(len(q)))
    M.grava(nome)
def esc(cores,v):return np.stack([H(c) for c in cores])[np.clip((v*len(cores)).astype(int),0,len(cores)-1)]
def chao1():
    c=.1;nx,nz=int(LX/c),int(LZ/c);I,J=np.meshgrid(np.arange(nx),np.arange(nz),indexing='ij');X,Z=(I+.5)*c-LX/2,(J+.5)*c-LZ/2;e,l,f=dados(X,Z,X,Z);r=acaso(I,J);m=ruido(X,0*X,Z,3.2);g=ruido(X,0*X+5,Z,.35)
    C=mist(mist('#4a8432','#6ea541',np.clip(m*1.3-.15,0,1)),'#3c7030',(g>.62)*.45);C=C*(.93+.14*acaso(I,J,2))[...,None];Ht=np.zeros((nx,nz),int);T=np.zeros((nx,nz))
    tufo=(r>.93)&(g>.56)&(e>.1)&(l>.12);Ht+=tufo*(1+(acaso(I,J,5)>.6));C=np.where(tufo[...,None],mist('#7db94a','#a3d45c',acaso(I,J,6)),C);fl=(acaso(I,J,8)>.9988)&(e>.3)&(l>.2);Ht+=fl*2;C=np.where(fl[...,None],esc(('#f2efe6','#ffd34a','#e8605a','#9a8cf0'),acaso(I,J,9)),C)
    est=e<0;C=np.where(est[...,None],mist('#8a6a44','#b39263',np.clip(ruido(X,0*X+9,Z,.7)*1.1,0,1))*(.92+.16*r)[...,None],C);Ht=np.where(est,-1+(r>.988),Ht);C=np.where((est&(r>.988))[...,None],H('#a8a49a'),C);b=(e>=0)&(e<.25);C=np.where(b[...,None],C*.5+H('#7d7440')*.5,C)
    ar=(l<.14)&(l>=0);C=np.where(ar[...,None],mist('#cdb27a','#e2cb94',r),C);Ht=np.where(ar,-1,Ht);ag=l<0;C=np.where(ag[...,None],mist('#3f97c4','#2a6fa8',np.clip(-l*1.4,0,1))+(.10*(np.sin(X*3+np.sin(Z*2)*2+Z*5)>.93))[...,None],C);C=np.where((ag&(l>-.07))[...,None],H('#a8dcec'),C);Ht=np.where(ag,-4,Ht);T=np.where(ag,4,T)
    alto=f;Ht=np.where(alto,Ht+13,Ht);lado=lambda i,y,j,k,c:np.where((k<2)[:,None],c*.92,mist('#6b6158','#948a7e',np.clip(ruido(i+j*1.,y*2.,0*i,5),0,1))*(.88+.24*acaso(i+j,y))[:,None]);malha(Ht,C.astype(np.float32),T,c,0,lado,'1_chao',c)
def chao2():
    p=16;nx,nz=LX*p,(LZ-4)*p;c=1/p;I,J=np.meshgrid(np.arange(nx),np.arange(nz),indexing='ij');X,Z=I//p+.5-LX/2,J//p+.5-LZ/2+2;e,l,f=dados(X,Z,X,Z);r=acaso(I,J);bl=acaso(I//p,J//p,3)
    G_=lambda s:esc(('#4f8a33','#5a9a3a','#66a842','#74b64c'),np.clip(.30*r+.45*acaso(I//2,J//2,s)+.30*bl,0,.999));C=G_(1);Ht=np.zeros((nx,nz),int);T=np.zeros((nx,nz))
    est=e<0;C=np.where(est[...,None],esc(('#86643f','#97744a','#a78255','#b59164'),np.clip(.5*r+.5*acaso(I//2,J//2,4),0,.999)),C);C=np.where((est&(acaso(I//3,J//3,7)>.95))[...,None],H('#a3a09a')*(.9+.2*r)[...,None],C);Ht=np.where(est,-1,Ht)
    ar=(l<.22)&(l>=0);C=np.where(ar[...,None],esc(('#d3bb84','#dec892','#e8d5a4'),r),C);ag=l<0;C=np.where(ag[...,None],esc(('#2d78b4','#3486c2','#3f95cf','#58abdd'),np.clip(.4*acaso(I//4,J//2,5)+.5*ruido(I*1.,0*I,J*2.,14),0,.999)),C);Ht=np.where(ag,-5,Ht);T=np.where(ag,4,T);Ht=np.where(f,Ht+16,Ht)
    fl=(acaso(I//2,J//2,11)>.9988)&(e>.6)&(l>.3);Ht+=fl*4;C=np.where(fl[...,None],esc(('#f2efe6','#ffd34a','#e8605a','#9a8cf0'),acaso(I//2,J//2,12)),C);tf=(acaso(I,J,13)>.93)&(acaso(I//p,J//p,14)>.72)&(e>.6)&(l>.3);Ht+=tf*(3+(acaso(I,J,15)*6).astype(int));C=np.where(tf[...,None],esc(('#67ab40','#7fc24f'),r),C)
    lado=lambda i,y,j,k,c:np.where(((k<3)|((y>0)&(y<14))|((k<5)&(acaso(i+j,3)>.5)))[:,None],c*.95,esc(('#6b4a2e','#7a5636','#89633f','#94704a'),np.clip(.5*acaso(i,y,j)+.5*acaso(i//2,y//2,j//2),0,.999)));malha(Ht,C.astype(np.float32),T,c,0,lado,'2_chao',c)
def chao3():
    c=.5;nx,nz=int(LX/c),int(LZ/c);I,J=np.meshgrid(np.arange(nx),np.arange(nz),indexing='ij');X,Z=(I+.5)*c-LX/2,(J+.5)*c-LZ/2;e,l,f=dados(X,Z,X,Z);r=acaso(I,J);x=(I//2+J//2)%2
    C=np.where((x==0)[...,None],H('#62ab45'),H('#6fb94e'))*(.96+.08*r)[...,None];est=e<0;C=np.where(est[...,None],np.where((x==0)[...,None],H('#b08a5a'),H('#bd9766'))*(.95+.1*r)[...,None],C);ar=(l<.16)&(l>=0);C=np.where(ar[...,None],H('#ecd59c')*(.96+.05*r)[...,None],C);ag=l<0;C=np.where(ag[...,None],mist('#4db4ea','#3593d2',r),C)
    Ht=np.where(f,2,0)+np.where(ag,-1,0);g=G(nx,8,nz,4)
    for y in range(-4,3):
        m=y<=Ht;g.f[:,y+4,:]=m;cc=np.where((y==Ht)[...,None],C,H('#8d6a45')*(.92+.16*acaso(I,J,y))[...,None]);g.c[:,y+4,:]=cc;g.t[:,y+4,:]=np.where((y==Ht)&ag,4,0)
    g.f[:,:3,:]=False;M=g.malha(Malha(),c,redondo=.07,pos=(0,-c,0));M.grava('3_chao')
if __name__=='__main__':chao1();chao2();chao3()
