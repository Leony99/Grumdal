# Heróis dos Orcs
from herois import *
TEMP=luz2('#5ce0b0','#e8fff4')
def sabre():   # lâmina reta e larga, de ponta cortada em diagonal; o meio do cabo (y=0) fica na mão
    g=G(50,120,20,20);f=pix(T('ferro'))
    dentro=lambda X,Y:(X>-3)&(X<np.where(Y>35,5,4))&(Y<51-np.clip(4-X,0,9)*1.3)
    g.livre((-5,7,-1),(8,53,1),lambda X,Y,Z:dentro(X,Y),f,METAL,var=.03);g.livre((-5,7,-1),(8,53,1),lambda X,Y,Z:X>np.where(Y>35,3,2),'#eef4f8',METAL,'pinta',var=.03);g.livre((-5,45,-1),(8,53,1),lambda X,Y,Z:Y>49-np.clip(4-X,0,9)*1.3,'#eef4f8',METAL,'pinta',var=.03)
    g.caixa((-1,11,-1),(1,38,1),'#b02a20',0,'pinta',var=.04)
    ouro(g,(-5,5,-2),(6,7,2));g.caixa((-1,-5,-1),(1,5,1),lambda X,Y,Z:np.where((np.floor(Y/2)%2<1)[...,None],H('#b02a20'),H('#5a2018')),var=.04);ouro(g,(-2,-7,-2),(2,-5,2));return golpes.vira(g,-1)
@heroi
def duelista():   # magro e curvado, duas lâminas compridas, rabo de cavalo ao vento
    def rosto(h):
        f=fio('preto');h.caixa((-3,8,-6),(3,10,3),f,var=0);mat(h,(-2,10,-7),(2,13,-3),'vermelho',1,0);pr=None
        for t in np.linspace(0,1,20):p=(1.5*np.sin(t*5),13+3*np.sin(t*3.1)-16*t*t,-6-13*t);pr and h.cap(pr,p,2.6*(1-t*.7),2.6*(1-t*.75),f,var=0);pr=p
        mat(h,(-6,-2,-6),(6,2.9,7.4),'vermelho',1,0);h.caixa((-5,2.9,6),(5,3.5,7.4),'#7a1a16',var=.05)
    def lenco(P,o,F):   # ponta do lenço que voa
        g=G(40,50,60,34);f=pix(T('vermelho'))
        for k,(x0,L) in enumerate(((-3,24),(2,17))):g.livre((x0-2,-L,-34),(x0+3,2,2),lambda X,Y,Z:(abs(X-x0-.5+np.sin(Z*.3))<1.8)&(abs(Y+1+(-Z)*.42-np.sin(Z*.45+k)*1.2)<1)&(-Z<L),f,var=.03)
        P['lenco']=(g,(0,F['q']+F['h'],-F['d']),'tronco')
    F=dict(w=6,d=4,q=19,h=15,b=3,la=11,lf=10,lm=4,t=8,p=3,cz=5,cv=16)
    o=A(f=F,pele='orc',forte=1,x=tatu('#b02a20'),faixa='couro',cinto=('couro','caveira'),sa=('marinho',8,2),tanga=('azul',12,None),munheca='couro',mo='pele',omE='pelop',ca='marinho',bo='couro',bp=1,D='cimitarra',E='cimitarra',tipo='duas',xp=lenco,semxale=1,c=of(w=5,ch=[('tapa','x',-1)],cic=1,sob=3,nariz=[(3,3,6,2)],queixo=None,presas=None,boca='nada',orelha=(9,.5,3),brinco=1,x=rosto))
    P=pessoa(o);P['armaD']=(sabre(),*P['armaD'][1:]);P['armaE']=(sabre(),*P['armaE'][1:]);placas(P['bracoD'][0],-1,3,'ferro',3,1,None,esp=2)
    fecha('duelista',P,o,1.2,rest=dict(D=dict(m=(-1.5,-.62,.55),a=(42,-26,20),fora=24),E=dict(m=(1.5,-.62,.55),a=(42,26,-20),fora=24)),q=dict(parado=dict(lenco=(8,0,0)),anda=dict(lenco=(-16,0,0)),golpe=dict(lenco=(-10,16,0))))
def cajado_trovao():
    g=G(70,150,40,44);tz=lambda y:1.3*np.sin(y*.16)
    for y in range(-20,36):g.caixa((tz(y)-1,y,-1),(tz(y)+1,y+1,1),T('madeira')[y//3%3+1],var=.05)
    [mat(g,(-2,y,-2),(2,y+1,2),'osso',1,0) for y in(-14,-3,8,20)];caveira(g,0,37,0,2,0,'#8affd8')
    [traco(g,[(s*3,42,0),(s*9,47,-1),(s*12,55,0),(s*8,64,1)],2,.7,OSSO[2]) for s in(-1,1)];[traco(g,[(s*10,49,0),(s*16,52,1)],1.2,.6,OSSO[3]) for s in(-1,1)];g.elip((0,54,0),(4.4,4.4,4.4),TEMP,LUZ,var=0)
    for s in(-1,1):pr=(s*3,54,0);[(g.cap(pr,(s*(3+i*2.2),54+(3 if i%2 else -2.4),0),.7,.6,'#c8fff0',LUZ,var=0),pr:=(s*(3+i*2.2),54+(3 if i%2 else -2.4),0)) for i in range(1,4)]
    [g.caixa((x,30-L,-.5),(x+1,31,.5),c) for x,L,c in((-3,9,'#2b62cf'),(3,11,'#e8e9e8'),(4,7,'#2b62cf'))];return g
def raio(g,a,b,n=5,am=2.4,c='#a8ffe4',s=0):
    a,b=map(np.array,(a,b));d=(b-a).astype(float);p=np.array((-d[1],d[0],0))/(np.hypot(*d[:2])+1e-6);pr=a
    for i in range(1,n+1):q=a+d*i/n+(p*am*(1 if (i+s)%2 else -1) if i<n else 0);g.cap(pr,q,.8,.8,c,LUZ,var=0);pr=q
@heroi
def vidente():   # anciã muito curvada, galhada enorme e o arco de tambores do trovão nas costas
    def coroa(h):
        f=pix(T('osso'));h.caixa((-5,8,-5),(5,13,6),f,var=0);h.caixa((-4,6,5),(4,10,9),f,var=0);h.caixa((-3,4.6,7),(3,6.5,10),f,var=0);[bx(h,s,(1,9,5),(4,12,7.5),'#16120e',var=0) for s in(-1,1)];[bx(h,s,(2,10,6),(3.2,11.2,7.9),TEMP,LUZ,var=0) for s in(-1,1)]
        for s in(-1,1):
            traco(h,[(s*4,12,-1),(s*10,17,-4),(s*14,25,-4),(s*12,34,0)],2,.8,T('casca')[2]);[traco(h,[(s*a,b,c),(s*(a+d),b+e,c+k)],1.3,.6,T('casca')[3]) for a,b,c,d,e,k in((10,17,-4,8,2,4),(13,22,-4,7,4,2),(14,27,-3,6,6,2),(12,20,-4,-4,7,0))]
            for x,y,L,c in((13,20,8,'#2b62cf'),(17,18,6,'#e8e9e8')):h.caixa((s*x-.5,y-L,-2),(s*x+.5,y,-1),c,var=.05);h.caixa((s*x-1,y-L-3,-2),(s*x+1,y-L,-1),OSSO[3]) 
    def tambores(P,o,F):
        g=G(90,80,30,30)
        for a in np.linspace(-1.75,1.75,30):g.cap((np.sin(a)*24,np.cos(a)*24,0),(np.sin(a+.12)*24,np.cos(a+.12)*24,0),1.3,1.3,T('madeira')[2])
        for i,a in enumerate(np.linspace(-1.75,1.75,7)):
            x,y=np.sin(a)*24,np.cos(a)*24;g.livre((x-6,y-6,-2),(x+6,y+6,3),lambda X,Y,Z:np.hypot(X-x,Y-y)<5.2,lambda X,Y,Z:np.where((np.hypot(X-x,Y-y)>4)[...,None],pix(T('azul'))(X,Y,Z),pix(T('osso'))(X,Y,Z)),var=0)
            g.livre((x-3,y-3,2),(x+3,y+3,3.9),lambda X,Y,Z:abs(np.hypot(X-x,Y-y)-2)<.7,'#1f4796',0,'pinta',var=0)
            if i<6:b=a+.29;raio(g,(np.sin(a+.2)*27,np.cos(a+.2)*27,1),(np.sin(a+.4)*27,np.cos(a+.4)*27,1),3,2,s=i)
        P['tambores']=(g,(0,F['q']+F['h']-2,-F['d']-6),'tronco')
    F=dict(w=6,d=4,q=14,h=14,b=3,la=10,lf=9,lm=4,t=5,p=3,cz=5,cv=20)
    o=A(f=F,pele='orcazul',ro='marinho',ro2='azul',manto='pelob',colar=1,cinto=('couro','caveira'),tanga=('azul',8,'X'),mg='azul',an='azul',boca_manga=1,mo='pele',garra=OSSO[2],D='cajado_osso',E='raio_v',tipo='magia',xp=tambores,semxale=1,c=of(w=5,cab=('branco','trancas',13),to='brilho',olho='#c8fff0',queixo=(4,-2,2,2),boca='larga',by=-1,rugas=1,presas=[(3,-1,4,1)],nariz=[(3,2,5,3),(2,1,3,4)],sob=1,orelha=(7,-.3,3),sobc='#c4c6c6',x=coroa))
    P=pessoa(o);P['armaD']=(cajado_trovao(),*P['armaD'][1:]);fecha('vidente',P,o,1.16,q={'*':dict(tambores=(-16,0,0))})
def machado_senhor():
    g=G(90,150,30,50);haste(g,-22,44,'ferro',1,(-16,-4,6));mat(g,(-3,24,-3),(3,46,3),'ferro',1);[lamina_m(g,s,35,20,18) for s in(-1,1)];[g.livre((-20,20,-1),(20,50,1),lambda X,Y,Z:np.hypot(X-s*9,Y-35)<2.6,0,modo='-') for s in(-1,1)];caveira(g,0,33,2,2,0,'#ff5a2a');g.cap((0,46,0),(0,58,0),2.2,.5,OSSO[2]);return golpes.vira(g)
@heroi
def senhor():   # montanha de músculo com um punho de ferro negro descomunal
    def rosto(h):
        pele(h,(-8,-5,1),(8,2,8),PELES['orc'],4);h.caixa((-6,1.9,6),(6,3.2,8.4),'#22120e',var=0);[h.caixa((x,1.6,7),(x+1,2.9,8.8),OSSO[3]) for x in(-3,-1,1,3)]
        for s in(-1,1):traco(h,[(s*5.5,-1,8),(s*7,3,10),(s*7,9,10)],1.9,.6,OSSO[2]);ouro(h,tuple(np.array((min(s*5,s*9),1.5,8))),(max(s*5,s*9),3,12));traco(h,[(s*5,9,-1),(s*12,10,0),(s*16,16,2),(s*14,24,4)],2.6,.8,'#3a3230')
        mat(h,(-7,8,-7),(7,11,6.9),'ferro',1,0);[h.cap((x,11,5-abs(x)*.5),(x*1.2,16+(x==0)*4,5-abs(x)*.5),1.5,.5,T('ferro')[3],METAL) for x in(-5,0,5)];joia(h,0,9,7,2)
        f=fio('preto');h.caixa((-3,11,-7),(3,13,3),f,var=0);[h.caixa((-3+i*.3,2-i*4,-10-i*.6),(3-i*.3,12-i*4,-7-i*.5),f,var=0) for i in range(5)]
    def peito(g,F,Y):
        z=F['d']+1;[g.livre((-F['w']-2,0,-z-1),(F['w']+2,60,z+1),lambda X,Y_,Z:(abs(Y_-Y(9)-s*X*.55)<1.7)&(abs(Z)>z-1.2),pix(T('couro')),var=0) for s in(-1,1)];caveira(g,0,int(Y(9)),z-1,2,0)
    F=dict(w=11,d=7,q=16,h=20,b=5,la=12,lf=10,lm=6,t=6,p=5,cz=7,cv=8)
    o=A(f=F,pele='orc',forte=1,x=peito,cinto=('couro','caveira'),sa=('pelop',6,1),tanga=('azul',11,'Y'),tw=4,munheca='ferro',ca='calca',bo='aco',bp=1,gola='pelop',D='machado_d',tipo='haste',golpe='corte',semxale=1,c=of(w=6,h=9,sob=4,queixo=None,boca='nada',nariz=[(4,3,5,1),(2,4,6,2)],presas=None,orelha=(5,.3,4),cic=1,x=rosto))
    P=pessoa(o);P['armaD']=(machado_senhor(),*P['armaD'][1:]);capona(P,F,'azul',larg=5,rasga=9,pelo='pelop')
    placas(P['bracoD'][0],-1,5,'couro',2,1,None,friso='ferro');caveira(P['bracoD'][0],0,6,0,2,1);placas(P['bracoE'][0],1,5,'ferro',3,2,'#ff6a2a',LUZ,friso='aco',esp=3)
    b=G(70,80,70,56);mat(b,(-8,-14,-8),(8,0,8),'ferro',1);[mat(b,(-9,y,-9),(9,y+2,9),'aco',1,0) for y in(-14,-2)];mat(b,(-9,-27,-9),(9,-15,10),'ferro',3);[(mat(b,(x,-29,6),(x+4,-17,13),'ferro',x+9),b.cap((x+2,-23,13),(x+2,-23,18),1.7,.5,ACOC,METAL)) for x in(-9,-4,1,6)];mat(b,(-12,-24,-3),(-8,-17,6),'ferro',5)
    for x,y0,y1 in((-4,-12,-4),(0,-13,-3),(4,-12,-4)):b.caixa((x-.5,y0,7),(x+.5,y1,8.6),'#ff7a2a',LUZ,var=0)
    P['anteE']=(b,*P['anteE'][1:]);fecha('senhor',P,o,1.18,rest=dict(D=dict(m=(-1.3,-.44,.52),a=(0,58,0),fora=20),E=dict(m=(1.25,-.95,.25),fora=18)))
if __name__=='__main__':roda_()
