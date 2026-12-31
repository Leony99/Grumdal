# Feras de quatro patas, cavaleiros e rodas
from armas2 import *
def fera(o):
    W,Hh,L,Q,r=[o[k] for k in('W','H','L','Q','r')];pl=o['pl'];P={};g=G(70,100,110,8);b=lambda a,c,s=0,p=pl:bloco(g,a,c,p,0,0,s)
    b((-W,Q,-L),(W,Q+Hh-o.get('magro',0),L-4));b((-W-o.get('ombro',1),Q-1,L*.15),(W+o.get('ombro',1),Q+Hh+o.get('corcova',1),L),1);b((-W-o.get('anca',0),Q,-L-1),(W+o.get('anca',0),Q+Hh-1,-L*.45),2)
    if o.get('ventre'):g.caixa((-W+1,Q-1,-L+2),(W-1,Q+2,L-2),pix(o['ventre']),var=0)
    if o.get('x'):o['x'](g)
    o.get('felpa') and felpa(g,o['felpa'],3);P['tronco']=(g,(0,Q+Hh/2,0),None)
    a,c,d=o.get('pesc',(4,10,4));n=G(50,70,50,14);bloco(n,(-a,-4,-d),(a,c,d),o.get('plp',pl),0,0,3);o.get('xpesc') and o['xpesc'](n);o.get('felpa') and felpa(n,o['felpa'],5);P['pesc']=(n,(0,Q+Hh-3,L-2),'tronco');P['cara']=(o['cara'](),(0,c-1,1),'pesc')
    if o.get('rabo'):P['rabo']=(o['rabo'](),(0,Q+Hh-2,-L),'tronco')
    for i,(x,z) in enumerate(((-1,L-r-1),(1,L-r-1),(-1,-L+r),(1,-L+r))):
        k=G(26,50,30,36);C=o.get('pata',pl);h=Q+3;bloco(k,(-r,-h+2,-r),(r,3,r),pl,0,0,i);bloco(k,(-r-.0,-h*.35,-r-(1 if i>1 else 0)),(r,4,r+1),pl,0,0,i+4)
        if o.get('casco'):bloco(k,(-r-1,-h,-r-1),(r+1,-h+3,r+1),T('preto'))
        else:bloco(k,(-r,-h,-r),(r,-h+3,r+2),C,0,0,6);[k.caixa((q,-h,r+2),(q+1,-h+1,r+3),o.get('garra',OSSO[1])) for q in range(-r,r,2)]
        o.get('xpata') and o['xpata'](k,i,h);o.get('felpa') and felpa(k,o['felpa'],i);P['pata%d'%i]=(k,(x*(W-r+1),Q+2,z),None)
    return P
FER=dict(parado={'pesc':(30,0,0),'cara':(-26,8,0),'rabo':(20,0,0),'pata0':(-5,0,0),'pata3':(5,0,0),'pata1':(3,0,0)},anda={'tronco':(-3,0,0),'pesc':(44,0,0),'cara':(-36,0,0),'rabo':(56,0,0),'pata0':(-44,0,0),'pata1':(-18,0,0),'pata2':(38,0,0),'pata3':(20,0,0)},golpe={'tronco':(-10,0,0),'pesc':(40,0,0),'cara':(-30,-10,0),'rabo':(60,0,0),'pata0':(-56,0,0),'pata1':(-34,0,0),'pata2':(18,0,0),'pata3':(26,0,0)})
def cara_fera(pl,w=4,hh=7,d=4,foc=(2,-3,1,6),olho='#ffc21a',ore=(3,2),dente=1,nariz='#1a1412',claro=None,x=None,luz=0,plf=None,felp=0,ye=2):   # lobo, hiena, pantera, javali, urso…
    h=G(70,70,70,26);bloco(h,(-w,-3,-d),(w,-3+hh,d+1),pl,0,0);a,y0,y1,z=foc;bloco(h,(-a,y0,d),(a,y1,d+1+z),plf or claro or pl,0,0,2);bloco(h,(-a,y1-1,d),(a,y1+1,d+z*.6),pl,0,0,3);h.caixa((-a+.5,y1-1,d+z),(a-.5,y1+.0,d+2+z),nariz);h.caixa((-a,y0+1,d+1),(a,y0+1.9,d+1+z),mist(pl[0],'#1a0c0a',.6),0,'pinta',var=0)
    if dente:[bx(h,s,(a-1,y0-1,d+z-1+0),(a,y0+1.5,d+z),'#f4efe0') for s in(-1,1)];[bx(h,s,(a-.1,y0+1,d+q),(a+.9,y0+2,d+q+1),'#f4efe0') for s in(-1,1) for q in range(2,int(z),2)]
    for s in(-1,1):
        bx(h,s,(1,ye,d),(w,ye+1.9,d+1),mist(pl[0],'#0c0806',.5),0,modo='pinta',var=0);bx(h,s,(1.0,ye,d),(w-1,ye+1,d+1.4),olho,LUZ if luz else 0,var=0);bx(h,s,(1,ye+2,d),(w+.0,ye+3,d+2),pl[0])
        if ore:L,b=ore;[bx(h,s,(w-b-(i*.4),hh-3+i,-1-b/2),(w-.0-(i*.3 if i>L-2 else 0),hh-2+i,1),pl[1] if i<L-1 else pl[0]) for i in range(L)];bx(h,s,(w-b+.6,hh-3,0),(w-.6,hh-3+L-1,1),mist(pl[0],'#c07a68',.5),modo='pinta')
    x and x(h);felp and felpa(h,felp,9);return h
def rabo_peludo(pl,L=14,r=2.4,ponta=None,fel=.2):
    g=G(24,60,30,46);bloco(g,(-1,-5,-1),(1,1,1),pl,0,0);g.livre((-5,-L-4,-5),(5,-2,5),lambda X,Y,Z:np.hypot(X,Z)<r*np.sin(np.clip((-Y-1)/(L+2),0,1)*2.9)+.4,lambda X,Y,Z:np.where((Y<-L*.72)[...,None]&bool(ponta),H(ponta or '#ffffff'),pix(pl)(X,np.floor(Y/2),Z)),var=.04);fel and felpa(g,fel);return g
def rabo_fino(pl,L=16,ponta='crina'):
    g=G(20,60,30,46);bloco(g,(-1,-L,-1),(1,1,1),pl,0,0);ponta and g.caixa((-2,-L-5,-2),(2,-L,2),fio(ponta) if ponta in PELO else pix(T(ponta)),var=0);return g
def faz_fera(nome,o,cav=None,E=E2,Ec=None,sela=None,q=None,qc=None,quais=QUAIS,dz=0):
    P=fera(o) if 'W' in o else o['P'];R=pessoa(cav) if cav else None;C={};q=q or FER;ex=None
    if R:Q,ex=golpes.tudo(R,cav);quais=tuple(Q);calmo=golpes.jeito(cav)=='arco';q={k:q[k if k in('parado','anda') else 'golpe' if k in('golpe','fim') and not calmo else 'parado'] for k in quais}
    for ps in quais:
        L=[(P,q[ps],E,(0,0,0))]
        if R:
            Ec_=Ec or E;m=dict(Q[ps]);m.update((qc or {}).get(ps,{}) if 'arma' not in str(qc) else {});t=-min(0,q[ps].get('tronco',(0,0,0))[0]);L.append((R,m,Ec_,(0,sela*E-(cav['f']['q']-1)*Ec_+t*.004,dz*E-t*.006)))
        C[ps]=L
    grava(nome,C,extra=ex)
def roda(R,e,c='madeira',aro=None,raios=6,cubo='ferro',pinos=0):   # roda raiada
    r=G(int(2*e+14),int(2*R+12),int(2*R+12),int(R+5));t=T(c);A=lambda Y,Z:np.arctan2(Y,Z)
    r.livre((-e,-R,-R),(e,R,R),lambda X,Y,Z:(np.hypot(Y,Z)<R)&((np.hypot(Y,Z)>R-2.4)|(np.hypot(Y,Z)<2.4)|(abs(np.sin(A(Y,Z)*raios/2))*np.hypot(Y,Z)<1.1)),lambda X,Y,Z:np.where((np.hypot(Y,Z)>R-1.3)[...,None]&bool(aro),H(T(aro)[2] if aro else '#000000'),np.where((np.hypot(Y,Z)>R-2.6)[...,None],pix(t[:3])(X,Y,Z),pix(t[1:])(X,Y,Z))),METAL if aro in METAIS and mt(c) else 0,var=.03);mat(r,(-e-1,-1.9,-1.9),(e+1,2,2),cubo,0,0)
    if pinos:[r.caixa((x,np.sin(a)*(R-1)-1,np.cos(a)*(R-1)-1),(x+1.5,np.sin(a)*(R-1)+1,np.cos(a)*(R-1)+1),T(pinos)[3]) for a in np.arange(0,2*pi,pi/4) for x in(-e-1,e)]
    return r
def tubo(g,z0,z1,R,y,n,oco=0,t=None,x=0):   # cilindro deitado, de z0 a z1
    f=pix(T(n)) if n in PAL else n;g.livre((x-R,y-R,z0),(x+R,y+R,z1),lambda X,Y,Z:(np.hypot(X-x,Y-y)<R)&(np.hypot(X-x,Y-y)>=oco),lambda X,Y,Z:f(X,Y,Z)*np.clip(1+(Y-y)/R*.14,.8,1.2)[...,None],mt(n) if t is None else t,var=0)
def disco(g,y0,y1,R,n,x=0,z=0,oco=0,t=None):   # cilindro em pé
    f=pix(T(n)) if n in PAL else n;g.livre((x-R,y0,z-R),(x+R,y1,z+R),lambda X,Y,Z:(np.hypot(X-x,Z-z)<R)&(np.hypot(X-x,Z-z)>=oco)&(Y>y0)&(Y<y1),f,mt(n) if t is None and n in PAL else (t or 0),var=0)
def rebites(g,P,cor=OUROC):[g.caixa(p,(p[0]+1,p[1]+1,p[2]+1),cor,METAL) for p in P]
def bandeira(g,x,y,z,h=14,n='azul'):g.caixa((x,y,z),(x+1,y+h,z+1),COUROE);[g.caixa((x,y+h-7,z-1-i),(x+1,y+h-(0 if i<7 else 1+(i-7)),z-i),pix(T(n)),var=0) for i in range(9)]
def rosto_anao(g,y,z,s=1):   # rosto de anão em bronze
    mat(g,(-4,y,z),(4,y+7,z+2),'latao');mat(g,(-4,y-6,z),(4,y+1,z+3),'ouro',2,0);mat(g,(-2,y-9,z),(2,y-6,z+3),'ouro',3,0);[bx(g,q,(1,y+3,z+1),(3,y+5,z+2),'#ffe9a0',LUZ,modo='pinta',var=0) for q in(-1,1)];g.caixa((-1,y+1,z+2),(1,y+4,z+4),OUROC,METAL);mat(g,(-5,y+6,z),(5,y+8,z+3),'cobre',1,0)
def arco_(pre,n,x,y=0):return {f'{pre}{i}':(x,y,0) for i in range(n)}
def dragao(o):   # corpo, pescoço e cauda em gomos, asas de qualquer tipo; ossos=1 deixa só o esqueleto
    pl,cl=o['pl'],o.get('ventre',o['pl']);W,Hh,L,Q,r=[o[k] for k in('W','H','L','Q','r')];P={};osso=o.get('ossos');nn,nr,nl=o.get('pesc',(4,4,5));esp=o.get('esp',OSSO[2]);g=G(80,100,110,10)
    def gomo(g,a,b,s=0):
        if osso:
            x1,y1,z1=b;xm,ym=(a[0]+x1)/2,y1-2;g.caixa((-1,y1-2,a[2]),(1,y1,z1),pix(pl),var=0);g.livre(a,b,lambda X,Y,Z:(np.floor(Z-a[2])%3<1)&(X>a[0])&(X<x1)&(Y>a[1])&(Y<y1)&(Z>a[2])&(Z<z1)&((X<a[0]+1)|(X>x1-1)|(Y>y1-1)|(Y<a[1]+1)&(abs(X)>1)),pix(pl,2),var=.03)
        else:bloco(g,a,b,pl,0,0,s);g.caixa((a[0]+1,a[1]-1,a[2]),(b[0]-1,a[1]+1,b[2]),lambda X,Y,Z:pix(cl)(X,Y,Z)*np.where((np.floor(Z)%3<1)[...,None],.82,1),var=0)
    gomo(g,(-W,Q,-L),(W,Q+Hh,L));gomo(g,(-W-1,Q-1,L*.1),(W+1,Q+Hh+1,L-1),2);osso and g.caixa((-2,Q+3,-3),(2,Q+Hh-3,5),lambda X,Y,Z:mist('#5cc8ea','#e0ffff',np.round(acaso(X,Y,Z)*2)/2),LUZ,var=0)
    for z in range(-L,L,4):g.caixa((-.5,Q+Hh,z),(.5,Q+Hh+3+(z%8==0),z+2),esp)
    o.get('x') and o['x'](g);P['tronco']=(g,(0,Q+Hh/2,0),None);pai='tronco';piv=(0,Q+Hh-nr,L-1)
    for i in range(nn):
        a=max(2,nr-i*.45);n=G(40,50,40,20);gomo(n,(-a,-a,-1),(a,a,nl+1),i);n.caixa((-.5,a,1),(.5,a+2.5,3),esp);i==0 and o.get('xpesc') and o['xpesc'](n);P[f'pesc{i}']=(n,piv,pai);pai=f'pesc{i}';piv=(0,0,nl)
    P['cara']=(o['cara'](),(0,0,nl-1),pai);pai='tronco';piv=(0,Q+Hh-4,-L+1);nt,tr_,tl=o.get('cauda',(6,4,5))
    for i in range(nt):
        a=max(1,tr_*(1-i/nt*.8));n=G(40,40,40,16);gomo(n,(-a,-a,-tl-1),(a,a,1),i+4) if a>1.6 else bloco(n,(-a,-a,-tl-1),(a,a,1),pl,0,0,i);n.caixa((-.5,a,-3),(.5,a+1.6,-1.5),esp);i==nt-1 and o.get('ponta') and o['ponta'](n,-tl);P[f'rabo{i}']=(n,piv,pai);pai=f'rabo{i}';piv=(0,0,-tl)
    for s,l in((-1,'D'),(1,'E')):P['asa'+l]=(o['asa'](s),(s*(W-1),Q+Hh-1,L*.35),'tronco')
    for i,(x,z) in enumerate(((-1,L-r-2),(1,L-r-2),(-1,-L+r+1),(1,-L+r+1))):
        if o.get('sempata'):break
        k=G(30,50,34,34);h=Q+4
        if osso:bloco(k,(-1,-h+2,-1),(1,3,1),pl,0,0,i);bloco(k,(-2,1,-2),(2,4,2),pl,0,0,1);bloco(k,(-2,-h*.5-1,-2),(2,-h*.5+1,2),pl,0,0,2)
        else:bloco(k,(-r-1,-h*.5,-r-1),(r+1,4,r+2),pl,0,0,i);bloco(k,(-r,-h+2,-r),(r,-h*.5,r),pl,0,0,i+2)
        bloco(k,(-r,-h,-r),(r,-h+2,r+3),pl,0,0,5);[k.caixa((q,-h,r+3),(q+1,-h+2,r+5),esp if osso else OSSO[2]) for q in range(-r,r,2)];P['pata%d'%i]=(k,(x*(W-r+1),Q+2,z),None)
    return P
def cara_dragao(pl,cl,w=4,foc=9,olho='#ffc21a',ch=(OSSO[2],1),osso=0,cri=None):
    h=G(60,70,80,26);bloco(h,(-w,-w+1,-2),(w,w+1,6),pl,0,0);bloco(h,(-w+1,-1,6),(w-1,w-1,6+foc),pl,0,0,2);bloco(h,(-w+1,-w+1,5),(w-1,-1.9,5+foc-1),cl,0,0,3);bloco(h,(-w+1,w-2,5+foc-2),(w-1,w,6+foc),pl,0,0,4)
    for s in(-1,1):
        [bx(h,s,(w-1.5,-2.5,z),(w-.5,-1,z+1),'#f6f0e0') for z in range(8,5+foc,2)];bx(h,s,(w-.9,1,2),(w+.6,3,5),'#140e0c' if osso else olho,LUZ if not osso else 0,var=0);osso and bx(h,s,(w-.9,1.4,3),(w+.9,2.4,4),olho,LUZ,var=0);bx(h,s,(w-1,3,1),(w+1,4,6),pl[0]);bx(h,s,(1,1.6,5+foc),(2,2.6,6+foc),'#1a1210',modo='pinta')
        if ch:c,k=ch;traco(h,[(s*(w-1),w,0),(s*(w+1),w+4*k,-4*k),(s*(w+1),w+6*k,-10*k)],1.6,.7,c);traco(h,[(s*w,1,-1),(s*(w+3),1,-4*k)],1.1,.6,c)
    if cri:[h.caixa((-.5,w+1,z),(.5,w+3+z%2,z+1),cri) for z in range(-2,5)]
    return h
DRG=dict(parado={**arco_('pesc',3,-30),'pesc3':(20,0,0),'pesc4':(30,0,0),'cara':(56,0,0),**arco_('rabo',2,-14),**{f'rabo{i}':(8,10,0) for i in range(2,8)},'asaD':(-8,26,-20),'asaE':(-8,-26,20)},
 anda={'tronco':(-4,0,0),**arco_('pesc',3,-22),'pesc3':(20,0,0),'pesc4':(24,0,0),'cara':(34,0,0),**arco_('rabo',8,4),'asaD':(-40,16,-14),'asaE':(-40,-16,14),'pata0':(36,0,0),'pata1':(28,0,0),'pata2':(56,0,0),'pata3':(64,0,0)},
 golpe={'tronco':(-14,0,0),**arco_('pesc',3,-20),'pesc3':(34,0,0),'pesc4':(34,0,0),'cara':(34,0,0),**arco_('rabo',8,-3,8),'asaD':(-30,10,24),'asaE':(-30,-10,-24),'pata0':(-30,0,0),'pata1':(-44,0,0),'pata2':(40,0,0),'pata3':(50,0,0)})
def costura(g,P,z,cor='#2a1a16'):   # cicatriz costurada
    for i,(x,y) in enumerate(P):g.caixa((x,y,z-1),(x+1,y+1,z+.0),cor,0,'pinta',var=0);i%2 or [g.caixa((x+a,y+b,z-1),(x+a+1,y+b+1,z),cor,0,'pinta',var=0) for a,b in((-1,1),(1,-1))]
