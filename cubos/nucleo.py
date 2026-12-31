# Base do teste dos três estilos quadrados: grade de cubinhos, blocos com textura e gravação das malhas para o Godot
import numpy as np,os,ctypes
try:
    k=ctypes.windll.kernel32;k.GetCurrentProcess.restype=ctypes.c_void_p;h=ctypes.c_void_p(k.GetCurrentProcess());k.SetProcessAffinityMask(h,ctypes.c_size_t(0b1100));k.SetPriorityClass(h,0x4000)
except Exception:pass
AQ=os.path.dirname(os.path.abspath(__file__));RNG=np.random.default_rng(7);pi=np.pi
def H(c):return np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)/255 if isinstance(c,str) else np.array(c,np.float32)
def acaso(*a):   # número fixo por posição (0..1)
    s=0.
    for i,q in enumerate(a):s=s+np.floor(np.asarray(q,float))*(12.9898,78.233,37.719,93.989)[i]
    s=np.sin(s)*43758.5453;return s-np.floor(s)
def mist(a,b,t):t=np.asarray(t)[...,None] if np.ndim(t) else t;return H(a)*(1-t)+H(b)*t
def ruido(X,Y,Z,e):   # ruído suave
    f=lambda i,j,k_:acaso(i,j,k_);x,y,z=X/e,Y/e,Z/e;i,j,l=np.floor(x),np.floor(y),np.floor(z);u,v,w=[(q-np.floor(q))**2*(3-2*(q-np.floor(q))) for q in(x,y,z)];r=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):r=r+f(i+a,j+b,l+c)*(u if a else 1-u)*(v if b else 1-v)*(w if c else 1-w)
    return r
FOSCO,METAL,LUZ,CRISTAL=0,1,2,3
class Malha:
    def __init__(s):s.p=[];s.n=[];s.c=[];s.u=[];s.u2=[];s.i=[];s.k=0
    def junta(s,p,n,c,u,u2,i):s.p.append(p);s.n.append(n);s.c.append(c);s.u.append(u);s.u2.append(u2);s.i.append(i+s.k);s.k+=len(p)
    def tudo(s):return[np.concatenate(q) for q in(s.p,s.n,s.c,s.u,s.u2,s.i)]
    def grava(s,nome):
        p,n,c,u,u2,i=s.tudo()
        with open(os.path.join(AQ,'cena/malhas',nome+'.bin'),'wb') as f:
            np.array([len(p),len(i)],np.int32).tofile(f)
            for q in(p,n,c,u,u2):q.astype(np.float32).tofile(f)
            i.astype(np.int32).tofile(f)
        print(nome,len(i)//3,'tri');return s
def giro(x=0,y=0,z=0):
    a,b,c=np.radians([x,y,z]);X=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]);Y=np.array([[np.cos(b),0,np.sin(b)],[0,1,0],[-np.sin(b),0,np.cos(b)]]);Z=np.array([[np.cos(c),-np.sin(c),0],[np.sin(c),np.cos(c),0],[0,0,1]]);return Y@X@Z
FACES=[((1,0,0),(0,0,-1),(0,1,0)),((-1,0,0),(0,0,1),(0,1,0)),((0,1,0),(1,0,0),(0,0,-1)),((0,-1,0),(1,0,0),(0,0,1)),((0,0,1),(1,0,0),(0,1,0)),((0,0,-1),(-1,0,0),(0,1,0))]
class G:   # grade de cubinhos; o centro fica em (0,0,0) no chão
    def __init__(s,nx,ny,nz,baixo=4):
        s.o=np.array((nx/2,baixo,nz/2),float);s.f=np.zeros((nx,ny,nz),bool);s.c=np.zeros((nx,ny,nz,3),np.float32);s.t=np.zeros((nx,ny,nz),np.uint8);s.e=np.array(s.f.shape)
    def lim(s,a,b):
        a=np.floor(np.array(a,float)+s.o).astype(int);b=np.ceil(np.array(b,float)+s.o).astype(int)+1;a=np.clip(a,0,s.e);b=np.clip(b,0,s.e);sl=tuple(slice(q,w) for q,w in zip(a,b));return sl,[q+.5-s.o[i] for i,q in enumerate(np.meshgrid(*[np.arange(w.start,w.stop) for w in sl],indexing='ij'))]
    def poe(s,sl,XYZ,m,cor,t=FOSCO,modo='+',var=.05):
        if modo=='-':s.f[sl]&=~m;return s
        if modo=='pinta':m=m&s.f[sl]
        if modo=='novo':m=m&~s.f[sl]
        C=cor(*XYZ) if callable(cor) else np.broadcast_to(H(cor),m.shape+(3,))
        if var:
            q=np.round(acaso(XYZ[0]+90,XYZ[1]+31,XYZ[2]+57)*3)/3-.5;C=C*(1+var*2*q[...,None])
        s.f[sl]|=m;s.c[sl][m]=np.clip(C[m],0,1);s.t[sl][m]=t;return s
    def caixa(s,a,b,cor,t=0,modo='+',var=.05,quina=0,sim=0):   # do canto a até o canto b (inclusive a, exclusive b)
        for lado in((1,-1) if sim else(1,)):
            A,B=np.array(a,float),np.array(b,float)
            if lado<0:A[0],B[0]=-B[0],-A[0]
            for i in range(3):   # caixa fina que cairia entre dois cubinhos: encosta no de cima
                if np.ceil(B[i]-.5-1e-6)<=np.floor(A[i]-.5+1e-6)+1:A[i]+=.5;B[i]+=.5
            sl,P=s.lim(A,B);m=np.ones(P[0].shape,bool);d=[]
            for i in range(3):m&=(P[i]>A[i])&(P[i]<B[i]);d.append(np.minimum(P[i]-A[i],B[i]-P[i]))
            if quina:D=np.sort(np.stack(d),0);m&=(D[0]+D[1]>quina)
            s.poe(sl,P,m,cor,t,modo,var)
        return s
    def elip(s,c,r,cor,t=0,modo='+',var=.05,p=2.,corta=None,sim=0):
        for lado in((1,-1) if sim else(1,)):
            c_=np.array(c,float)*np.array((lado,1,1));r_=np.array(r,float);sl,P=s.lim(c_-r_,c_+r_);m=sum(abs((P[i]-c_[i])/r_[i])**p for i in range(3))<=1
            if corta:m&=corta(P[0]*lado,P[1],P[2])
            s.poe(sl,P,m,cor,t,modo,var)
        return s
    def cap(s,a,b,ra,rb,cor,t=0,modo='+',var=.05,corta=None,sim=0,esc=(1,1,1)):
        for lado in((1,-1) if sim else(1,)):
            f=np.array((lado,1,1));A,B=np.array(a,float)*f,np.array(b,float)*f;R=max(ra,rb)+1;sl,P=s.lim(np.minimum(A,B)-R*np.array(esc),np.maximum(A,B)+R*np.array(esc));p=np.stack(P,-1);d=B-A;u=np.clip(((p-A)@d)/(d@d),0,1);q=np.linalg.norm((p-A-u[...,None]*d)/np.array(esc),axis=-1);m=q<=ra+(rb-ra)*u
            if corta:m&=corta(P[0]*lado,P[1],P[2])
            s.poe(sl,P,m,cor,t,modo,var)
        return s
    def torno(s,c,ys,rs,cor,t=0,modo='+',var=.05,p=2.,zx=1.,oco=0,corta=None):   # perfil girado: raio rs em cada altura ys; zx = profundidade/largura
        R=max(rs)+1;sl,P=s.lim((c[0]-R,min(ys),c[1]-R*max(zx,1)),(c[0]+R,max(ys),c[1]+R*max(zx,1)));r=np.interp(P[1],ys,rs);d=(abs(P[0]-c[0])**p+abs((P[2]-c[1])/zx)**p)**(1/p);m=(d<=r)&(P[1]>min(ys))&(P[1]<max(ys))
        if oco:m&=d>r-oco
        if corta:m&=corta(*P)
        return s.poe(sl,P,m,cor,t,modo,var)
    def livre(s,a,b,f,cor,t=0,modo='+',var=.05):
        sl,P=s.lim(a,b);return s.poe(sl,P,f(*P),cor,t,modo,var)
    def malha(s,M,esc,R=np.eye(3),pos=(0,0,0),pivo=(0,0,0),redondo=0,tinta=None):
        pos=np.array(pos,float);pivo=np.array(pivo,float);R=np.array(R,float);chave=(esc,redondo,tuple(pivo))
        if getattr(s,'pronta',None) and s.pronta[0]==chave:   # a mesma peça em outra pose: só gira e desloca
            _,p,n,c,uv,u2,i=s.pronta;M.junta((((p-pivo)@R.T+pivo)*esc+pos).astype(np.float32),(n@R.T).astype(np.float32),c,uv,u2,i);return M
        if tuple(pos)!=(0,0,0) or not np.allclose(R,np.eye(3)):
            m=Malha();s.malha(m,1.,pivo=(0,0,0),redondo=redondo)
            if m.p:p,n,c,uv,u2,i=m.tudo();s.pronta=(chave,p,n,c,uv,u2,i);return s.malha(M,esc,R,pos,pivo,redondo)
            return M
        if not s.f.any():return M
        cor_=[np.flatnonzero(s.f.any(axis=e)) for e in((1,2),(0,2),(0,1))];sl=tuple(slice(q[0],q[-1]+1) for q in cor_);ori=s
        class R_:pass
        s=R_();s.f=ori.f[sl];s.c=ori.c[sl];s.t=ori.t[sl];s.o=ori.o-np.array([q[0] for q in cor_]);F=np.pad(s.f,1);ix=np.argwhere(s.f);C=s.c
        for n,u,v in FACES:
            n,u,v=map(np.array,(n,u,v));q=ix+1;l=~F[tuple((q+n).T)];I=ix[l]
            if not len(I):continue
            q=I+1+n;o=lambda d:F[tuple((q+d).T)].astype(np.float32);cen=I+.5-s.o;col=C[tuple(I.T)];tt=s.t[tuple(I.T)].astype(np.float32);ale=acaso(*I.T).astype(np.float32)
            can=[(-1,-1),(1,-1),(1,1),(-1,1)];ao=[]
            for a,b in can:s1,s2,s3=o(u*a),o(v*b),o(u*a+v*b);ao.append(1-np.where(s1*s2>0,3,s1+s2+s3)*.115)
            ao=np.stack(ao,1);k_=len(I)
            def manda(P,N,A,T,brilho=1.):
                m=P.shape[1];X=((P-pivo)@R.T+pivo)*esc+pos;NN=N@R.T;c=np.concatenate([np.repeat(col[:,None],m,1)*brilho,A[...,None]],2);uv=np.zeros((k_,m,2),np.float32)
                if m==4:uv[:]=[(0,0),(1,0),(1,1),(0,1)]
                else:uv[:]=.5
                M.junta(X.reshape(-1,3).astype(np.float32),NN.reshape(-1,3).astype(np.float32),c.reshape(-1,4).astype(np.float32),uv.reshape(-1,2),np.stack([np.repeat(tt,m),np.repeat(ale,m)],1),(np.arange(k_)[:,None]*m+np.array(T)[None]).ravel())
            if not redondo:
                P=np.stack([cen+n*.5+(u*a+v*b)*.5 for a,b in can],1);N=np.broadcast_to(n,(k_,4,3)).astype(float);vira=ao[:,0]+ao[:,2]<ao[:,1]+ao[:,3]
                T=np.where(vira[:,None],np.array([0,3,1,1,3,2]),np.array([0,2,1,0,3,2]));m=4;X=((P-pivo)@R.T+pivo)*esc+pos;uv=np.zeros((k_,4,2),np.float32);uv[:]=[(0,0),(1,0),(1,1),(0,1)]
                M.junta(X.reshape(-1,3).astype(np.float32),(N@R.T).reshape(-1,3).astype(np.float32),np.concatenate([np.repeat(col[:,None],4,1),ao[...,None]],2).reshape(-1,4),uv.reshape(-1,2),np.stack([np.repeat(tt,4),np.repeat(ale,4)],1),(np.arange(k_)[:,None]*4+T).ravel())
            else:   # cubo de canto arredondado de verdade
                b_=redondo;L=.5-b_;P=[];N=[]
                for a,b in can:P.append(cen+n*.5+(u*a+v*b)*L);N.append(n*1.)
                k3=b_/3**.5
                for a,b in can:P.append(cen+(n+u*a+v*b)*(L+k3));N.append((n*1.+u*a+v*b)/3**.5)
                k2=b_/2**.5
                for i in range(4):   # meio das quinas (dois pontos por lado para o canto ficar redondo)
                    a,b=can[i];c,d=can[(i+1)%4];lado=(u*(a+c)+v*(b+d))/2;ao_=(u*(c-a)+v*(d-b))/2
                    for sg in(-1,1):P.append(cen+(n+lado)*(L+k2)+ao_*sg*L);N.append((n+lado)/2**.5)
                T=[0,2,1,0,3,2]
                for i in range(4):
                    j=(i+1)%4;p0,p1=8+2*i,9+2*i;T+=[i,j,p1,i,p1,p0];T+=[i,p0,4+i];T+=[j,4+j,p1]
                A=np.concatenate([ao,ao*.86,np.stack([ao[:,(i+q)%4]*.9 for i in range(4) for q in(0,1)],1)],1);manda(np.stack(P,1),np.broadcast_to(np.stack(N),(k_,16,3)).astype(float),A,T)
                P=np.stack([cen+n*(.5-b_*.32)+(u*a+v*b)*.5 for a,b in can],1);manda(P,np.broadcast_to(n,(k_,4,3)).astype(float),ao*.85,[0,2,1,0,3,2],.74)
        return M
def monta(partes,pose,esc,redondo=0,M=None,base=(0,0,0)):   # partes: nome -> (grade,pivô,pai)
    M=M or Malha();T={}
    def tr(n):
        if n in T:return T[n]
        g,p,pai=partes[n];q=pose.get(n,(0,0,0));mundo=len(q)==4;q=q[:3];R=giro(*q);p=np.array(p,float);d=np.array(q[3:6],float) if len(q)>3 else 0;t=(p-R@p if n=='tronco' else p)+d
        if pai:Rp,tp=tr(pai);R,t=(R if mundo else Rp@R),Rp@t+tp   # mundo: a arma fica virada para onde a pose diz, sem depender do braço
        T[n]=(R,t);return T[n]
    c_=next((k for k in('cabeca','cara','touro') if k in partes),None)
    if c_:R,t=tr(c_);M.cab=(*((R@np.array((0,5.,2))+t)*esc+np.array(base,float)),esc)   # onde fica o rosto, para os retratos
    for n,(g,p,pai) in partes.items():
        R,t=tr(n);gs=g if isinstance(g,(list,tuple)) else [g]
        for q in gs:q.malha(M,esc,R,t*esc+np.array(base,float),redondo=redondo)
    return M
