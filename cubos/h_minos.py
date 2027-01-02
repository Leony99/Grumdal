# Heróis dos Minotauros
from herois import *
ASTRO=luz2('#8fd0ff','#fffbe0');LAB=luz2('#4ac8f0','#d8fbff')
def chifrao(h,s,L,r0,r1,c,aneis=(),ca=OUROC):
    traco(h,[(s*x,y,z) for x,y,z in L],r0,r1,c);[h.elip((s*x,y,z),(r,r*.7,r),ca,METAL) for x,y,z,r in aneis]
def tora():   # tronco inteiro com raízes, cintado de ferro
    g=G(50,150,50,40);f=pix(T('casca'));g.torno((0,0),(-20,-6,4,18,44),(2.4,2.6,4.4,8.4,9.6),f,var=0);g.livre((-10,42.6,-10),(10,46,10),lambda X,Y,Z:np.hypot(X,Z)<9.6,lambda X,Y,Z:np.where((np.floor(np.hypot(X,Z)/1.6)%2<1)[...,None],H('#c89a5c'),H('#a8783c')),0,'pinta',var=0)
    [g.livre((-12,y,-12),(12,y+3,12),lambda X,Y,Z:np.hypot(X,Z)<r,pix(T('ferro')),METAL,var=.03) for y,r in((18,9.4),(36,10.4))];[g.cap((np.sin(a)*8,y,np.cos(a)*8),(np.sin(a)*15,y+1,np.cos(a)*15),2,.5,ACOC,METAL) for y in(26,32) for a in np.arange(y%5,6.3+y%5,1.57)];traco(g,[(6,10,0),(12,16,2),(12,22,3)],2,.8,T('casca')[2]);[ouro(g,(-4,y,-4),(4,y+1.6,4)) for y in(-14,-4)];return g
@heroi
def chifre():   # bisão: corcova maior que a cabeça, juba até o peito, chifres descomunais
    def cab(h):
        f=fio('crina');h.livre((-8,8,-7),(8,16,8),lambda X,Y,Z:(Y<12+acaso(X,Z)*3-abs(X)*.25),f,modo='novo',var=0);h.caixa((-4,-9,2),(4,-1,8),f,modo='novo',var=0);h.caixa((-2.4,-14,3),(2.4,-8,7),f,var=0)
        for s in(-1,1):chifrao(h,s,[(5,8,1),(14,9,2),(24,11,4),(29,19,8),(26,29,11)],3.6,.9,OSSO[2],((11,8.6,1.6,4.2),(22,10.6,3.6,3.5),(28.6,19,8,2.8)),T('ferro')[3])
    def corpo_(g,F,Y):
        d=F['d'];w=F['w'];y1=F['q']+F['h'];g.elip((0,y1-3,-d+1),(w+2,11,10),pix(PELES['minom']),var=.04);f=pix(T('marrom'));g.livre((-w-4,Y(7),-d-9),(w+4,y1+10,d+4),lambda X,Y_,Z:(((X/(w+3.4))**2+((Y_-y1+3)/12.4)**2+((Z+2)/(d+5.4))**2)<1)&(Y_>Y(8)+acaso(X//2,Z//2)*7),lambda X,Y_,Z:f(X,np.floor(Y_/3),Z),modo='novo',var=.04)
        [bx(g,s,(3,Y(a),d),(w-1,Y(a)+1.6,d+2.4),'#e8e0c8',modo='pinta',var=.04) for s in(-1,1) for a in(2.4,4.6)]
    F=dict(w=12,d=7,q=18,h=20,b=5,la=14,lf=11,lm=7,t=7,p=4,cz=12,cv=15)
    o=A(f=F,pele='minom',forte=1,x=corpo_,cinto=('couro','caveira'),sa=('pelom',6,1),tanga=('azul',10,'V'),tw=5,munheca='ferro',D='clava',tipo='lamina',pelo_pe='pelop',semxale=1,xp=rab(PELES['minom'][1]),**MN,c=mf('bege',w=6,h=10,d=6,focinho=(5,-3,4,6,'bege'),to='brilho',olho='#ffb52e',chifre=[],argola=1,cic=1,sob=4,x=cab))
    P=pessoa(o);P['armaD']=(tora(),*P['armaD'][1:])
    for s,l in((-1,'D'),(1,'E')):a=P['braco'+l][0];franja(a,(-8,-7,-8),(8,6,8),'marrom',5,s);[traco(a,[(s*x,5,z),(s*(x+3),13-i*2,z-2)],2,.6,OSSO[2]) for i,(x,z) in enumerate(((1,-2),(5,2)))];mat(a,(-7,-11,-7),(7,-7,7),'couro',1,0)
    fecha('chifre',P,o,1.16,rest=dict(D=dict(m=(-1.1,-.3,.5),a=(-38,0,16),fora=24),E=dict(m=(1.5,-.86,.3),fora=26)))
def cajado_ceu():
    g=G(70,160,40,48);haste(g,-22,36,'madeira',1);[ouro(g,(-2,y,-2),(2,y+1.4,2)) for y in(-21,-8,6,20,34)];g.livre((-13,34,-1),(13,62,1),lambda X,Y,Z:(np.hypot(X,Y-48)<12)&(np.hypot(X-5,Y-50)>9.6),OUROC,METAL)
    g.livre((-5,40,-1),(15,60,1.9),lambda X,Y,Z:(abs(X-5)**.62+abs(Y-50)**.62<4.1),'#fff4b0',LUZ,var=0);return g
@heroi
def oraculo():   # alto e delgado, com a constelação girando entre os chifres
    def cab(h):
        for s in(-1,1):chifrao(h,s,[(4,8,0),(11,12,-1),(15,22,-1),(12,33,0),(6,40,1)],2.4,.8,'#e8dcc4',((8,10,-.4,2.8),(14.6,19,-1,2.3),(12.6,31,0,1.9)))
        h.livre((-6,18,-1),(6,34,1.9),lambda X,Y,Z:abs(X)**.62+abs(Y-26)**.62<3.5,'#fff6c0',LUZ,var=0);ouro(h,(-6,8,-6),(6,9.6,6.4));joia(h,0,9,6,1,ASTRO,LUZ);f=fio('castanho');[bx(h,s,(4,-16,-3),(7,8,3),f,modo='novo',var=0) for s in(-1,1)];[bx(h,s,(3.6,-13,-3.4),(7.4,-11,3.4),OUROC,METAL) for s in(-1,1)]
    def veste(g,F,Y):
        estrelas(g,F,Y);joia(g,0,int(Y(10.5)),F['d']+1,2,ASTRO,LUZ);[g.cap((s*F['w'],Y(13.4),F['d']+.6),(0,Y(10),F['d']+1),.9,.9,OUROC,METAL) for s in(-1,1)]
    def const(P,o,F):   # anel inclinado com astros
        g=G(90,70,90,34)
        for a in np.arange(0,2*pi,.06):g.cap((np.sin(a)*26,0,np.cos(a)*26),(np.sin(a+.06)*26,0,np.cos(a+.06)*26),.8,.8,OUROC,METAL)
        for i,a in enumerate(np.arange(6)*pi/3+.5):r=(4.2,2.6,3.4,2.4,3.6,2.8)[i];c=('#5b90ee','#e8a050','#fff0a0','#7fd4c0','#a07ae0','#e8e0d0')[i];x,z=np.sin(a)*26,np.cos(a)*26;g.elip((x,0,z),(r,r,r),pix((c,c,'#ffffff')) if 0 else c,LUZ if i==2 else 0,var=.12);i==0 and g.livre((x-8,-1,z-8),(x+8,1,z+8),lambda X,Y,Z:(np.hypot(X-x,Z-z)<7)&(np.hypot(X-x,Z-z)>5.4),OUROC,METAL)
        P['const']=(g,(0,F['q']+6,0),'tronco')
    F=dict(w=5,d=4,q=24,h=16,b=2,la=11,lf=10,lm=4,t=10,p=3,cz=2,cv=2)
    o=A(f=F,pele='minor',ro='marinho',ro2='azul',x=veste,cinto=('ouro','esm'),tanga=('creme',13,'O'),mg='azul',an='marinho',boca_manga=1,mo='pele',D='cajado_estrela',tipo='magia',xp=const,semxale=1,**{k:v for k,v in MN.items() if k!='mg'},c=mf('creme',w=5,focinho=(3,-1,3,4,'creme'),to='brilho',olho='#c8f4ff',sob=2,cab=('castanho','longo',12),chifre=[],pint=('testa','#fff0a0'),orelha=(7,-.3,3),x=cab))
    P=pessoa(o);P['armaD']=(cajado_ceu(),*P['armaD'][1:]);capona(P,F,'azul',larg=6,w0=7);[placas(P['braco'+l][0],s,2,'marinho',2,2,ASTRO,LUZ) for s,l in((-1,'D'),(1,'E'))]
    fecha('oraculo',P,o,1.12,rest=dict(D=dict(m=(-1.7,-.44,.6),a=(0,0,0),fora=26),E=dict(m=(1.5,-.2,.66),fora=24)),q={'parado':dict(const=(8,0,10)),'anda':dict(const=(4,30,10)),'golpe':dict(const=(8,70,10)),'fim':dict(const=(8,100,10)),'prep':dict(const=(8,35,10))})
def machado_labirinto():
    g=G(110,170,40,56);haste(g,-26,52,'ferro',1,(-20,-8,4));mat(g,(-4,28,-3),(4,54,3),'latao',1);f=pix(T('latao'))
    for s in(-1,1):
        m=lambda X,Y,e=0:(X*s>2)&(X*s<26-e-((Y-41)/22)**2*5)&(abs(Y-41)<4-e+np.clip(X*s,0,40)**1.18*.42)
        g.livre((-30,14,-1.4),(30,68,1.4),lambda X,Y,Z:m(X,Y),f,METAL,var=.03);g.livre((-30,14,-1.4),(30,68,1.4),lambda X,Y,Z:(X*s>22.6-((Y-41)/22)**2*5)&(X*s>2),ACOC,METAL,'pinta',var=.03)
        g.livre((-30,14,-2),(30,68,2),lambda X,Y,Z:m(X,Y,4)&(X*s>6)&((np.floor(np.maximum(abs(X*s-15),abs(Y-41)))%4<1.0))&~((abs(Y-41)<1)&(np.floor(np.maximum(abs(X*s-15),abs(Y-41))/4)%2<1)),LAB,LUZ,'pinta',var=0)
    joia(g,0,41,3,2);joia(g,0,41,-4,2);g.cap((0,54,0),(0,66,0),2.4,.5,OUROC,METAL);return golpes.vira(g)
@heroi
def reimino():   # titã coroado, de armadura de bronze com o labirinto aceso no peito
    def cab(h):
        mat(h,(-7,7,-7),(7,11,7),'latao',1,0);ouro(h,(-8,6.4,-8),(8,8,8));[h.cap((x,11,z),(x*1.15,17+(x==0)*5,z*1.15),1.7,.5,OUROC,METAL) for x in(-6,-3,0,3,6) for z in(-6,6)];joia(h,0,10,8,2);h.caixa((-1.6,3,5),(1.6,9,9),T('latao')[2],METAL)
        for s in(-1,1):chifrao(h,s,[(6,8,0),(15,8,1),(23,13,2),(26,24,4),(21,35,6)],3.4,.9,'#3a3230',((11,8,.4,4),(22,12,2,3.6)));h.cap((s*22.4,32,5.4),(s*20.4,36.6,6.4),1.7,.6,OUROC,METAL)
        f=fio('castanho');trança_(h,0,-3,7,2.6,f)
    def peito(g,F,Y):
        d=F['d']+1;yc=int(Y(7.4));mat(g,(-9,yc-8,d-1),(9,yc+9,d+2),'latao',2);[ouro(g,a,b) for a,b in(((-10,yc+8,d),(10,yc+10,d+3)),((-10,yc-9,d),(10,yc-7.4,d+3)))]
        M=["#############","#...........#","#.#########.#","#.#.......#.#","#.#.#####.#.#","#.#.#...#.#.#","#.#.#.#.#.#.#","#.#.#.#...#.#","#.#.#.#####.#","#.#.#.......#","#.#.#########"]
        arte(g,M,-6.5,yc+6.5,d+1,d+2.9,{'#':(LAB('x','x','x') if 0 else '#7ce8ff',LUZ)})
    F=dict(w=11,d=7,q=22,h=21,b=5,la=12,lf=11,lm=6,t=9,p=5,cz=4,cv=3)
    o=A(f=F,pele='minom',tr='malha',pe='latao',pe2='ferro',gola='pelom',cinto=('ouro','rubi'),sa=('marinho',9,2),tanga=('azul',15,'V'),tw=5,mg='pele',an='latao',x=peito,D='machado_rei',tipo='haste',semxale=1,ca='pele',bo='casco',pelo_pe='pelom',c=mf('minob',w=6,h=10,d=6,focinho=(4,-2,4,5,'minob'),to='brilho',olho='#ffd23c',chifre=[],argola=1,sob=4,x=cab))
    P=pessoa(o);P['armaD']=(machado_labirinto(),*P['armaD'][1:]);capona(P,F,'azul',larg=7,pelo='pelom')
    for s,l in((-1,'D'),(1,'E')):placas(P['braco'+l][0],s,5,'latao',4,3,LAB,LUZ,esp=2,ce=OSSO[2]);k=P['canela'+l][0];mat(k,(-6,-8,-5),(6,1,7),'latao',1,0);ouro(k,(-6,0,-5),(6,1.6,8))
    fecha('reimino',P,o,1.14,rest=dict(D=dict(m=(-1.4,-.44,.52),a=(0,58,0),fora=22)))
def trança_(h,x,y0,L,r,f,z=6):
    for i in range(int(L/2.5)):h.elip((x+.5*(i%2*2-1),y0-i*2.5,z),(r*(1-i*2.5/L*.4),2,r*.9),f,var=0)
    for y in(y0-L*.5,y0-L+1):h.elip((x,y,z),(r*.95,1.2,r*.9),OUROC,METAL)
if __name__=='__main__':roda_()
