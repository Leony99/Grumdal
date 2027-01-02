# Heróis dos Anões
from herois import *
RUNAC=luz2('#4ab8f0','#d8f8ff')
def trança(h,x,y0,L,r,cor,z=6,s=1):   # trança grossa com anéis de ouro
    f=fio(cor)
    for i in range(int(L/3)):y=y0-i*3;w=r*(1-i*3/L*.35);h.elip((x+s*.5*(i%2*2-1),y,z),(w,2.4,w*.9),f,var=0)
    for y in(y0-L*.45,y0-L+2):h.elip((x,y,z),(r*.95,1.3,r*.9),OUROC,METAL)
    h.cap((x,y0-L+1,z),(x,y0-L-4,z),r*.6,.5,f,var=0)
def malhao():
    g=G(110,130,60,44);haste(g,-18,26,'ferro',1);[ouro(g,(-2,y,-2),(2,y+2,2)) for y in(-18,-6,6,22)];mat(g,(-18,24,-9),(18,43,9),'ferro',1);[mat(g,(x,22,-11),(x+6,45,11),'aco',2) for x in(-21,15)];[ouro(g,(x,21,-12),(x+1.9,46,12)) for x in(-16,14)];ouro(g,(-3,23,-10),(3,44,10))
    for z in(-10,9):[g.livre((x-5,27,z),(x+5,40,z+1.4),lambda X,Y,Z:(abs(abs(X-x)-abs(Y-33.5)*.55)<1)|(abs(X-x)<.8),RUNAC,LUZ,var=0) for x in(-9,9)]
    [g.livre((-22,24,-9),(22,43,9),lambda X,Y,Z:(abs(X)>20)&(np.maximum(abs(Y-33.5),abs(Z))<4),RUNAC,LUZ,'pinta',var=0)];return golpes.vira(g)
@heroi
def martelo():   # mais largo do que alto; barba trançada até os pés e um malho de forja do tamanho dele
    def elmo(h):
        mat(h,(-8,9,-7),(8,14,7),'aco',1,0);mat(h,(-7,14,-6),(7,17,6),'aco',2,0);ouro(h,(-9,8,-8),(9,10,8));h.caixa((-1.4,8,7),(1.4,18,8.6),OURO,METAL);joia(h,0,12,8,2,RUNAC,LUZ);mat(h,(-1.5,4,6.9),(1.5,9,9),'aco',3,0)
        for s in(-1,1):traco(h,[(s*7,12,0),(s*14,14,0),(s*18,22,1),(s*15,31,3)],2.8,.8,OSSO[2]);[h.elip((s*x,y,z),(2.8,1.6,2.8),OUROC,METAL) for x,y,z in((13.4,14,0),(17.6,21,1))];[bx(h,s,(4,.0,4-i),(8.6,8,7),T('aco')[1],METAL) for i in range(1)]
        f=fio('vermelho');h.caixa((-8,-5,2),(8,3,9),f,var=0);h.caixa((-7,-9,3),(7,-4,9),f,var=0);[bx(h,s,(0,2.4,7),(6,4.6,10),f,var=0) for s in(-1,1)];trança(h,0,-9,17,4.4,'vermelho',7);[trança(h,s*6.4,-5,15,2.9,'vermelho',7,s) for s in(-1,1)]
    F=dict(w=12,d=7,q=11,h=16,b=5,la=10,lf=8,lm=6,t=4,p=5,cz=1)
    o=A(f=F,pele='corada',tr='malha',pe='aco',pe2='ferro',cinto=('couro','rubi'),sa=('azul',5,1),mg='marinho',an='ferro',mo='couro',ca='calca',bo='aco',D='martelo_r',tipo='lamina',semxale=1,c=af(w=7,h=10,d=6,cab=('vermelho','curto'),olho='#4a8ac0',nariz=[(4,2,6,3)],sob=3,x=elmo))
    P=pessoa(o);P['armaD']=(malhao(),*P['armaD'][1:]);capona(P,F,'azul',larg=3,pelo='pelo')
    for s,l in((-1,'D'),(1,'E')):   # ombreiras em forma de bigorna
        a=P['braco'+l][0];mat(a,(-6,-2,-7),(6,3,7),'ferro',1);X=sorted((s*-7,s*11));mat(a,(X[0],3,-8),(X[1],8,8),'aco',2);X=sorted((s*11,s*16));mat(a,(X[0],4,-4),(X[1],8,4),'aco',3);X=sorted((s*-7,s*12));[ouro(a,(X[0],3,z),(X[1],4.2,z+1.4)) for z in(-9,7.6)];arte(a,RUNAS['N'],s*2-2.5,8,8,9.4,{'#':('#9fe8ff',LUZ)});b=P['ante'+l][0];[ouro(b,(-6,y,-6),(6,y+1.4,6)) for y in(-8,-2)]
    fecha('martelo',P,o,1.16,rest=dict(D=dict(m=(-1.12,-.25,.5),a=(-40,0,14),fora=24)))
def trabuco():   # bacamarte de boca redonda, com anéis de bronze
    g=G(60,110,60,40);mat(g,(-2,-20,-3),(2,-6,4),'madeira',0,0);ouro(g,(-3,-21,-4),(3,-19,5));mat(g,(-3,-7,-3),(3,4,3),'madeira',1,0)
    g.torno((0,0),(3,14,20,26,30),(3.2,3.6,4.4,6,7),pix(T('latao')),METAL,var=.03);g.torno((0,0),(28.4,31),(7.8,7.8),OUROC,METAL,var=.03);g.torno((0,0),(26,31.4),(5.6,5.8),'#14100c',0,'pinta',var=0);[g.torno((0,0),(y,y+1.8),(r,r),OURO,METAL,var=.03) for y,r in((4,4.2),(13,4.6))]
    g.caixa((-1,-9,-5),(1,-5,-3),ACOE,METAL);chama(g,(0,2,-4),1.2,3);return g
@heroi
def polvora():   # artilheiro: bacamarte de boca larga, barris nas costas e a barba trançada acesa como pavio
    def cab(h):
        f=fio('laranja');h.caixa((-7,-5,2),(7,2,8),f,var=0);h.caixa((-5,-8,3),(5,-4,8),f,var=0);[bx(h,s,(0,1.4,6.4),(6,3.6,9.4),f,var=0) for s in(-1,1)];[bx(h,s,(5,.4,6.4),(8,2.6,9),f,var=0) for s in(-1,1)]
        trança(h,0,-7,9,3.2,'laranja',7);h.cap((0,-17,7),(0,-19,7.4),.7,.7,'#d8c8a0');chama(h,(0,-20,8),1.5,4)
        mat(h,(-7,9,-7),(7,11,7),'couro',1,0);[(h.livre((s*3.4-3,7.6,6),(s*3.4+3,13.4,9.4),lambda X,Y,Z:np.hypot(X-s*3.4,Y-10.5)<3,T('latao')[2],METAL),h.livre((s*3.4-2,8,8),(s*3.4+2,13,10.2),lambda X,Y,Z:np.hypot(X-s*3.4,Y-10.5)<1.9,'#ffb030',CRISTAL,var=0)) for s in(-1,1)]
    def mochila(P,o,F):
        g=G(90,90,110,40);q=F['q']
        for s in(-1,1):
            x=s*6;disco(g,-9,10,6.4,'madeira',x,-7);[disco(g,y,y+2,7,'ferro',x,-7) for y in(-8,6)];disco(g,9,11,5,'ferro',x,-7)
        mat(g,(-12,-4,-3),(12,0,1),'couro',1,0);disco(g,11,13,4.4,'couro',0,-4);[disco(g,13,18,1.6,'vermelho',x,-4) for x in(-2.4,2.4)]
        [g.caixa((x+2,-5,-16),(x+5,5,-13),pix(('#a8201c','#c8302a','#dc4438')),var=0) for x in(1,5,9)];g.caixa((2,-1,-17),(16,1,-12.6),'#2a211a',var=0);P['mochila']=(g,(0,q+8,-F['d']-3),'tronco')
    F=dict(w=9,d=5,q=12,h=14,b=4,la=9,lf=8,lm=5,t=5,p=4,cz=0)
    o=A(f=F,pele='clara',tr='azul',cor='marrom',cort=11,x=xcint,cinto=('couro','rubi'),sa=('marrom',5,1),tanga=('azul',6,None),mg='azul',an='couro',munheca='ferro',mo='couro',ca='preto',bo='couro',D='bacamarte',E='bomba',tipo='tiro',bolsa=(1,),xp=mochila,semxale=1,c=af(w=6,cab=('laranja','curto'),olho='#3fae5a',nariz=[(4,2,6,3)],sob=3,x=cab))
    P=pessoa(o);P['armaD']=(trabuco(),*P['armaD'][1:]);placas(P['bracoE'][0],1,4,'latao',3,2,RUB,friso='cobre')
    fecha('polvora',P,o,1.14,q=dict(parado={'bracoE':(-26,0,30),'anteE':(-64,12,0),'armaE':(0,0,0,W)},anda={'armaE':(0,0,0,W),'anteE':(-60,0,0)}))
@heroi
def golem():   # colosso de montanha: braços até o chão, cabeça pequena afundada, núcleo de runa e cristais nas costas
    PD=T('pedra');J='#34424c'
    def corpo_(g,F,Y):
        w,d,y1=F['w'],F['d'],F['q']+F['h'];f=pix(T('folha'));z=d+1;yc=int(Y(9))
        pedras(g,(-w-3,y1-9,-d-3),(w+3,y1+3,d+1),PD,J,7,0,4);g.livre((-w-3,y1,-d-3),(w+3,y1+5,d+1),lambda X,Y_,Z:(acaso(X//2,Z//2)>.4)&(Y_<y1+3.6+acaso(X,Z)*1),f,modo='novo',var=0)
        g.livre((-8,yc-8,d-1),(8,yc+8,d+4),lambda X,Y_,Z:(np.hypot(X,Y_-yc)<7.6)&(np.hypot(X,Y_-yc)>5),OURO,METAL,var=.05);g.livre((-6,yc-6,d-1),(6,yc+6,d+2.4),lambda X,Y_,Z:np.hypot(X,Y_-yc)<5,'#173040',var=.1);g.livre((-6,yc-6,d+1),(6,yc+6,d+3.9),lambda X,Y_,Z:((abs(X)<.9)&(abs(Y_-yc)<4.6))|(abs(abs(X)-(yc+1.5-Y_)*.9)<.9)&(Y_<yc+1.6)&(Y_>yc-3.4)|(abs(abs(X)+abs(Y_-yc)*.0-3)<.8)&(Y_>yc)&(Y_<yc+3.4),RUNAC,LUZ,var=0)
        for s in(-1,1):   # veios acesos que saem do núcleo
            for a,b in((( 7,yc+2),(w+1,yc+6)),((6,yc-4),(w-1,yc-9))):g.livre((-w-3,yc-12,d-2),(w+3,yc+10,d+2),lambda X,Y_,Z:(s*X>a[0])&(s*X<b[0])&(abs(Y_-a[1]-(s*X-a[0])*(b[1]-a[1])/(b[0]-a[0]))<.8),RUNAC,LUZ,'pinta',var=0)
        [cristal(g,(x*.7,y1-8,-d),(x*1.25,y1+h_,-d-9),3.4,luz2('#3aa0dc','#d0f4ff')) for x,h_ in((-11,8),(-4,18),(4,14),(11,6),(0,5))]
    def cab(h):
        pedras(h,(-6,0,-6),(6,10,7),PD,J,5,0);h.caixa((-7,6,4),(7,9,8.6),PD[3],var=.06);[bx(h,s,(1.4,3.8,6),(4.4,5.8,7.6),RUNAC,LUZ,var=0) for s in(-1,1)];h.caixa((-1.4,2,6),(1.4,6,8.9),PD[2],var=.05);[h.caixa((-r,-a,4),(r,-b,9),pix(PD,2),var=.05) for r,a,b in((6,2,-2),(5,7,2),(3,11,7))];mat(h,(-7,9,-7),(7,12,7),'latao',1,0);[h.cap((x,12,6),(x*1.1,15+(x==0)*3,6),1.3,.6,OUROC,METAL) for x in(-5,0,5)]
    F=dict(w=13,d=8,q=12,h=20,b=6,la=14,lf=12,lm=8,t=5,p=5,cz=8,cv=10)
    o=A(f=F,pele='pedra',pedra=(PD,J,0),cinto=('couro','rubi'),tanga=('azul',9,'V'),tw=4,pulso='latao',tipo='punho',x=corpo_,semxale=1,c=dict(sem=1,x=cab))
    P=pessoa(o)
    for s,l in((-1,'D'),(1,'E')):
        a=P['braco'+l][0];pedras(a,(-9,-6,-9),(9,7,9),PD,J,7,0,s+5);a.livre((-9,5,-9),(9,10,9),lambda X,Y,Z:(acaso(X//2,Z//2,2)>.45)&(Y<7.6+acaso(X,Z)),pix(T('folha')),modo='novo',var=0);ouro(a,(-10,-7,-10),(10,-5.4,10));arte(a,RUNAS['YX'[s>0]],-2,3,9,10.4,{'#':('#9fe8ff',LUZ)})
        b=P['ante'+l][0];pedras(b,(-9,-24,-8),(9,-12,10),PD,J,6,0,s+9);[b.caixa((x,-25,9),(x+3.4,-17,12),PD[2],var=.06) for x in(-8,-4,0,4)]
    fecha('golem',P,o,1.12)
if __name__=='__main__':roda_()
