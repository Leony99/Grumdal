# Heróis dos Goblins
from herois import *
BRASA=luz2('#ff6a10','#ffe070');L_=lambda n:pix(T(n))
def moedas(g,x,z,y,r,h,s=0):g.livre((x-r,y,z-r),(x+r,y+h+1,z+r),lambda X,Y,Z:(Y-y)<h*(1-np.hypot(X-x,Z-z)/r)*(.7+.6*acaso(X,Z,s)),pix((OUROE,OURO,OURO,OUROC)),METAL,var=0)
@heroi
def barao():   # gordo e coberto de ouro, num baú-trono que anda com patas de ferro
    g=G(100,110,90,8);P={}
    mat(g,(-15,17,-12),(15,30,13),'madeira',1,0);[mat(g,(x,16,-13),(x+3,31,14),'latao',1,0) for x in(-16,-1.5,13)];[ouro(g,(-16,y,-13),(16,y+1.4,14)) for y in(16,29)];mat(g,(-3,20,13),(3,27,15.6),'ouro',1,0);g.caixa((-1,22,15),(1,25,16.4),'#16120e',var=0);moedas(g,0,1,29,18,7,1);[g.caixa((x,31,z),(x+2,33,z+2),c,CRISTAL,var=0) for x,z,c in((-11,9,RUB),(10,8,'#4fc8f0'),(-12,-4,ESM),(8,11,ESM))]
    # encosto: tampa do baú em pé, acolchoada
    g.livre((-15,30,-15),(15,62,-9),lambda X,Y,Z:(Y<50)|(np.hypot(X,Y-50)<14.6),L_('madeira'),var=.03);g.livre((-15,30,-15),(15,65,-8),lambda X,Y,Z:((Y<50)|(np.hypot(X,Y-50)<15))&~((Y<50)&(abs(X)<12.4)|(np.hypot(X,Y-50)<12.4)),OURO,METAL,var=.03);g.livre((-12,31,-10),(12,62,-7.6),lambda X,Y,Z:((Y<50)|(np.hypot(X,Y-50)<11.6)),lambda X,Y,Z:L_('azul')(X,Y,Z)*np.where((((X+Y)%8<1)|((X-Y)%8<1))[...,None],.72,1),var=0);joia(g,0,64,-10,2,RUB)
    [(disco(g,30,46,2.4,'cobre',s*17,-9),disco(g,45,48,3.2,'latao',s*17,-9),chama(g,(s*17,48,-9),1.8,5)) for s in(-1,1)];P['tronco']=(g,(0,22,0),None)
    for i,(x,z) in enumerate(((-1,9),(1,9),(-1,-8),(1,-8))):
        k=G(60,60,50,30);tr=1 if z>0 else -1;k.elip((0,0,0),(3.8,3.8,3.8),L_('latao'),METAL,var=0);k.cap((0,0,0),(x*11,7,tr*3),2.2,1.9,L_('ferro'),METAL);k.elip((x*11,7,tr*3),(3.2,3.2,3.2),L_('cobre'),METAL,var=0);k.cap((x*11,7,tr*3),(x*15,-15,tr*6),2.3,1.2,L_('ferro'),METAL);k.caixa((x*15-3,-18,tr*6-3),(x*15+3,-15,tr*6+4),T('latao')[2],METAL,var=.05);P[f'pata{i}']=(k,(x*14,18,z),None)
    def cartola(h):
        mat(h,(-10,8,-9),(10,10,9),'preto',1,0);mat(h,(-6,10,-6),(6,24,6),'preto',2,0);mat(h,(-7.5,22,-7.5),(7.5,26,7.5),'preto',3,0);h.caixa((-6.4,10,-6.4),(6.4,14,6.4),pix(T('azul')),var=0);ouro(h,(-2.4,9.6,6),(2.4,14.6,7.6));h.caixa((-1,11,7),(1,13,8.4),RUB,CRISTAL);h.cap((5,12,-2),(10,23,-6),1.6,.5,'#f4ecd8');pele(h,(-7,-3,-4),(7,2,6),PELES['goblin'],3)
    F=dict(w=8,d=6,q=8,h=12,b=3,la=8,lf=7,lm=4,t=3,p=3,cz=1)
    o=A(f=F,pele='goblin',tr='carmim',co='roxo',barriga=4,gola='pelob',cinto=('couro','rubi'),mg='roxo',an='roxo',mo='pele',ca='preto',bo='couro',D='bengala',E='saco',tipo='magia',golpe='magia',semxale=1,x=lambda g,F,Y:[g.caixa((i,Y(11)-2+abs(i)//2,F['d']+1+(abs(i)<5)*1),(i+1,Y(11)+abs(i)//2,F['d']+3+(abs(i)<5)*1),OUROC if i%2 else OURO,METAL) for i in range(-6,7)],c=gf(w=6,h=9,cab=('preto','franja'),barba=('preto','bigode'),ch=[('monoculo',)],nariz=[(3,2,5,3),(3,1,4,6)],orelha=(11,.3,6),boca='riso',by=-1,sob=3,x=cartola))
    R=pessoa(o);c=G(50,120,50,40);haste(c,-15,22,'preto',1);ouro(c,(-2,-17,-2),(2,-14,2));ouro(c,(-3,20,-3),(3,23,3));c.elip((0,29,0),(6,6,6),OUROC,METAL);joia(c,0,29,5,2,RUB);[c.cap((a*5,29,b*5),(a*9,29,b*9),1.3,.5,OURO,METAL) for a,b in((1,0),(-1,0))];c.cap((0,34,0),(0,38,0),1.3,.5,OURO,METAL);R['armaD']=(c,*R['armaD'][1:]);[placas(R['braco'+l][0],s,3,'ouro',2,1,RUB,friso='latao') for s,l in((-1,'D'),(1,'E'))]
    K,ex=golpes.tudo(R,o);E=E2*1.08;S={'pernaD':(-78,0,-16),'pernaE':(-78,0,16),'canelaD':(58,0,0),'canelaE':(58,0,0)};C={}
    B=dict(parado=dict(pata0=(4,0,0),pata1=(-4,0,0),pata2=(-4,0,0),pata3=(4,0,0)),anda=dict(tronco=(0,0,-3),pata0=(-22,0,0),pata1=(20,0,0),pata2=(20,0,0),pata3=(-22,0,0)))
    for k,v in K.items():C[k]=[(P,B.get(k,dict(B['parado'],tronco=(5,0,0))),E,(0,0,0)),(R,dict(v,**S),E,(0,(33-F['q']+1)*E,0))]
    salva('barao',C,ex)
@heroi
def mecha():   # caminhante alto e magricela: pernas de ave, cabine aberta, broca numa mão e serra na outra
    P={};g=G(90,110,90,8)
    g.livre((-13,34,-11),(13,58,13),lambda X,Y,Z:np.hypot(X/12.5,(Z-1)/11.5)<np.sin(np.clip((Y-31)/27,0,1)*2.5)**.4,lambda X,Y,Z:np.where((np.floor((Y-34)/8)%2<1)[...,None],L_('cobre')(X,Y,Z),L_('azul')(X,Y,Z)),METAL,var=.03);g.livre((-9,47,-7),(9,60,11),lambda X,Y,Z:np.hypot(X/8.6,(Z-1)/8)<1,0,modo='-');disco(g,56,58.6,12.6,'latao',0,1,oco=9.6);disco(g,41,43,13,'ferro',0,1)
    [(tubo(g,11,15,3.4,47,'latao',x=s*6),tubo(g,13,15.6,2.5,47,lambda X,Y,Z:np.broadcast_to(H('#fff0b0'),X.shape+(3,)),t=LUZ,x=s*6)) for s in(-1,1)];[g.caixa((x,36,12),(x+1,41,13.9),'#1a1614') for x in range(-5,6,2)];[g.cap((s*6,38,12),(s*5,35,14),1.2,.5,OSSO[3]) for s in(-1,1)]
    for s in(-1,1):tubo(g,-20,-8,4.2,50,'ferro',x=s*8);tubo(g,-22,-19,5.2,50,'latao',x=s*8);[g.cap((s*8,50,-22),(s*8,49,-34),3.4,.6,BRASA,LUZ,var=0)];traco(g,[(s*11,56,-6),(s*11,72,-7),(s*6,78,-7)],1.3,1.1,T('cobre')[2],METAL)
    traco(g,[(-6,78,-7),(6,78,-7)],1.1,1.1,T('cobre')[2],METAL);mat(g,(-7,77,-10),(7,79,2),'azul',1,0);ouro(g,(-7,77,2),(7,78.4,3));g.caixa((10,72,-8),(11,90,-7),ACOE,METAL);[g.caixa((10,82+abs(i)//3,-9-i),(11,90-abs(i)//3,-8-i),pix(T('azul')),var=0) for i in range(11)];mat(g,(-8,29,-7),(8,35,8),'ferro',1);mat(g,(-4,20,7),(4,33,9),'azul',1,0);ouro(g,(-4,20,7),(4,21.4,9.6));P['tronco']=(g,(0,32,0),None)
    for s,l in((-1,'D'),(1,'E')):
        a=G(50,60,50,40);a.elip((0,0,0),(6,6,6),L_('latao'),METAL,var=0);disco(a,-17,-3,2.2,'ferro');[disco(a,y,y+1.6,3.2,'cobre') for y in(-7,-13)];placas(a,s,4,'azul',2,2,None,friso='latao',alt=2)
        b=G(70,90,70,56);b.elip((0,0,0),(4.4,4.4,4.4),L_('cobre'),METAL,var=0);disco(b,-14,-2,4.6,'azul' if s<0 else 'cobre');[disco(b,y,y+2,5.4,'latao') for y in(-15,-4)]
        if s<0:b.livre((-9,-45,-9),(9,-14,9),lambda X,Y,Z:np.hypot(X,Z)<8.4*(1-((-14-Y)/31)**1.1)+1.2*(np.floor(Y+np.arctan2(Z,X)*8/(2*pi))%8<3),lambda X,Y,Z:np.where((np.floor(Y+np.arctan2(Z,X)*8/(2*pi))%8<3)[...,None],H(ACOC),L_('acoesc')(X,Y,Z)),METAL,var=.03)
        else:
            mat(b,(-3,-22,-3),(3,-14,3),'ferro',1);b.livre((-1.2,-42,-14),(1.2,-14,14),lambda X,Y,Z:np.hypot(Y+28,Z)<11+1.9*((np.arctan2(Y+28,Z)*14/(2*pi))%1),lambda X,Y,Z:np.where((np.hypot(Y+28,Z)>9.6)[...,None],H('#e4ecf2'),L_('aco')(X,Y,Z)),METAL,var=.03);b.elip((0,-28,0),(3,3.4,3.4),OUROC,METAL);mat(b,(-3,-20,-9),(3,-15,9),'latao',1,0)
        P['braco'+l]=(a,(s*18,52,1),'tronco');P['ante'+l]=(b,(0,-18,0),'braco'+l)
        c=G(40,60,60,30);c.elip((0,0,0),(4.4,4.4,4.4),L_('latao'),METAL,var=0);c.cap((0,0,0),(0,-14,-7),2.8,2.4,L_('ferro'),METAL);c.cap((2*s,-1,2),(2*s,-12,-3),1.1,1.1,ACOC,METAL);c.elip((0,-14,-7),(3.8,3.8,3.8),L_('cobre'),METAL,var=0)
        k=G(50,50,60,30);k.cap((0,0,0),(0,-15,7),2.5,2.2,L_('ferro'),METAL);mat(k,(-3,-10,1),(3,-3,6),'cobre',1,0);[k.cap((0,-15,6),(x,-17,z),2,1.3,T('latao')[2],METAL) for x,z in((-5,13),(0,15),(5,13),(0,-1))];[k.caixa((x-1,-18,z-1),(x+1,-16,z+2),ACOC,METAL) for x,z in((-5,14),(0,16),(5,14))]
        P['perna'+l]=(c,(s*7,32,0),None);P['canela'+l]=(k,(0,-14,-7),'perna'+l)
    R=pessoa(dict(ZIZI,c=dict(ZIZI['c'],cab=('laranja','espeto',9),orelha=(10,.4,4))));S={'pernaD':(-80,0,-8),'pernaE':(-80,0,8),'bracoD':(-50,0,-4),'bracoE':(-50,0,4),'anteD':(-20,0,0),'anteE':(-20,0,0)};Q,ex=golpes.tudo(P,ROBO);E=E2*.98;salva('mecha',{k:[(P,q,E,(0,0,0)),(R,S,E,(0,45*E,0))] for k,q in Q.items()},ex)
@heroi
def trambolho():   # bola de sucata com boca de fornalha, perninhas curtas e braços que arrastam no chão
    P={};g=G(100,100,100,4);yc=32;R_=21
    f=lambda X,Y,Z:np.where((np.floor((np.arctan2(X,Z)+pi)/(pi/5))%2<1)[...,None]^(Y>yc+5)[...,None],L_('cobre')(X,Y,Z),L_('latao')(X,Y,Z));g.elip((0,yc,0),(R_,R_*.92,R_),f,METAL,var=.05)
    for y in(yc+7,yc-13):r=np.sqrt(max(0,1-((y+1-yc)/(R_*.92))**2))*R_+1;g.livre((-r,y,-r),(r,y+2.4,r),lambda X,Y,Z:np.hypot(X,Z)<r,L_('ferro'),METAL,var=.03)
    zs=lambda X,Y:R_*np.sqrt(np.clip(1-(X/R_)**2-((Y-yc)/(R_*.92))**2,0,1));bo=lambda X,Y,e=0:(np.hypot(X/(13+e),(Y-yc+3)/(7.5+e))<1)
    g.livre((-16,yc-14,2),(16,yc+8,26),lambda X,Y,Z:bo(X,Y,2)&(Z<zs(X,Y)+1.6)&(Z>zs(X,Y)-2),L_('ferro'),METAL,var=.03);g.livre((-16,yc-14,2),(16,yc+8,26),lambda X,Y,Z:bo(X,Y)&(Z>zs(X,Y)-5),0,modo='-');g.livre((-14,yc-12,0),(14,yc+6,26),lambda X,Y,Z:bo(X,Y)&(Z>zs(X,Y)-8)&(Z<zs(X,Y)-4),lambda X,Y,Z:mist('#e03c08','#ffc040',np.clip(1.1-np.hypot(X/13,(Y-yc+3)/7)+acaso(X,Y)*.3,0,1)),LUZ,var=0)
    for x in range(-10,11,5):
        for s in(-1,1):y=yc-3+s*7.3*np.sqrt(max(0,1-(x/13)**2));z=float(zs(np.array(x+0.),np.array(y+0.)));g.cap((x,y,z-.5),(x,y-s*4.2,z-.5),1.9,.6,ACOC,METAL)
    for s,c,r in((-1,'#fff0b0',5),(1,'#ff4a2a',3.6)):x=s*7.5;tubo(g,10,20,r,yc+12,'ferro',x=x);tubo(g,17,21,r-1.4,yc+12,lambda X,Y,Z:np.broadcast_to(H(c),X.shape+(3,)),t=LUZ,x=x);tubo(g,19,20.6,r+.6,yc+12,'latao',oco=r-1.2,x=x)
    [g.caixa((-3.5-s*8+i,yc+16.5+(i if s>0 else 7-i)*.35*1,17),(-2.5-s*8+i,yc+18.5+(i if s>0 else 7-i)*.35,21),'#1a1614',var=0) for s in(-1,1) for i in range(8)]
    for x,z,H_ in((-9,-9,26),(3,-12,32),(11,-7,22)):disco(g,yc+10,yc+H_,3.6,'cobre',x,z);disco(g,yc+H_-3,yc+H_,4.6,'latao',x,z);chama(g,(x,yc+H_,z),2.6,8)
    [mat(g,a,b,n,1) for a,b,n in(((-19,yc-2,-13),(-12,yc+9,-6),'aco'),((13,yc+2,-12),(19,yc+10,-3),'azul'),((-8,yc+17,-4),(6,yc+20,8),'azul'))];mat(g,(-5,8,16),(5,19,18),'azul',1,0);ouro(g,(-5,8,16),(5,9.4,18.6));[g.caixa((x,y,z),(x+1.4,y+1.4,z+1.4),OUROC,METAL) for x,y,z in((-18,yc+7,-5),(-13,yc+7,-5),(14,yc+8,-2),(17,yc+8,-2))];P['tronco']=(g,(0,22,0),None)
    for s,l in((-1,'D'),(1,'E')):
        a=G(50,70,50,50);a.elip((0,0,0),(8,8,8),L_('azul' if s<0 else 'latao'),METAL,var=0);disco(a,-2,0,8.6,'ferro');disco(a,-18,-5,3.6,'ferro');[disco(a,y,y+2,4.6,'cobre') for y in(-9,-15)];[a.cap((s*3,5,z),(s*8,13,z*1.4),2,.5,ACOC,METAL) for z in(-4,0,4)]
        b=G(80,80,70,60);b.elip((0,0,0),(5.4,5.4,5.4),L_('ferro'),METAL,var=0);disco(b,-14,-2,6.2,'cobre' if s<0 else 'azul');[disco(b,y,y+2.4,7.2,'latao') for y in(-15,-4)]
        if s<0:b.elip((0,-26,0),(11.5,11.5,11.5),L_('ferro'),METAL,var=0);[b.cap((a_*10,-26+c_*10,e_*10),(a_*17,-26+c_*17,e_*17),2.6,.5,ACOC,METAL) for a_,c_,e_ in((1,0,0),(-1,0,0),(0,-1,0),(0,0,1),(0,0,-1),(.7,-.1,.7),(-.7,-.1,.7),(.7,-.1,-.7),(-.7,-.1,-.7))]
        else:mat(b,(-5,-22,-5),(5,-14,5),'ferro',1);[traco(b,[(x,-20,z),(x*1.9,-28,z*1.9),(x*1.3,-38,z*1.3)],2.9,1.1,T('latao')[2],METAL) for x,z in((-5,3),(5,3),(0,-6))]
        P['braco'+l]=(a,(s*25,42,0),'tronco');P['ante'+l]=(b,(s*2,-18,0),'braco'+l);c=G(40,40,40,26);disco(c,-7,2,5,'ferro');k=G(40,40,50,26);disco(k,-5,1,4,'cobre');mat(k,(-7,-8,-7),(7,-4,9),'latao',2);[k.caixa((x,-8,9),(x+3,-5,12),ACOC,METAL) for x in(-6,-1.5,3)];P['perna'+l]=(c,(s*9,15,0),None);P['canela'+l]=(k,(0,-7,0),'perna'+l)
    Q,ex=golpes.tudo(P,ROBO);E=E2*1.06;salva('trambolho',{k:[(P,q,E,(0,0,0))] for k,q in Q.items()},ex)
if __name__=='__main__':roda_()
