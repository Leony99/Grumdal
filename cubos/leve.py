# Formato leve das peças: junta faces vizinhas em retângulos e guarda cor (nítida) e sombra de canto (suave) numa imagem só.
# Arquivo .blo = 4 bytes do tamanho do texto + JSON + malha comprimida (zlib) + imagem WebP sem perda
import numpy as np,json,zlib,io,struct,os
from PIL import Image
from nucleo import FACES,giro,AQ
SAI=os.path.join(AQ,'../jogo/blocos')
def faces(g):   # retângulos de uma grade: (cantos, normal, tipo) e, para cada face de cubinho, cor e lugar no retângulo
    F0=g.f
    if not F0.any():return None
    q=[np.flatnonzero(F0.any(axis=e)) for e in((1,2),(0,2),(0,1))];sl=tuple(slice(a[0],a[-1]+1) for a in q);f=F0[sl];C=g.c[sl];T=g.t[sl];o=g.o-np.array([a[0] for a in q]);F=np.pad(f,1);R=[];base=0;V=getattr(g,'viz',None)
    if V is not None:   # camada de cima: a face encostada na camada de baixo não aparece
        W=np.pad(V,1);F=F|W[tuple(slice(a[0],a[-1]+3) for a in q)]
    for k,(n,u,v) in enumerate(FACES):
        n,u,v=map(np.array,(n,u,v));an,au,av=[int(np.flatnonzero(x)[0]) for x in(n,u,v)];su,sv=int(u[au]),int(v[av]);viz=F[tuple(slice(1+n[i],F.shape[i]-1+n[i]) for i in range(3))];I=np.argwhere(f&~viz)
        if not len(I):continue
        t=T[tuple(I.T)].astype(int);pn,pu,pv=I[:,an],I[:,au]*su,I[:,av]*sv   # pu e pv crescem no sentido de u e v
        s=np.lexsort((pu,pv,pn));I,t,pn,pu,pv=I[s],t[s],pn[s],pu[s],pv[s]
        nova=np.r_[True,(np.diff(pn)!=0)|(np.diff(pv)!=0)|(np.diff(pu)!=1)|(np.diff(t)!=0)];tira=np.cumsum(nova)-1;ini=np.flatnonzero(nova);comp=np.diff(np.r_[ini,len(I)])
        a,b,c,d,e=pn[ini],pu[ini],comp,t[ini],pv[ini];s2=np.lexsort((e,d,c,b,a));m=np.r_[True,(np.diff(a[s2])!=0)|(np.diff(b[s2])!=0)|(np.diff(c[s2])!=0)|(np.diff(d[s2])!=0)|(np.diff(e[s2])!=1)]
        rid=np.empty(len(ini),int);rid[s2]=np.cumsum(m)-1;pr=s2[m];alt=np.diff(np.r_[np.flatnonzero(m),len(ini)]);r=rid[tira]
        Q=I+1+n;oc=lambda x:F[tuple((Q+x).T)].astype(np.float32);ao=[]
        for x,y in((0,0),(1,0),(1,1),(0,1)):s1,s3,sc=oc(u*(2*x-1)),oc(v*(2*y-1)),oc(u*(2*x-1)+v*(2*y-1));ao.append(1-np.where(s1*s3>0,3,s1+s3+sc)*.115)
        # canto inicial de cada retângulo, em cubinhos
        p0=np.zeros((len(pr),3));p0[:,an]=a[pr]+(1 if n[an]>0 else 0);p0[:,au]=b[pr]*su+(0 if su>0 else 1);p0[:,av]=e[pr]*sv+(0 if sv>0 else 1);p0-=o
        w,h=c[pr],alt;P=np.stack([p0,p0+u*w[:,None],p0+u*w[:,None]+v*h[:,None],p0+v*h[:,None]],1)
        R.append(dict(P=P,n=n,t=d[pr],w=w,h=h,r=r+base,x=pu-b[pr][r],y=pv-e[pr][r],c=C[tuple(I.T)],ao=np.stack(ao,1)));base+=len(pr)
    J=lambda k:np.concatenate([q[k] for q in R])
    return dict(P=J('P'),n=np.concatenate([np.repeat(q['n'][None],len(q['P']),0) for q in R]),t=J('t'),w=J('w'),h=J('h'),r=J('r'),x=J('x'),y=J('y'),c=J('c'),ao=J('ao'))
def atlas(L):   # encaixa os retângulos em prateleiras; devolve posição de cada um e a imagem
    w=np.concatenate([q['w'] for q in L])+2;h=np.concatenate([q['h'] for q in L])+2;lado=max(int(2**np.ceil(np.log2(np.sqrt((w*h).sum()*1.04)))),int(w.max()),64);s=np.lexsort((-w,-h));X=np.zeros(len(w),int);Y=np.zeros(len(w),int);x=y=alt=0
    for i,a,b in zip(s.tolist(),w[s].tolist(),h[s].tolist()):
        if x+a>lado:x=0;y+=alt;alt=0
        X[i]=x;Y[i]=y;x+=a;alt=max(alt,b)
    im=np.zeros((y+alt,lado,3),np.float32);so=np.zeros((y+alt,lado),np.float32);pe=np.zeros((y+alt,lado),np.float32);k=0
    for q in L:
        n=len(q['w']);q['X'],q['Y']=X[k:k+n],Y[k:k+n];k+=n;r=q['r'];px,py=q['X'][r]+1+q['x'],q['Y'][r]+1+q['y'];im[py,px]=q['c']
        for m,dx,dy in((q['x']==0,-1,0),(q['x']==q['w'][r]-1,1,0),(q['y']==0,0,-1),(q['y']==q['h'][r]-1,0,1)):im[py[m]+dy,px[m]+dx]=q['c'][m]
        for i,(a,b) in enumerate(((0,0),(1,0),(1,1),(0,1))):np.add.at(so,(py-1+b,px-1+a),q['ao'][:,i]);np.add.at(pe,(py-1+b,px-1+a),1)
    A=np.where(pe>0,so/np.maximum(pe,1),1);return Image.fromarray((np.dstack([np.clip(im,0,1),A])*255+.5).astype(np.uint8),'RGBA')
def quat(R):
    w=np.sqrt(max(0,1+R[0,0]+R[1,1]+R[2,2]))/2;x=np.copysign(np.sqrt(max(0,1+R[0,0]-R[1,1]-R[2,2]))/2,R[2,1]-R[1,2]);y=np.copysign(np.sqrt(max(0,1-R[0,0]+R[1,1]-R[2,2]))/2,R[0,2]-R[2,0]);z=np.copysign(np.sqrt(max(0,1-R[0,0]-R[1,1]+R[2,2]))/2,R[1,0]-R[0,1]);return[round(float(q),5) for q in(x,y,z,w)]
def poses(P,pose):   # giro e lugar de cada peça em relação à peça que a segura
    T={};S={}
    def tr(n):
        if n in T:return T[n]
        g,p,pai=P[n];q=pose.get(n,(0,0,0));p=np.array(p,float);esc=[]
        if isinstance(q,dict):R=np.array(q['R']);d=np.array(q.get('d',(0,0,0)),float);mundo=q.get('m');esc=[round(q['s'],3)] if 's' in q else []
        else:mundo=len(q)==4;q=q[:3] if mundo else q;R=giro(*q[:3]);d=np.array(q[3:6],float) if len(q)>3 else np.zeros(3)
        t=(p-R@p if n=='tronco' else p)+d;Rl=R
        if pai:
            Rp,tp=tr(pai);mp=np.zeros(3)
            if mundo:Rl=Rp.T@R
            W=(Rp@Rl,Rp@t+tp)
        else:W=(R,t)
        T[n]=W;S[n]=quat(Rl)+[round(float(x),3) for x in t]+esc;return W
    for n in P:tr(n)
    return S,T
def baixo(P,T,n):
    g=P[n][0];R,t=T[n];return min([((z.leve['P'].reshape(-1,3)@R.T+t)[:,1]).min() for z in(g if isinstance(g,(list,tuple)) else [g]) if z.leve] or [9e9])
def assenta(P,q,chao,ps):   # arma e asa não atravessam o chão (que é o pé); cabo comprido em pé encosta nele
    for n in P:
        if n[:4]!='arma' and n[:3]!='asa':continue
        S,T=poses(P,q);y=baixo(P,T,n);R,t=T[n];pai=P[n][2];Rp=T[pai][0];falta=chao+.05-y;g=P[n][0];longo=n[:4]=='arma' and ps=='parado' and R[1,1]>.97 and hasattr(g,'f') and np.flatnonzero(g.f.any(axis=(0,2)))[0]-g.o[1]<-11
        if falta<=0 and not(longo and falta>-9):continue
        d=t-T[pai][1]-Rp@np.array(P[n][1],float)
        if n[:4]=='arma' and R[1,1]>.8:q[n]=dict(R=R,m=1,d=Rp.T@(d+R[:,1]*falta/R[1,1]));continue
        lado=(1 if n[-1]=='E' else -1)
        for i in range(60):
            v=R[:,1] if n[:4]=='arma' else np.array((lado,-.2,0.));e=np.cross(v,(0,1,0));e/=np.linalg.norm(e)+1e-9;a=np.radians(2.5);K=np.array(((0,-e[2],e[1]),(e[2],0,-e[0]),(-e[1],e[0],0)));R=(np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K)@R;q[n]=dict(R=R,m=1,d=Rp.T@d)
            if baixo(P,poses(P,q)[1],n)>=chao:break
def salva(nome,camadas,sai=None,fixo=0,extra=None):   # camadas: [(peças, {pose: (giros, escala, base)})]; a primeira pose é a parada
    import golpes
    for P,ps in camadas:
        golpes.solta_asas(P)
        if any('plumaD' in v[0] for v in ps.values()):extra=dict(dict(bate=.4),**(extra or {}))
    L=[];Cs=[];NP=list(camadas[0][1]);chao={k:9e9 for k in NP}
    for P,ps in camadas:
        pc=[];nomes=list(P)
        for n in nomes:
            g=P[n][0];gs=g if isinstance(g,(list,tuple)) else [g];ids=[]
            for q in gs:
                f=getattr(q,'leve',None) or faces(q);q.leve=f
                if f:ids.append(len(L));L.append(f)
            pc.append(dict(n=n,p=nomes.index(P[n][2]) if P[n][2] else -1,m=ids))
        S={};pes='anteD' in P
        for k in NP:
            q,E,b=ps[k];T=poses(P,q)[1]
            for n in nomes:
                if n[:4]=='arma' or n[:5]=='corda' or n=='clarao' or pes and(n[:3]=='asa' or n in('capap','capa')):continue
                chao[k]=min(chao[k],baixo(P,T,n)*E+b[1])
        Cs.append(dict(pecas=pc,poses=S))
    for (P,ps),c in zip(camadas,Cs):
        for k in NP:q,E,b=ps[k];q=dict(q);fixo or assenta(P,q,(chao[k]-b[1])/E,k);s=poses(P,q)[0];c['poses'][k]=dict(j=[s[n] for n in P],e=E,b=[float(x) for x in b])
    if fixo:chao={k:0 for k in NP}
    for c in Cs:
        for k in NP:c['poses'][k]['b'][1]-=float(chao[k]);c['poses'][k]['b']=[round(x,4) for x in c['poses'][k]['b']]
    im=atlas(L);V=[];N=[];U=[];M=[]
    for q in L:
        k=len(q['P']);uv=np.stack([q['X']+1,q['Y']+1],1)[:,None]+np.stack([np.zeros((k,2)),np.stack([q['w'],0*q['w']],1),np.stack([q['w'],q['h']],1),np.stack([0*q['h'],q['h']],1)],1)
        M.append([k*4,k*6]);V.append(q['P'].reshape(-1,3));N.append(np.repeat(q['n'],4,0));U.append(np.concatenate([uv.reshape(-1,2),np.stack([np.repeat(q['t'],4),np.zeros(k*4)],1)],1))
    bruto=b''.join([np.concatenate(V).astype('<f4').tobytes(),np.concatenate(N).astype('<f4').tobytes(),np.concatenate(U)[:,:2].astype('<f4').tobytes(),np.concatenate(U)[:,2:].astype('<f4').tobytes(),np.concatenate([(np.arange(m[0]//4)[:,None]*4+np.array([0,2,1,0,3,2])).ravel() for m in M]).astype('<i4').tobytes()])
    z=zlib.compress(bruto,9);w=io.BytesIO();im.save(w,'WEBP',lossless=True,exact=True,quality=60,method=4);w=w.getvalue()
    j=json.dumps(dict(v=1,malhas=M,camadas=Cs,bruto=len(bruto),z=len(z),im=len(w),**(extra or {})),separators=(',',':')).encode();os.makedirs(sai or SAI,exist_ok=True)
    with open(os.path.join(sai or SAI,nome+'.blo'),'wb') as f:f.write(struct.pack('<I',len(j))+j+z+w)
    return sum(m[1]//3 for m in M),len(j)+len(z)+len(w),im.size
