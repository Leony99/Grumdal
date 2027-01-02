# Poses e golpes das pessoas. Cada golpe é uma sequência (prepara, bate, volta) e o braço é calculado para a mão chegar na arma.
# Medidas em relação ao meio dos ombros: x em meias larguras de ombro (negativo = direita, a mão da arma), y e z em comprimentos de braço; z para a frente.
import numpy as np
from nucleo import giro,G,LUZ,METAL
from fichas import W
OMBRO={'picareta','martelo','martelo_g','martelo_r','clava','chave','espada_g','espada_fogo','machado_lenha'}   # descansa no ombro
GUARDA={'espada','espada_o','cimitarra','faca','cutelo','machado_t','machadinha','bacamarte','dinamite','flecha','bengala'}   # arma baixa, ponta para a frente
FRENTE={'machadao':1,'machado_d':1,'machadinha':1,'machado_mino':1,'machado_rei':1,'machado_t':1,'machado_lenha':1,'foice':1,'cutelo':1,'glaive':1,'cimitarra':1,'espada':1,'espada_o':1,'espada_g':1,'espada_fogo':1,'picareta':1,'martelo':1,'martelo_g':1,'martelo_r':1,'chave':1,'faca':-1}   # lâmina feita de lado: vira para a frente
def vira(g,s=1):   # gira a grade: o lado -x (s=1) ou +x (s=-1) passa a ser a frente
    r=G.__new__(G);k=(lambda a:a.transpose(2,1,0,*range(3,a.ndim))[:,:,::-1]) if s>0 else (lambda a:a.transpose(2,1,0,*range(3,a.ndim))[::-1])
    r.f,r.c,r.t=k(g.f).copy(),k(g.c).copy(),k(g.t).copy();n=g.f.shape;r.o=np.array((g.o[2],g.o[1],n[0]-g.o[0]) if s>0 else (n[2]-g.o[2],g.o[1],g.o[0]),float);r.e=np.array(r.f.shape);return r
def vira_arma(n,g):return vira(g,FRENTE[n]) if n in FRENTE else g
def lim(g,e):q=np.flatnonzero(g.f.any(axis=tuple(i for i in range(3) if i!=e)));return q[0]-g.o[e],q[-1]+1-g.o[e]
class Corpo:
    def __init__(s,P,o):
        s.P=P;s.o=o;s.piv=np.array(P['tronco'][1],float);s.sh={l:np.array(P['braco'+l][1],float) for l in 'DE'};s.an={l:np.array(P['ante'+l][1],float) for l in 'DE'};s.mao={}
        for l in 'DE':
            a=P.get('arma'+l);esc='escudo' in (o.get(l) or '');s.mao[l]=np.array(a[1],float) if a and not esc else np.array((0,lim(P['ante'+l][0],1)[0]+2.5,0))
        s.S=abs(s.sh['D'][0]);s.A=abs(s.an['D'][1])+abs(s.mao['D'][1]);g=P['tronco'][0];y=int(s.sh['D'][1]+g.o[1]);x=int(g.o[0]);f=np.flatnonzero(g.f[x-4:x+4,max(0,y-13):y-2].any(axis=(0,1)));s.fz=(f[-1]+1-g.o[2]) if len(f) else 5
        s.cv=o.get('f',{}).get('cv',0) if isinstance(o.get('f'),dict) else 0
    def ponto(s,x,y,z):return np.array((x*s.S,s.sh['D'][1]+y*s.A,z*s.A))
def ik(c,l,alvo,Rt,fora=14):   # ângulos do braço para a mão chegar em alvo (já no referencial do tronco)
    sg=-1 if l=='D' else 1;sh,an,mao=c.sh[l],c.an[l],c.mao[l]
    def mao_(v):return sh+giro(v[0],v[1],v[2])@(an+giro(v[3],0,0)@mao)
    ref=np.array((-40.,0,sg*fora,-40.));pe=np.array((.004,.012,.012,.002))
    def r(v):e=np.r_[mao_(v)-alvo,(v-ref)*pe];return np.r_[e,max(0,v[3]+6)*.3,max(0,-128-v[3])*.3]
    best=None
    for ini in((-40,0,sg*fora,-40),(-130,0,sg*20,-50),(10,0,sg*20,-70)):
        v=np.array(ini,float);lam=1.
        e=r(v);E=e@e
        for _ in range(60):
            J=np.stack([(r(v+np.eye(4)[i]*.5)-e)/.5 for i in range(4)],1);d=np.linalg.solve(J.T@J+lam*np.diag(np.diag(J.T@J)+1e-6),-J.T@e);w=v+np.clip(d,-25,25);e2=r(w)
            if e2@e2<E:
                if E-e2@e2<1e-5:v,e,E=w,e2,e2@e2;break
                v,e,E=w,e2,e2@e2;lam*=.4
            else:
                lam*=4
                if lam>1e6:break
        if best is None or E<best[0]-1e-3:best=(E,v)
    v=best[1];return (v[0],v[1],v[2]),(v[3],0,0),mao_(v)
def pose(c,base,tr=(0,0,0),cab=None,D=None,E=None,**kw):
    """base: pernas etc. D/E: dict(m=(x,y,z) lugar da mão, a=(inclina,vira,tomba) ângulo da arma no mundo, d=quanto a arma corre na mão, v=pega a arma da outra mão nesse ponto do cabo)"""
    q=dict(base);t0=(tr[0]+c.cv,tr[1],tr[2]);q['tronco']=t0;Rt=giro(*t0);cb=cab or (0,0,0);q['cabeca']=(cb[0]-t0[0]*.8,cb[1]-tr[1]*.85,cb[2]-tr[2]*.6);cen=np.array((0,c.sh['D'][1],0.));arm={}
    for l,h in(('D',D),('E',E)):
        if not h:continue
        if 'v' in h:   # segunda mão no cabo
            p,R=arm['E' if l=='D' else 'D'];alvo=p+R@np.array((0,h['v'],0))
        else:
            m=np.array(h['m'],float);w=np.array((m[0]*c.S,m[1]*c.A,m[2]*c.A));
            if 'solto' not in h and abs(w[0])<c.S*.8 and w[1]<-c.A*.05:w[2]=max(w[2],c.fz+2.5)
            alvo=cen+Rt.T@w
        b,a,chegou=ik(c,l,alvo,Rt,h.get('fora',14));q['braco'+l]=b;q['ante'+l]=a
        if 'arma'+l in c.P and 'a' in h:
            R=giro(*h['a']);q['arma'+l]=dict(R=R,d=R_loc(b,a,Rt,R)@np.array((0,h.get('d',0),0.)),m=1);arm[l]=(chegou+Rt.T@R@np.array((0,h.get('d',0),0.))*0+0,Rt.T@R)
        elif 'arma'+l in c.P and 'q' in h:q['arma'+l]=h['q']
    q.update(kw);return q
def R_loc(b,a,Rt,R):return (giro(*b)@giro(*a)).T@Rt.T@R
FIRME={'pernaD':(0,-9,-4),'canelaD':(3,0,2),'pernaE':(-4,9,4),'canelaE':(6,0,-2)}
ATRAS={'pernaD':(12,-10,-4),'canelaD':(10,0,2),'pernaE':(-14,8,4),'canelaE':(8,0,-2)}      # peso na perna de trás
PASSO={'pernaD':(26,-6,-3),'canelaD':(10,0,0),'pernaE':(-34,4,3),'canelaE':(24,0,0)}       # avança a esquerda
PASSOD={'pernaE':(26,6,3),'canelaE':(10,0,0),'pernaD':(-34,-4,-3),'canelaD':(24,0,0)}
def espelha(q):   # troca direita e esquerda
    r={}
    for k,v in q.items():
        n=k[:-1]+{'D':'E','E':'D'}[k[-1]] if k[-1] in 'DE' and k[:-1] in('braco','ante','arma','perna','canela') else k
        if isinstance(v,dict):M=np.diag((-1.,1,1));d=np.array(v.get('d',(0,0,0)),float);v=dict(v,R=M@v['R']@M,d=M@d)
        elif len(v)>=3:v=(v[0],-v[1],-v[2])+tuple(v[3:])
        r[n]=v
    return r
def cai(l,sg):return dict(m=(sg*1.12,-.93,.10))   # braço solto ao lado
ESC=dict(bracoE=(4,0,17),anteE=(-34,0,-8),armaE=(0,14,0,W))
def montado(q):r=dict(q);r.update({'pernaD':(-62,0,-24),'canelaD':(62,0,18),'pernaE':(-62,0,24),'canelaE':(62,0,-18)});return r
def jeito(o):
    D,E,t=o.get('D') or '',o.get('E') or '',o['tipo'];esc='escudo' in E
    if o.get('golpe'):return o['golpe']
    if t=='arco' or 'arco' in D or 'arco' in E:return 'arco'
    if t in('tiro','punho'):return t
    if D=='estilingue':return D
    if D in('lanca_t','dinamite') :return 'joga'
    if D=='machadinha':return 'joga2'
    if E in('bombag','frasco'):return 'jogaE'
    if D=='estandarte':return 'corteE'
    if t=='duas':return 'duas'
    if D[:5]=='lanca' or D[:6]=='forcad' or D=='tridente':return 'estoca' if E or t=='montado' else 'estoca2'
    if D in('pa','bengala','espada_g'):return 'corte'
    if D in('foice',) and E:return 'corte'
    if 'cajado' in D or t=='magia' or not D:return 'magia'
    return 'corte' if E or D in('espada','chave') else 'machado'
def descansa(c,o,ps):
    """parado e andando"""
    D,E,t=o.get('D') or '',o.get('E') or '',o['tipo'];esc='escudo' in E;j=jeito(o);an=ps=='anda';base=dict(FIRME)
    if an:base={'pernaD':(-34,0,0),'canelaD':(22,0,0),'pernaE':(28,0,0),'canelaE':(28,0,0)}
    tr=(6,-3,0) if an else (0,0,0);cab=(0,6,0) if not an else (0,3,0);hD=hE=None;baixo=70 if an else 104
    def arma(n,sg):
        if n in OMBRO:return dict(m=(sg*1.08,-.30,.46),a=(-44,0,-sg*10),fora=20)
        if n in GUARDA:return dict(m=(sg*1.18,-.78,.44 if not an else .5),a=(baixo,sg*-6,0),fora=16)
        if n=='mosquete' and an:return dict(m=(sg*1.05,-.42,.46),a=(-30,0,-sg*8),fora=18)
        if n in('arco','arco_e','arco_o'):return dict(m=(sg*1.2,-.72,.42),a=(48,sg*10,0),fora=16)
        if n in('raio_v','raio_g','fogo_mao','fogo_maoz','luz_folha','runas_mao','estrela_mao','cristais','frasco','elmo_mao','bomba'):return dict(m=(sg*1.2,-.42,.66),a=(0,0,0),fora=16)
        if n in('bombag','saco'):return dict(m=(sg*1.12,-.5,.62),a=(0,0,0),fora=18)
        if n in('lampiao','corrente'):return dict(m=(sg*1.22,-.55,.55),a=(0,0,0),fora=18)
        if n=='estilingue':return dict(m=(sg*1.1,-.55,.6),a=(12,0,0),fora=16)
        return dict(m=(sg*1.34,-.44,.52),a=(6 if an else 0,0,0),fora=18)      # cabo comprido: em pé, apoiado no chão
    hD=arma(D,-1) if D else cai('D',-1);hE=arma(E,1) if E and not esc else cai('E',1)
    if an and not D:hD=dict(m=(-1.1,-.8,-.25))
    if an and not E:hE=dict(m=(1.1,-.8,.35))
    if t=='punho':hD,hE=dict(m=(-1.12,-.72,.42)),dict(m=(1.12,-.72,.42))
    if t=='montado':base={};tr=(6,0,0) if an else (0,0,0);hD=dict(m=(-1.15,-.5,.45),a=(24 if an else 4,0,0),fora=18) if 'lanca' in D else hD;hE=hE if E else dict(m=(.5,-.55,.6))
    q=pose(c,base,tr,cab,hD,hE);esc and q.update(ESC);return montado(q) if t=='montado' else q
def golpes(c,o):
    """devolve ({pose: giros}, ritmo) com ritmo=[[segundo, pose, suavidade]…]"""
    j=jeito(o);D,E,t=o.get('D') or '',o.get('E') or '',o['tipo'];esc='escudo' in E;lE=dict(E=None) if esc else dict(E=dict(m=(1.15,-.7,.3)));xE=ESC if esc else {};K={}
    if E and not esc and j in('corte','estoca'):lE=dict(E=dict(m=(1.25,-.45,.5),a=(0 if E not in GUARDA else 80,0,0)))
    P=lambda n,*a,**k:K.__setitem__(n,pose(c,*a,**k))
    R4=[[0,'parado'],[.38,'prep'],[.50,'prep'],[.64,'golpe'],[.74,'fim'],[.98,'fim'],[1.45,'parado'],[1.75,'parado']]
    if j in('corte','corteE'):
        o2=o;d=0
        P('prep',ATRAS,(-5,-24,0),(0,8,0),D=dict(m=(-1.25,.62,.02),a=(-48,0,8),fora=26),**lE,**xE)
        P('golpe',PASSO,(12,18,0),(-4,0,0),D=dict(m=(-.62,-.22,.86),a=(84,8,0)),**lE,**xE);P('fim',PASSO,(16,26,0),(-6,0,0),D=dict(m=(-.2,-.52,.80),a=(112,14,0)),**lE,**xE)
        if j=='corteE':   # estandarte na direita, espada na esquerda
            K.clear();haste=lambda:dict(m=(-1.34,-.44,.45),a=(-4,0,0),fora=18);cE=Corpo.__new__(Corpo);cE.__dict__.update(c.__dict__)
            P('prep',{k:v for k,v in espelha(ATRAS).items()},(-5,24,0),(0,-8,0),D=haste(),E=dict(m=(1.25,.62,.02),a=(-48,0,-8),fora=26));P('golpe',PASSOD,(12,-16,0),(-4,0,0),D=haste(),E=dict(m=(.62,-.22,.86),a=(84,-8,0)));P('fim',PASSOD,(16,-22,0),(-6,0,0),D=haste(),E=dict(m=(.2,-.52,.80),a=(108,-14,0)))
        return K,R4
    if j=='machado':   # cabo grande, duas mãos: sobe por cima do ombro e desce na frente
        y0,y1=lim(c.P['armaD'][0],1);curto=y0>-13;corre=0 if curto else 7;b=-6;fundo=16 if D=='picareta' else 0
        P('prep',ATRAS,(-9,-22,0),(4,8,0),D=dict(m=(-.62,.42,.36),a=(-62,0,14),d=0,fora=24),E=dict(v=-7,fora=10))
        P('golpe',PASSO,(20,10,0),(-8,0,0),D=dict(m=(-.30,-.22,.84),a=(82,4,0),d=corre,fora=8),E=dict(v=b-(0 if curto else 1),fora=8))
        P('fim',PASSO,(27,14,0),(-12,0,0),D=dict(m=(-.22,-.50,.80),a=(104+fundo,6,0),d=corre,fora=8),E=dict(v=b-(0 if curto else 1),fora=8));return K,[[0,'parado'],[.42,'prep'],[.58,'prep'],[.72,'golpe'],[.80,'fim'],[1.08,'fim'],[1.55,'parado'],[1.85,'parado']]
    if j=='estoca2':
        P('prep',ATRAS,(2,-30,0),(0,6,0),D=dict(m=(-1.05,-.48,-.12),a=(84,8,0),fora=24),E=dict(v=11,fora=12))
        P('golpe',PASSO,(16,-6,0),(-6,0,0),D=dict(m=(-.66,-.40,.62),a=(88,5,0),d=3,fora=12),E=dict(v=6,fora=10))
        return K,[[0,'parado'],[.38,'prep'],[.50,'prep'],[.62,'golpe'],[.86,'golpe'],[1.05,'prep'],[1.45,'parado'],[1.7,'parado']]
    if j=='estoca':
        l2=lE if t!='montado' else dict(E=dict(m=(.5,-.55,.6)))
        P('prep',ATRAS,(0,-26,0),(0,6,0),D=dict(m=(-1.2,-.26,-.16),a=(82,4,0),fora=30),**l2,**xE);P('golpe',PASSO,(14,16,0),(-6,0,0),D=dict(m=(-.72,-.24,.92),a=(88,2,0),d=2),**l2,**xE)
        if t=='montado':K={k:montado(v) for k,v in K.items()}
        return K,[[0,'parado'],[.38,'prep'],[.50,'prep'],[.62,'golpe'],[.88,'golpe'],[1.40,'parado'],[1.7,'parado']]
    if j=='punho':
        P('prep',ATRAS,(0,-30,0),(0,6,0),D=dict(m=(-1.2,-.28,-.20),fora=34),E=dict(m=(.75,-.30,.62)));P('golpe',PASSO,(14,28,0),(-4,0,0),D=dict(m=(-.30,-.10,1.0)),E=dict(m=(1.15,-.35,.10),fora=30));P('golpe2',PASSO,(18,-28,0),(-4,0,0),D=dict(m=(-1.15,-.35,.10),fora=30),E=dict(m=(.30,-.10,1.0)))
        return K,[[0,'parado'],[.30,'prep'],[.40,'prep'],[.52,'golpe'],[.70,'golpe'],[.88,'golpe2'],[1.10,'golpe2'],[1.5,'parado'],[1.75,'parado']]
    if j=='duas':
        P('prep',ATRAS,(-6,-20,0),(0,6,0),D=dict(m=(-1.25,.60,.02),a=(-46,0,10),fora=26),E=dict(m=(1.2,.10,.42),a=(-20,0,-10),fora=26));P('golpe',PASSO,(14,22,0),(-4,0,0),D=dict(m=(-.45,-.32,.86),a=(94,10,0)),E=dict(m=(1.25,.60,.02),a=(-46,0,-10),fora=26));P('golpe2',PASSO,(18,-20,0),(-4,0,0),D=dict(m=(-1.15,-.62,.42),a=(100,0,0)),E=dict(m=(.45,-.32,.86),a=(94,-10,0)))
        return K,[[0,'parado'],[.36,'prep'],[.46,'prep'],[.60,'golpe'],[.72,'golpe'],[.90,'golpe2'],[1.12,'golpe2'],[1.55,'parado'],[1.8,'parado']]
    if j in('joga','jogaE','joga2'):
        def jo(l):
            s=-1 if l=='D' else 1;ou='E' if l=='D' else 'D';n=D if l=='D' else E;lan='lanca' in n;gi=(0,0,0) if n in('bombag','frasco','dinamite') else ((74,0,0) if lan else (-60,0,0));gf=(0,0,0) if n in('bombag','frasco','dinamite') else ((86,0,0) if lan else (60,0,0))
            on=o.get(ou);A2=dict(m=(-s*1.15,-.45,.5)) if not on else dict(m=(-s*1.3,-.44,.5),a=(0 if on not in GUARDA else 90,0,0),fora=18);bs=ATRAS if l=='D' else espelha(ATRAS);bp=PASSO if l=='D' else PASSOD
            P('prep'+l,bs,(-8,s*28,0),(0,0,0),**{l:dict(m=(s*1.15,.62,-.20),a=gi,fora=28),ou:A2 if on else dict(m=(-s*.7,.0,.85))});P('golpe'+l,bp,(16,-s*22,0),(-4,0,0),**{l:dict(m=(s*.62,.16,.95),a=gf),ou:A2})
        if j!='jogaE':jo('D')
        if j!='joga':jo('E')
        if j=='joga2':return K,[[0,'parado'],[.32,'prepD'],[.42,'prepD'],[.54,'golpeD'],[.66,'golpeD'],[.92,'prepE'],[1.0,'prepE'],[1.12,'golpeE'],[1.3,'golpeE'],[1.7,'parado'],[2.0,'parado']]
        l='E' if j=='jogaE' else 'D';return K,[[0,'parado'],[.40,'prep'+l],[.54,'prep'+l],[.68,'golpe'+l],[.95,'golpe'+l],[1.45,'parado'],[1.9,'parado']]
    if j=='arco':
        l='E' if 'arco' in E else 'D';giro_=-52;alt=-.04
        mb=(.10,alt,1.0+.28*c.S/c.A);xb=mb[0];fz=mb[2];nz=lambda dr:dict(m=(xb-.16,alt+.01,fz-(4.5+dr)/c.A),a=(90,0,0),d=3,solto=1,fora=52)
        arcoE=dict(m=mb,a=(0,0,0),solto=1,fora=6);M=montado if t=='montado' else (lambda q:q);ST={'pernaD':(14,-34,-5),'canelaD':(8,0,0),'pernaE':(-14,-10,5),'canelaE':(8,0,0)}
        for n,dr in(('mira',0),('puxa',10.5),('solta',12.5)):
            q=pose(c,ST,(-c.cv*.7,giro_,0),(0,6,0),D=nz(dr),E=dict(arcoE,a=(0,0,0)) if l=='E' else None);K[n]=M(q)
        for n in K:K[n]['corda']=0
        K['puxa']['corda']=1;return K,[[0,'parado'],[.40,'mira'],[.50,'mira'],[.92,'puxa'],[1.10,'puxa'],[1.15,'solta'],[1.42,'solta'],[1.85,'parado'],[2.15,'parado']]
    if j=='tiro':
        ST={'pernaD':(14,-28,-5),'canelaD':(8,0,0),'pernaE':(-16,-6,5),'canelaE':(10,0,0)};mo=D=='mosquete';v=5 if mo else 6;alt=-.16 if mo else -.36;zz=.66 if mo else .56
        P('mira',ST,(4,-34,0),(-2,4,0),D=dict(m=(-.40,alt,zz),a=(90,2,0),fora=34,solto=1),E=dict(v=v,fora=10) if not E or E=='bomba' and 0 else dict(m=(1.25,-.45,.5),a=(0,0,0)));P('recuo',ST,(-6,-40,0),(-2,4,0),D=dict(m=(-.46,alt+.06,zz-.2),a=(76,2,0),fora=34,solto=1),E=dict(v=v,fora=10) if not E else dict(m=(1.25,-.45,.5),a=(0,0,0)))
        return K,[[0,'parado'],[.42,'mira'],[.80,'mira'],[.86,'recuo'],[1.0,'recuo'],[1.2,'mira'],[1.4,'mira'],[1.8,'parado'],[2.05,'parado']]
    if j=='estilingue':
        ST={'pernaD':(-14,8,-5),'canelaD':(8,0,0),'pernaE':(14,30,5),'canelaE':(8,0,0)}
        for n,z in(('mira',.72),('puxa',.10),('solta',.40)):P(n,ST,(0,38,0),(0,-4,0),D=dict(m=(.0,.02,1.15),a=(0,0,0),solto=1,fora=6),E=dict(m=(.12,.22,z),a=(0,0,0),solto=1,fora=50))
        return K,[[0,'parado'],[.38,'mira'],[.46,'mira'],[.85,'puxa'],[1.0,'puxa'],[1.05,'solta'],[1.3,'solta'],[1.7,'parado'],[2.0,'parado']]
    # magia: recolhe a mão carregada e lança para a frente; o cajado sobe e inclina
    if D and ('cajado' in D or D in('frascao','cetro_rei')):dp,dg=dict(m=(-1.2,-.30,.40),a=(-14,0,4),d=2,fora=20),dict(m=(-1.0,-.02,.74),a=(20,0,0),d=0,fora=16)
    else:dp,dg=dict(m=(-.95,-.12,.10),a=(0,0,0),fora=30),dict(m=(-.62,.02,.96),a=(0,0,0))
    if not E and D:P('prep',ATRAS,(-4,-8,0),(0,0,0),D=dp,E=dict(m=(.7,-.35,.5)));P('golpe',FIRME,(4,4,0),(-10,0,0),D=dict(m=(-.72,.40,.62),a=(8,0,0),fora=18),E=dict(m=(.85,.45,.55),fora=22))
    else:P('prep',ATRAS,(-4,20,0),(0,0,0),D=dp,E=dict(m=(1.05,-.10,.06),a=(0,0,0),fora=34));P('golpe',PASSOD if 0 else PASSO,(12,-20,0),(-4,0,0),D=dg,E=dict(m=(.50,.02,1.0),a=(0,0,0)))
    if t=='montado':K={k:montado(v) for k,v in K.items()}
    return K,[[0,'parado'],[.42,'prep'],[.62,'prep'],[.76,'golpe'],[1.12,'golpe'],[1.6,'parado'],[1.9,'parado']]
VOA={'arco':('D',1.12,0),'joga':('D',.66,1),'jogaE':('E',.66,1),'joga2':('D',.52,1),'estilingue':('E',1.03,0),'magia':('E',.78,0)}
ORBE={'raio_v','raio_g','fogo_mao','fogo_maoz','luz_folha','runas_mao','estrela_mao','cristais'}
def voa(o):   # o que sai da mão no golpe: [peça, segundo, volta em, velocidade (m/s), sobe, gira]
    j=jeito(o);D,E=o.get('D') or '',o.get('E') or ''
    if j=='joga2':return [['armaD',.53,1.75,9,1.2,14],['armaE',1.11,1.75,9,1.2,14]]
    if j=='magia':return ([['armaE',.76,1.55,9,0,0]] if E in ORBE else [])+([['armaD',.76,1.55,9,0,0]] if D in ORBE else [])
    if j=='tiro':return []
    if j not in VOA:return []
    l,s,arco=VOA[j];n=o.get(l) or 'pedra';return [['arma'+l,s,1.62 if j!='arco' else 1.75,16 if j in('arco','estilingue') else 8,.0 if not arco else(.6 if 'lanca' in n else 2.2),0 if n in('flecha','lanca_t','pedra') else 9]]
def alinha(de,para):   # giro que leva a direção "de" até "para"
    a=np.array(de,float);b=np.array(para,float);a/=np.linalg.norm(a);b/=np.linalg.norm(b);v=np.cross(a,b);s=np.linalg.norm(v);co=a@b
    if s<1e-8:return np.eye(3) if co>0 else np.diag((1.,-1,-1))
    K=np.array(((0,-v[2],v[1]),(v[2],0,-v[0]),(-v[1],v[0],0)));return np.eye(3)+K+K@K*((1-co)/s**2)
def tira_vox(g,m):
    I=np.indices(g.f.shape);X,Y,Z=[I[i]+.5-g.o[i] for i in range(3)];g.f&=~m(X,Y,Z);g.leve=None
def prepara(P,o):   # solta a corda do arco, a pedra do estilingue e o clarão das armas de fogo em peças próprias
    D,E=o.get('D') or '',o.get('E') or '';o['cordas']=[]
    for l,n in(('D',D),('E',E)):
        if n in('arco','arco_e','arco_o'):
            g=P['arma'+l][0];zs=-5 if n=='arco' else -4;L=(13,16,14)[('arco','arco_e','arco_o').index(n)]
            tira_vox(g,lambda X,Y,Z:(abs(X-.5)<.4)&(abs(Z-zs-.5)<.4)&(abs(Y)<L))
            for i,s in enumerate((1,-1)):
                h=G(8,60,8,30);h.caixa((0,-L if s>0 else 0,0),(1,0 if s>0 else L,1),'#efe8d8',var=0);pv=(0,s*L,zs);P[f'corda{i}']=(h,pv,'arma'+l);o['cordas'].append((f'corda{i}',np.array(pv,float),np.array((0,-s*L,0.)),np.array((0,0,zs+0.)),l))
    if D=='estilingue':
        g=P['armaD'][0];tira_vox(g,lambda X,Y,Z:(Z>2)|(Z>1)&(Y<13.4)&(Y>12)&(abs(X)<5))
        for i,s in enumerate((-1,1)):h=G(8,40,8,20);h.caixa((0,-6,0),(1,0,1),'#c8302a',var=0);pv=(s*4.,13.,-1.);P[f'corda{i}']=(h,pv,'armaD');o['cordas'].append((f'corda{i}',np.array(pv),np.array((0,-6.,0)),np.array((s*3.,7.,-3.)),'D'))
        h=G(16,16,16,8);h.caixa((-2,-1.5,-2),(2,1.5,1),'#7a4a28');h.elip((0,0,1),(2,2,2),'#a8abb2');b=P['anteE'][0];P['armaE']=(h,(0,lim(b,1)[0]+1.5,lim(b,2)[1]-1),'anteE')
    if o['tipo']=='tiro':
        y=lim(P['armaD'][0],1)[1];h=G(30,40,30,8);r=1 if D=='mosquete' else 1.6
        for a in range(8):x,z=np.cos(a*np.pi/4)*r,np.sin(a*np.pi/4)*r;[h.caixa((x*k*1.6-.8,k*1.4*r,z*k*1.6-.8),(x*k*1.6+.8,k*1.4*r+2*r,z*k*1.6+.8),('#fff6c8','#ffd23c','#ff9a28')[k],LUZ,var=0) for k in range(3)]
        h.caixa((-1.5*r,0,-1.5*r),(1.5*r,7*r,1.5*r),'#fff6c8',LUZ,var=0);P['clarao']=(h,(0,y,0),'armaD')
def cordas(P,o,q):   # estica a corda até a mão (ou deixa reta)
    if not o.get('cordas'):return q
    from leve import poses
    usa=q.pop('corda',None);_,T=poses(P,q)
    for n,pv,v0,rep,l in o['cordas']:
        R,t=T['arma'+l];alvo=rep
        if usa is not None:Ro,to=T['arma'+('E' if l=='D' else 'D')];alvo=R.T@(to+(Ro@np.array((0,-3.5,0)) if 'arco' in o.get(l,'') else 0)-t)
        v=alvo-pv;q[n]=dict(R=alinha(v0,v),s=float(np.linalg.norm(v)/np.linalg.norm(v0)))
    return q
def tudo(P,o):   # todas as poses de uma pessoa: ({pose: giros}, dados da animação)
    c=Corpo(P,o);K,rit=golpes(c,o);A=o.get('asas') and ASAS;r={}
    for ps in('parado','anda'):
        r[ps]=descansa(c,o,ps);A and r[ps].update(A[ps])
        if o['tipo']=='punho':r[ps].update(o.get('q',{}).get(ps,{}))
    for k,q in K.items():A and q.update(A['parado' if k[:4] in('prep','mira') else 'golpe']);r[k]=q
    if 'mantoFD' in P:   # os panos do manto abrem com a perna do mesmo lado
        for q in r.values():
            tr=q['tronco'][0]
            for l in 'DE':a=q.get('perna'+l,(0,))[0];q['mantoF'+l]=(min(0,a*(.62 if a<0 else .2)-tr) if a<0 else a*.2-tr,0,0);q['mantoT'+l]=(a*(.95 if a>0 else .2)-tr,0,0)
    for k in r:r[k].update(o.get('sobe_escudo',{}));cordas(P,o,r[k]);escudo(P,o,r[k])
    ex=dict(ritmo=rit,voa=voa(o));ex.update(luz=[['clarao',.80,.93]] if 'clarao' in P else []);return r,ex
def escudo(P,o,q):   # preso do lado de fora do antebraço, virado para o lado, com o braço solto
    if 'escudo' not in (o.get('E') or ''):return
    from leve import poses
    T=poses(P,q)[1];A,u=T['anteE'];g=P['anteE'][0];b=P['armaE'][0];R=T['tronco'][0]@giro(0,LADO,0);V=(np.argwhere(g.f)+.5-g.o)@A.T+u;V=V@R
    if not hasattr(b,'lim_'):b.lim_=(lim(b,2)[0],*lim(b,1))
    z0,y0,y1=b.lim_;c=(V.min(0)+V.max(0))/2;t=R@(c[0],c[1]-(y0+y1)/2,V[:,2].max()-.3-z0);q['armaE']=dict(R=R,m=1,d=A.T@(t-u)-np.array(P['armaE'][1],float))
LADO=78   # para onde o escudo olha: 0 é a frente, 90 é o lado
def voo(deita,abre,recua=8):   # asas na horizontal: deita = 90 é a asa toda deitada, abre = ponta acima do corpo, recua = ponta para trás
    q={}
    for s,l in((-1,'D'),(1,'E')):q['asa'+l]=(0,0,s*abre);q['pluma'+l]=dict(R=giro(deita,0,0)@giro(0,0,-s*recua))
    return q
def solta_asas(P):   # "asaD" e "asaE" viram juntas sem desenho, que o jogo bate; o desenho passa para "plumaD" e "plumaE", que o deitam
    for l in 'DE':
        if 'asa'+l in P and 'pluma'+l not in P:g,p,pai=P['asa'+l];P['asa'+l]=(G(4,4,4,2),p,pai);P['pluma'+l]=(g,(0,0,0),'asa'+l)
ASAS=dict(parado=voo(52,16),anda=voo(58,14),golpe=voo(44,26))
