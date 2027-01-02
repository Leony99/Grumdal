# Peças que os heróis das raças usam: capas que abrem, ombreiras em camadas, auréolas, cristais e o fecho (poses e gravação)
import sys
from r_minos import *
import golpes
PFX=''   # 'zz_' nos testes
def luz2(a,b,k=2):return lambda X,Y,Z:mist(a,b,np.round(acaso(X,Y,Z)*k)/k)
AZL=luz2('#58c0f4','#e8fbff');VEL=luz2('#38d060','#d0ffc0');SOLL=luz2('#ffc23a','#fff4b8');GEL=luz2('#8edcf0','#f0ffff')
def joia(g,x,y,z,r,c=RUB,t=CRISTAL,e=1):
    for i in range(-r,r+1):w=max(1,round((r+1-abs(i))*.5));g.caixa((x-w,y+i,z),(x+w,y+i+1,z+e),c,t,var=0)
def placas(a,s,b,n='aco',k=3,larg=2,c=RUB,t=CRISTAL,friso=None,esp=0,ce=OSSO[2],alt=0):   # ombreira em camadas com friso
    fr=(lambda p,q:mat(a,p,q,friso,0,0)) if friso else (lambda p,q:ouro(a,p,q))
    for j in range(k):
        x=s*(1+j);mat(a,(x-b-larg,1-j*3+alt,-b-2),(x+b+larg,4-j*3+alt,b+2),n,j,0);fr((x-b-larg,1-j*3+alt,b+1),(x+b+larg,2-j*3+alt,b+3));fr((x-b-larg,1-j*3+alt,-b-3),(x+b+larg,2-j*3+alt,-b-1));X=sorted((x+s*(b+larg),x+s*(b+larg+1)));fr((X[0],1-j*3+alt,-b-2),(X[1],2-j*3+alt,b+2))
    mat(a,(s-b-larg+1,4+alt,-b-1),(s+b+larg-1,5+alt,b+1),n,7,0)
    for i in range(esp):traco(a,[(s*(b-2+i*4),3+alt,-1),(s*(b+1+i*5),8-i*2+alt,-2),(s*(b+1+i*6),14-i*4+alt,-1)],2.1,.6,ce)
    c and joia(a,s*2,2+alt,b+3,2,c,t)
def capona(P,F,n='azul',L=None,larg=5,rasga=0,barra=1,z0=0,nome='capona',pelo=None,y0=0,fundo=6,w0=None):   # capa que abre para baixo, com dobras
    h=F['q']+F['h'];L=L or h-3;g=G(100,int(L+24),50,int(L+12));w=(w0 or F['w']+1);f=pix(T(n));u=lambda Y:np.clip(-Y/L,0,1);meia=lambda Y:w+larg*u(Y);zc=lambda X,Y:-1-fundo*u(Y)**.8+np.sin(X*.75)*1.1*u(Y)+.05*abs(X)
    fim=(lambda X:-L+acaso(np.floor(X/2),3)*rasga) if rasga else (lambda X:-L+0*X)
    g.livre((-48,-L-1,-24),(48,2,8),lambda X,Y,Z:(abs(X)<meia(Y))&(abs(Z-zc(X,Y))<1.15)&(Y>fim(X)),lambda X,Y,Z:f(X,np.floor(Y/2),Z)*(.84+.2*np.cos(X*.75))[...,None],var=.02)
    if barra and not rasga:g.livre((-48,-L-1,-24),(48,2,8),lambda X,Y,Z:(Y<-L+2)|(abs(X)>meia(Y)-1.3),OURO,METAL,'pinta',var=.03)
    if pelo:franja(g,(-w-2,-3,-3),(w+2,3,2),pelo,3,2)
    P[nome]=(g,(0,h-1+y0,-F['d']-1+z0),'tronco');return g
def aureola(P,y,z,r,c=SOLL,raios=0,cr=OUROC,abre=-2,aro=OURO,L=7,nome='nimbo',t=METAL,pai='tronco'):   # aro com miolo aceso; raios de metal
    g=G(int(2*r+50),int(2*r+50),16,int(r+25))
    g.livre((-r-2,-r-2,-1),(r+2,r+2,1),lambda X,Y,Z:(np.hypot(X,Y)<r+1)&(np.hypot(X,Y)>r-1)&(Y>abre*r),aro,t,var=.03);g.livre((-r-2,-r-2,-.9),(r+2,r+2,1.1),lambda X,Y,Z:(np.hypot(X,Y)<r-1)&(np.hypot(X,Y)>r-2.4)&(Y>abre*r),c,LUZ,var=0)
    for a in np.arange(raios)*2*pi/max(1,raios):
        x,y_=np.sin(a),np.cos(a)
        if y_*r<abre*r:continue
        l=L if round(a/(2*pi/raios))%2==0 else L*.55;g.cap((x*(r+1),y_*(r+1),0),(x*(r+l),y_*(r+l),0),1.7,.5,cr,t)
    P[nome]=(g,(0,y,z),pai);return g
def cristal(g,a,b,r,c=GEL,t=CRISTAL):traco(g,[a,tuple((np.array(a)*.5+np.array(b)*.5)),b],r,r*.3,c,t,var=0)
def solto(P,nome,p,f,pai='tronco'):g=G(40,50,40,24);f(g);P[nome]=(g,p,pai)   # peça que flutua perto do corpo
def leao3(g,x,y,z,k=1):   # cabeça de leão em relevo
    for a in np.arange(0,2*pi,pi/6):g.cap((x,y,z-1),(x+np.sin(a)*5.4*k,y+np.cos(a)*5.4*k,z-1),1.7,1.1,OUROE,METAL,var=.1)
    g.caixa((x-3,y-3,z-1),(x+3,y+3.5,z+2),OURO,METAL);g.caixa((x-2,y-3,z+2),(x+2,y,z+4),OUROC,METAL);g.caixa((x-1,y-.9,z+3),(x+1,y+.2,z+5),OUROE,METAL)
    for s in(-1,1):X=sorted((x+s*1,x+s*2.9));g.caixa((X[0],y+.6,z+1),(X[1],y+1.7,z+2.6),'#67ccff',LUZ,var=0);X=sorted((x+s*2,x+s*4));g.caixa((X[0],y+3,z-1),(X[1],y+5,z+1),OURO,METAL)
def fecha(nome,P,o,e=1.15,rest=None,base=(0,0,0),q=None,so=None):
    """rest: dict(D=…,E=…,tr=…) muda a mão em parado e anda; q: {pose:{peça:giro}} por cima de tudo"""
    K,ex=golpes.tudo(P,o)
    if rest:
        co=golpes.Corpo(P,o)
        for k in('parado','anda'):
            ba={n:v for n,v in K[k].items() if n[:5] in('perna','canel','manto')};r={l:rest[l] for l in 'DE' if l in rest};K[k]=golpes.pose(co,ba,rest.get('tr',(0,0,0)) if k=='parado' else rest.get('tra',(6,-3,0)),(0,6,0),**r)
    for k,v in K.items():
        for n in P:
            if n[:6]=='capona':v[n]=((16,0,0) if k=='anda' else (9,0,0) if k in('golpe','fim') else (-v['tronco'][0]*.8+(3 if k=='parado' else 0),0,0))
        for a in((q or {}).get('*'),(q or {}).get(k)):a and v.update(a)
    E=E2*e;salva(nome,{k:[(P,v,E,tuple(np.array(base)*E))] for k,v in K.items()},ex)
HEROIS={}
def salva(nome,C,ex):   # nos testes, grava com o prefixo zz_ e nunca por cima do modelo do jogo
    import herois;grava(herois.PFX+nome,C,extra=ex)
def heroi(f):HEROIS[f.__name__]=f;return f
def roda_():   # python h_raca.py [zz] [heróis…]
    import herois;a=sys.argv[1:]
    if a and a[0]=='zz':herois.PFX='zz_';a=a[1:]
    for n in a or list(herois.HEROIS):herois.HEROIS[n]()
