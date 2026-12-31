# Campo no formato do Castle Wars (84 x 54 m): terra larga no meio, mato nas bordas e a mata um degrau acima
from terreno import *
from PIL import Image
import base2,base3,estilo3
from predio2 import f_pedra
CX,CZ=84,54;Z0=-32.   # z vai de -32 a 22
def zonas(X,Z,cast):
    n=ruido(X,0*X,Z,2.6)-.5;m=ruido(X+40,0*X,Z,.9)-.5;e=abs(Z+1.5+1.2*np.sin(X*.16))-11.2+n*4+m*1.6
    mata=(Z<-17.5-1.5*np.sin(X*.31))|(Z>15.5+1.2*np.sin(X*.27));r=np.hypot(X-10,Z+3) if cast else 0*X+99
    return e,mata,(r>9.2)&(r<11.6)
def campo2(nome,cast):
    p=16;I,J=np.meshgrid(np.arange(CX*p),np.arange(CZ*p),indexing='ij');X,Z=I//p+.5-CX/2,J//p+.5+Z0;X2,Z2=(I//2+.5)/8-CX/2,(J//2+.5)/8+Z0
    e,_,anel=zonas(X2,Z2,cast);mata=zonas(X,Z,cast)[1];r=acaso(I,J);b=acaso(I//p,J//p,3)
    C=esc(('#4f7d1c','#5b8c22','#69992a','#79a836'),np.clip(.30*r+.45*acaso(I//2,J//2,1)+.26*b,0,.999));T=esc(('#8d6a45','#9c784f','#ab875b','#ba9668'),np.clip(.35*r+.35*acaso(I//2,J//2,4)+.34*ruido(X2,0*X2,Z2,2.2),0,.999))
    T=np.where((acaso(I//3,J//3,7)>.982)[...,None],H('#a09c95')*(.9+.2*r)[...,None],T);C=np.where((e<0)[...,None],T,C);C=np.where(((e>=0)&(e<.35))[...,None],C*.55+H('#8a7a45')*.45,C)
    q=J//8;L=((I+(q%2)*8)//16);bd=((I+(q%2)*8)%16==0)|(J%8==0);P=esc(('#85868a','#94959a','#a3a4a8','#b0b1b4'),np.clip(.72*acaso(L,q,9)+.28*r,0,.999))*np.where(bd,.72,1)[...,None];C=np.where((anel&(acaso(L,q,31)>.10))[...,None],P,C)
    C=np.where(mata[...,None],esc(('#33591c','#3d6821','#487527','#558430'),np.clip(.35*r+.4*acaso(I//2,J//2,1)+.26*b,0,.999)),C);HB=mata[::p,::p].astype(int)
    # sombra de canto ao pé do degrau
    for ax,d in((1,1),(1,-1),(0,1),(0,-1)):
        alto=np.roll(HB,d,ax);pe=(alto>HB)
        k=(J%p if ax==1 else I%p);k=k if d>0 else p-1-k;C*=np.where(np.repeat(np.repeat(pe,p,0),p,1)&(k<7),.68+.32*k/7,1)[...,None]
    Image.fromarray((np.clip(C,0,1)*255).astype(np.uint8).transpose(1,0,2)).save(AQ+'/cena/malhas/2_%s.png'%nome)
    M=Malha()
    def quads(P,N,c,uv):k=len(P);M.junta(P.reshape(-1,3).astype(np.float32),np.repeat(np.array(N,np.float32)[None],k*4,0),np.concatenate([np.repeat(c[:,None],4,1),np.ones((k,4,1))],2).reshape(-1,4).astype(np.float32),uv.reshape(-1,2).astype(np.float32),np.zeros((k*4,2),np.float32),(np.arange(k)[:,None]*4+np.array([0,2,1,0,3,2])).ravel())
    i,j=[q.ravel() for q in np.meshgrid(np.arange(CX),np.arange(CZ),indexing='ij')];h=HB.ravel().astype(float);cs=((0,1),(1,1),(1,0),(0,0));quads(np.stack([np.stack([i+a-CX/2,h,j+b+Z0],1) for a,b in cs],1),(0,1,0),np.ones((len(i),3)),np.stack([np.stack([(i+a)/CX,(j+b)/CZ],1) for a,b in cs],1));M.grava('2_%s_topo'%nome)
    M=Malha();s=1/16
    for dx,dz,cc in((0,1,((0,1),(1,1))),(0,-1,((1,0),(0,0))),(1,0,((1,1),(1,0))),(-1,0,((0,0),(0,1)))):
        viz=np.roll(HB,(-dx,-dz),(0,1))
        for a,b in np.argwhere(HB>viz):
            if not(0<=a+dx<CX and 0<=b+dz<CZ):continue
            u,v=[q.ravel() for q in np.meshgrid(np.arange(16),np.arange(16),indexing='ij')];o=np.array((a-CX/2,0,b+Z0))+np.array((cc[0][0],0,cc[0][1]));t=np.array((cc[1][0]-cc[0][0],0,cc[1][1]-cc[0][1]),float)
            P=np.stack([o+t*((u+x)*s)[:,None]+np.array((0,1,0))*((v+y)*s)[:,None] for x,y in((0,0),(1,0),(1,1),(0,1))],1);w=a*17+b*31;g=v>=13-(acaso(u,0*u+w)*3).astype(int);c=np.where(g[:,None],esc(('#3f6d30','#4a7a37','#568840'),acaso(u,v,0*u+w)),esc(('#6b4a2e','#7a5636','#89633f','#94704a'),np.clip(.5*acaso(u,v,0*u+w)+.5*acaso(u//2,v//2,0*u+w),0,.999)));quads(P,(dx,0,dz),c*(.75+.25*np.clip(v/6,0,1))[:,None],np.zeros((len(u),4,2)))
    M.grava('2_%s_lado'%nome)
def campo3(nome,cast):
    c=.5;nx,nz=int(CX/c),int(CZ/c);I,J=np.meshgrid(np.arange(nx),np.arange(nz),indexing='ij');X,Z=(I+.5)*c-CX/2,(J+.5)*c+Z0;e,mata,anel=zonas(X,Z,cast);r=acaso(I,J);x=(I//2+J//2)%2;sh=(.96+.08*r)[...,None]
    C=np.where((x==0)[...,None],H('#62a745'),H('#6db34d'))*sh;C=np.where((e<0)[...,None],np.where((x==0)[...,None],H('#ab8656'),H('#b69162'))*sh,C);C=np.where(((e<0)&(r>.985))[...,None],H('#a19d96'),C);C=np.where(anel[...,None],np.where(((I+J)%2==0)[...,None],H('#9a9da3'),H('#acafb4'))*sh,C);C=np.where(mata[...,None],np.where((x==0)[...,None],H('#4a8a3a'),H('#549642'))*sh,C)
    Ht=np.where(mata,2,0);g=G(nx,6,nz,2)
    for y in(-1,0,1,2):g.f[:,y+2,:]=y<=Ht;g.c[:,y+2,:]=np.where((y==Ht)[...,None],C,H('#8d6a45')*(.92+.16*acaso(I,J,y))[...,None])
    g.malha(Malha(),c,redondo=.07,pos=(0,-c,Z0+CZ/2)).grava('3_'+nome)
def enfeites():
    for s in(0,1):
        g=G(16,16,16,2)
        for k in range(12):
            a=acaso(k,s,1)*6.3;d=acaso(k,s,2)*5;x,z=int(d*np.cos(a)),int(d*np.sin(a));h=2+int(acaso(k,s,3)*5);g.caixa((x,0,z),(x+1,h,z+1),('#5f9c3a','#74b347','#86c455')[k%3],var=.03)
            if s and k%4==0:g.caixa((x-1,h,z),(x+2,h+1,z+1),('#f2efe6','#ffd34a','#e8605a')[k//4%3],var=.02);g.caixa((x,h,z-1),(x+1,h+1,z+2),('#f2efe6','#ffd34a','#e8605a')[k//4%3],var=.02)
        g.malha(Malha(),1/16).grava('2_tufo%d'%s)
        g=G(8,8,8,2)
        for x,z,h in((0,0,3),(1,1,2),(-2,0,2),(0,-2,1)):g.caixa((x,0,z),(x+1,h,z+1),'#6cbb4a',var=.06)
        if s:g.caixa((0,3,0),(1,4,1),'#ffd34a',var=.02);g.caixa((-2,2,0),(-1,3,1),'#f4f1ea',var=.02)
        g.malha(Malha(),.12,redondo=.15).grava('3_tufo%d'%s)
if __name__=='__main__':
    import sys
    if sys.argv[1]=='2':campo2('cerco',1);campo2('meio',0);enfeites()
    else:campo3('cerco',1);campo3('meio',0)
