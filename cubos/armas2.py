import nucleo
# Armas, efeitos na mão, poses e gravação das outras raças
from racas2 import *
import golpes
def haste(g,y0,y1,n='madeira',r=1,voltas=()):
    mat(g,(-r,y0,-r),(r,y1,r),n,0,0);[mat(g,(-r-1,y,-r-1),(r+1,y+1,r+1),'osso' if n!='ferro' else 'ouro',1,0) for y in voltas]
def lamina_m(g,s,y,L,H,c='aco',z=1):   # folha de machado em meia-lua, para o lado s
    q=T(c);g.livre((-30,y-H-4,-z),(30,y+H+4,z),lambda X,Y,Z:(X*s>.8)&(X*s<L-((Y-y)/H)**2*3)&(abs(Y-y)<2.2+(X*s/L)**1.5*(H-2))&(np.hypot(X*s-L*1.35,(Y-y)*.0)>-1),lambda X,Y,Z:np.where((X*s>L-1.5)[...,None],H(q[3])*1.0 if callable(H) else 0,0) if 0 else pix(q)(X,Y,Z),METAL,var=0)
    g.livre((-30,y-H-4,-z),(30,y+H+4,z),lambda X,Y,Z:(X*s>L-2-((Y-y)/H)**2*3)&(X*s<=L),q[3],METAL,'pinta',var=0)
def arma(n,o):
    if n in('espada','lanca','estandarte','escudo','escudo_o','escudo_t','martelo','martelo_g','flecha','arco','cajado_sol'):return arma2(n,o)
    g=G(76,120,60,50);M=T('madeira')
    if n=='lanca_a':
        haste(g,-15,28,'madeira',1,(-4,3,20));mat(g,(-4,28,-1),(4,30,1),'latao',0,0);[bx(g,s,(3,30,-1),(5,33,1),OURO,METAL) for s in(-1,1)];g.livre((-4,30,-1),(4,44,1),lambda X,Y,Z:abs(X)<np.where(Y<34,(Y-28)*.6,3.4-(Y-34)*.34),lambda X,Y,Z:np.where((X<0)[...,None],H(ACOC),H(ACO)),METAL,var=0);mat(g,(1,16,-.5),(3,27,.5),'azul',1,0)
    elif n=='lanca_o':haste(g,-15,28,'madeira',1,(-4,3,18,24));g.livre((-4,28,-1),(4,42,1),lambda X,Y,Z:abs(X)<np.where(Y<32,(Y-27)*.6,3.0-(Y-32)*.3),pix(T('ferro')),METAL,var=0);mat(g,(1,17,-.5),(4,25,.5),'azul',1,0)
    elif n=='lanca_t':haste(g,-18,26,'madeira',1,(-4,3,18));g.livre((-5,26,-1),(5,42,1),lambda X,Y,Z:abs(X)<np.where(Y<31,(Y-25)*.7,4.0-(Y-31)*.36),pix(T('osso')),0,var=0);[g.caixa((x,20,-.5),(x+1,25,.5),c) for x,c in((-2,'#ffc21a'),(1,RUB),(2,'#2cae9a'))]
    elif n=='picareta':haste(g,-10,16);g.livre((-12,12,-1),(12,20,1),lambda X,Y,Z:(Y<18-(abs(X)/12)**2*4.5)&(Y>15.4-(abs(X)/12)**1.6*2.6),pix(T('aco')),METAL,var=0);mat(g,(-2,14,-2),(2,19,2),'ferro')
    elif n=='mosquete':mat(g,(-1,-18,-2),(1,-6,3),'madeira',0,0);mat(g,(-1,-6,-1),(1,12,2),'madeira',1,0);g.caixa((-1,-4,-1),(1,30,1),ACOE,METAL);[ouro(g,(-2,y,-2),(2,y+1,2)) for y in(-6,4,14,29)];g.caixa((-1,-9,-3),(1,-6,-2),ACOE,METAL);ouro(g,(1,-6,-1),(2,-3,1))
    elif n=='bacamarte':mat(g,(-1,-14,-2),(1,-4,3),'madeira',0,0);mat(g,(-2,-5,-2),(2,12,2),'latao');[mat(g,(-r,y,-r),(r,y+2,r),'latao',r) for r,y in((2,12),(3,14),(4,16),(5,18))];g.caixa((-3,19,-3),(3,20.5,3),'#14100c');ouro(g,(-3,4,-3),(3,5,3))
    elif n=='bomba':g.elip((0,5,0),(5,5,5),'#2c313c',CRISTAL if 0 else 0,var=.08);g.caixa((-3,7,3),(-1,9,5),'#8a93a4',modo='pinta');mat(g,(-2,9,-2),(2,11,2),'latao');g.caixa((0,11,0),(1,14,1),'#d8c8a0');chama(g,(.5,13,.5),1.6,4)
    elif n=='bombag':g.elip((0,7,0),(7,7,7),'#2c313c',0,var=.08);g.caixa((-4,9,5),(-2,12,7),'#8a93a4',modo='pinta');mat(g,(-2,13,-2),(2,15,2),'latao');g.caixa((0,15,0),(1,19,1),'#d8c8a0');chama(g,(.5,18,.5),1.8,5)
    elif n=='dinamite':[g.caixa((x,-5,z),(x+2,5,z+2),pix(('#a8201c','#c8302a','#dc4438')),var=0) for x,z in((-3,-1),(-1,-2),(1,-1),(-1,1))];g.caixa((-3,-1,-2),(3,1,3),'#2a211a',modo='pinta');g.caixa((0,5,0),(1,8,1),'#d8c8a0');chama(g,(.5,7,.5),1.3,4)
    elif n=='cajado_runa':
        haste(g,-16,24,'madeira',1,());[ouro(g,(-2,y,-2),(2,y+1,2)) for y in(-15,-4,4,22)];traco(g,[(1,24,0),(6,27,0),(7,33,0),(4,39,0)],1.4,.9,OURO,METAL,sim=1);pedras(g,(-3,27,-1.5),(3,39,1.5),T('pedra'),T('pedra')[1],20);arte(g,RUNAS['Y'],-2,36,1,2,{'#':('#8fe4ff',LUZ)})
    elif n=='martelo_r':
        haste(g,-12,10);[ouro(g,(-2,y,-2),(2,y+1,2)) for y in(-12,-3,4)];mat(g,(-11,10,-6),(11,21,6),'ferro');[ouro(g,(x,10,-6),(x+2,21,6)) for x in(-11,9)];[ (g.livre((-6,10,z),(6,21,z+1),lambda X,Y,Z:abs(X)+abs(Y-15.5)<5.6,OURO,METAL),arte(g,RUNAS['Y'],-2,18,z,z+1,{'#':('#8fe4ff',LUZ)})) for z in(-6,5)]
    elif n=='machadao':haste(g,-20,30,'madeira',1,(-14,-6,4,10));mat(g,(-2,20,-2),(2,31,2),'ferro');lamina_m(g,-1,25,11,11);g.livre((1,23,-1),(8,28,1),lambda X,Y,Z:abs(Y-25.5)<2.6-(X-1)*.35,ACO,METAL);g.caixa((-1,31,-1),(1,36,1),ACOC,METAL)
    elif n=='machado_d':haste(g,-20,32,'madeira',1,(-14,-6,4,12));mat(g,(-2,19,-2),(2,33,2),'ferro');[lamina_m(g,s,26,12,12) for s in(-1,1)];ouro(g,(-2,25,-2),(2,27,2));g.caixa((-1,33,-1),(1,39,1),ACOC,METAL)
    elif n=='machadinha':haste(g,-6,12);mat(g,(-2,7,-1.5),(2,12,1.5),'ferro');lamina_m(g,-1,9.5,7,6)
    elif n=='machado_mino':haste(g,-18,28,'madeira',1,(-10,2));mat(g,(-2,16,-2),(2,29,2),'latao');[lamina_m(g,s,22,12,10) for s in(-1,1)]
    elif n=='machado_rei':haste(g,-20,34,'ferro',1,(-12,-2,8));mat(g,(-3,18,-2),(3,36,2),'latao');[lamina_m(g,s,27,15,14,'latao' if 0 else 'aco') for s in(-1,1)];g.caixa((-1,25,-3),(1,29,3),RUB,CRISTAL);g.caixa((-1,36,-1),(1,42,1),OUROC,METAL)
    elif n=='cimitarra':g.livre((-8,-4,-1),(10,26,1),lambda X,Y,Z:(Y>1)&(abs(X-(Y/26)**2*7+1)<1.4+np.sin(np.clip(Y/26,0,1)*3.0)*1.6),lambda X,Y,Z:np.where((X-(Y/26)**2*7+1>1)[...,None],H('#dfe8ee'),H('#9aa6b0')),METAL,var=0);ouro(g,(-4,0,-1),(4,1.9,1));g.caixa((-1,-5,-1),(1,0,1),COURO);ouro(g,(-1,-6,-1),(1,-5,1))
    elif n=='clava':haste(g,-14,2,'madeira',1,(-10,-2));[mat(g,(-r,y,-r),(r,y+5,r),'madeira',r) for r,y in((3,0),(4,5),(5,10),(5,15),(4,20))];mat(g,(-6,11,-6),(6,13,6),'ferro',1);mat(g,(-6,18,-6),(6,20,6),'ferro',1);[g.caixa((x-1,y,z-1),(x+1,y+2,z+1),ACOC,METAL) for y in(8,15,22) for x,z in((-6,0),(6,0),(0,6),(0,-6))]
    elif n in('cajado_osso','cajado_cav','cajado_brasa'):
        haste(g,-18,24,'madeira',1,(-12,-4,4,12));caveira(g,0,27,0,2 if n!='cajado_osso' else 1.5,n=='cajado_cav',FV[1] if n=='cajado_cav' else None)
        if n=='cajado_osso':[traco(g,[(s*2,30,z),(s*6,35,z*1.5),(s*6,42,z),(s*2.5,47,0)],1.3,.7,OSSO[2]) for s in(-1,1) for z in(-1,2)];g.elip((0,39,0),(3.6,3.6,3.6),lambda X,Y,Z:mist('#3cc85a','#c8ffd0',np.round(acaso(X,Y,Z)*2)/2),LUZ,var=0)
        elif n=='cajado_cav':chama(g,(0,32,0),3,10,FV)
        else:mat(g,(-4,32,-4),(4,34,4),'ferro');chama(g,(0,34,0),3.6,11)
    elif n=='pa':haste(g,-14,24);mat(g,(-2,22,-1),(2,25,1),'ferro');g.livre((-5,24,-1),(5,38,1),lambda X,Y,Z:abs(X)<np.where(Y>33,5-(Y-33)*.8,4.8),pix(T('ferro')),METAL,var=0)
    elif n=='lampiao':g.caixa((-.5,-4,-.5),(.5,2,.5),ACOE,METAL);mat(g,(-3,-6,-3),(3,-4,3),'ferro');g.caixa((-2,-11,-2),(2,-6,2),'#a8ffb0',LUZ,var=0);[g.caixa((x,-11,z),(x+1,-6,z+1),ACOE,METAL) for x in(-3,2) for z in(-3,2)];mat(g,(-3,-13,-3),(3,-11,3),'ferro')
    elif n=='espada_g':g.livre((-4,3,-1),(4,34,1),lambda X,Y,Z:abs(X)<np.where(Y>29,3-(Y-29)*.6,3),lambda X,Y,Z:np.where((abs(X)<1)[...,None],H('#1e242c'),np.where((abs(X)>2)[...,None],H('#8a96a4'),H('#4a5460'))),METAL,var=.05);ouro(g,(-7,1,-1),(7,3,1));[ouro(g,(x,0,-1),(x+2,2,1)) for x in(-8,6)];g.caixa((-1,1,-1.5),(1,3,1.5),ESM,CRISTAL);g.caixa((-1,-6,-1),(1,1,1),COUROE);ouro(g,(-2,-8,-2),(2,-6,2))
    elif n=='espada_fogo':
        g.livre((-5,3,-1),(5,38,1),lambda X,Y,Z:abs(X)<np.where(Y>32,4-(Y-32)*.6,3.4+(np.floor(Y/4)%2)*.9),pix(T('rocha')),0,var=.04);g.livre((-2,5,-1),(2,34,1),lambda X,Y,Z:abs(X+np.sin(Y*.8)*1.0)<.9,lambda X,Y,Z:mist('#ff7a18','#ffd860',np.round(acaso(X,Y)*2)/2),LUZ,'pinta',var=0);mat(g,(-8,1,-1),(8,3,1),'latao',0,0);g.caixa((-1,-7,-1),(1,1,1),COUROE);caveira(g,0,3,-1,1,0,'#ffb030')
    elif n=='espada_o':g.livre((-3,2,-1),(3,24,1),lambda X,Y,Z:abs(X)<np.where(Y>20,2-(Y-20)*.5,1.8+(acaso(np.floor(Y/2),3)>.6)*.8*(X>0)),lambda X,Y,Z:np.where((X<0)[...,None],H('#5a7088'),H('#2e4560')),METAL,var=.05);mat(g,(-4,0,-1),(4,2,1),'cobre',0,0);g.caixa((-1,-5,-1),(1,0,1),COUROE);g.caixa((-1,-6,-1),(1,-5,1),ESM,CRISTAL)
    elif n=='escudo_caveira':g=G(40,44,30,24);g.livre((-9,-9,-1),(9,9,1),lambda X,Y,Z:np.hypot(X,Y)<9,lambda X,Y,Z:np.where((np.hypot(X,Y)>7.4)[...,None],H(COUROC),pix(T('madeira'))(np.floor(X/3),Y,Z)),var=.04);caveira(g,0,0,1,1);
    elif n=='escudo_redondo':
        g=G(40,44,30,24);R=10;g.livre((-R,-R,-1),(R,R,1),lambda X,Y,Z:np.hypot(X,Y)<R,lambda X,Y,Z:np.where((np.hypot(X,Y)>R-1.6)[...,None],H(ACO),pix(T('azul'))(X,Y,Z)),var=.04);g.livre((-R,-R,-1),(R,R,1),lambda X,Y,Z:(np.hypot(X,Y)>R-1.6),ACO,METAL,'pinta');g.livre((-R,-R,0),(R,R,2),lambda X,Y,Z:np.hypot(X,Y)<4,OURO,METAL);g.caixa((-1,-1,2),(1,1,3),RUB,CRISTAL);[g.caixa((x-1,y-1,1),(x+1,y+1,2),OUROC,METAL) for x,y in((0,6),(0,-6),(6,0),(-6,0))]
    elif n=='escudo_demonio':g=G(40,50,30,28);mat(g,(-8,-14,-1),(8,14,1),'azul',2,0);[ouro(g,a,b) for a,b in(((-8,-14,-1),(-7,14,1)),((7,-14,-1),(8,14,1)),((-8,13,-1),(8,14,1)),((-8,-14,-1),(8,-13,1)))];caveira(g,0,1,1,2)
    elif n=='escudo_mino':g=G(44,54,30,28);R=12;g.livre((-R,-R,-1),(R,R,1),lambda X,Y,Z:np.hypot(X,Y)<R,lambda X,Y,Z:np.where(((np.hypot(X,Y)>R-1.6)|(abs(np.hypot(X,Y)-6)<.8))[...,None],H(OURO),pix(T('azul'))(X,Y,Z)),var=.04);g.caixa((-2,-4,1),(2,3,3),OURO,METAL);[traco(g,[(s*2,2,2),(s*5,3,2),(s*6,7,2)],1,.7,OUROC,METAL) for s in(-1,1)]
    elif n=='cutelo':haste(g,-6,4);g.livre((-9,3,-1),(3,19,1),lambda X,Y,Z:~((X<-6)&(Y>16))&(np.hypot(X+6,Y-15)>1.2),lambda X,Y,Z:np.where((X<-7)[...,None],H(ACOC),pix(T('aco'))(X,Y,Z)),METAL,var=0);g.caixa((-9,6,-1),(-7,12,1),'#7a2420',modo='pinta',var=.08)
    elif n=='corrente':[g.caixa((-1 if i%2 else -.5,-3-i*3,-.5 if i%2 else -1),(1 if i%2 else .5,-i*3+1,.5 if i%2 else 1),ACO,METAL) for i in range(5)];traco(g,[(0,-15,0),(0,-20,0),(3,-22,0),(5,-19,0)],1,.6,ACO,METAL)
    elif n=='foice':haste(g,-20,34,'madeira',1,(-12,-2,8));caveira(g,0,34,-1,1,0,FV[1]);g.livre((-30,24,-1),(4,46,1),lambda X,Y,Z:(X<2)&(Y<40-(X/26)**2*13+.5)&(Y>36.5-(X/21)**2*13-(X>-3)*1)&(X>-26),lambda X,Y,Z:np.where((Y<38-(X/23)**2*13.5)[...,None],H('#c4d0d8'),H('#3a4048')),METAL,var=.04)
    elif n=='glaive':haste(g,-18,24,'madeira',1,());[ouro(g,(-2,y,-2),(2,y+1,2)) for y in(-17,-4,6,22)];g.livre((-10,23,-1),(5,46,1),lambda X,Y,Z:abs(X-1+((Y-23)/23)**2*7)<1.2+np.sin(np.clip((Y-22)/24,0,1)*3.05)*2.2,lambda X,Y,Z:np.where((X-1+((Y-23)/23)**2*7<0)[...,None],H('#e8eef2'),H('#9fb0bc')),METAL,var=0);g.caixa((-1,24,-1.5),(1,26,1.5),'#a8f0ff',CRISTAL)
    elif n=='arco_e':
        f=lambda y:5-abs(y)**1.7*.062+(3 if abs(y)>17 else 0)
        for y in range(-20,21):z=int(round(f(y)));g.caixa((-1,y,z-1),(1,y+1,z+1),T('casca')[(y//3)%3+1] if abs(y)>2 else T('folha')[2])
        for y in(-15,-9,9,15):z=int(round(f(y)));g.caixa((-2,y,z),(2,y+2,z+2),T('folha')[3])
        g.caixa((0,-19,-4),(1,20,-3),'#efe8d8')
    elif n=='arco_o':
        f=lambda y:5-abs(y)**1.7*.07
        for y in range(-18,19):z=int(round(f(y)));g.caixa((-1,y,z-1),(1,y+1,z+1),M[(y//3)%3] if abs(y)>2 else OSSO[1])
        [mat(g,(-2,y,int(f(y))-1),(2,y+1,int(f(y))+2),'osso') for y in(-14,-7,7,14)];g.caixa((0,-17,-4),(1,18,-3),'#efe8d8')
    elif n=='cajado_galho':
        haste(g,-18,22,'casca',1);[traco(g,[(s*1,20,z),(s*5,25,z*2),(s*5,32,z*2),(s*2,37,0)],1.2,.6,T('casca')[2]) for s in(-1,1) for z in(-1,1)];g.elip((0,29,0),(3.2,3.6,3.2),lambda X,Y,Z:mist('#3cd0a0','#d0ffe8',np.round(acaso(X,Y,Z)*2)/2),LUZ,var=0);[g.elip((x,y,z),(2.4,1.6,2),pix(T('folha'),i),var=0) for i,(x,y,z) in enumerate(((-6,33,1),(6,30,-1),(5,38,0),(-3,22,1),(-5,26,-2),(3,16,1)))]
    elif n=='cajado_gelo':haste(g,-18,24,'ferro',1);[mat(g,(-2,y,-2),(2,y+1,2),'aco',0,0) for y in(-17,-4,6,22)];traco(g,[(1,24,0),(6,28,0),(6,34,0)],1.3,.9,ACOC,METAL,sim=1);[traco(g,[(x*.4,27,0),(x,34+h_,z)],2.2,.5,lambda X,Y,Z:mist('#8edcf0','#f0ffff',np.round(acaso(X,Y,Z)*2)/2),CRISTAL,var=0) for x,z,h_ in((0,0,9),(-5,1,5),(5,-1,5),(-2,-3,6),(2,3,6))]
    elif n=='tridente':haste(g,-18,28,'ferro',1,());[ouro(g,(-2,y,-2),(2,y+2,2)) for y in(-4,24)];g.caixa((-7,29,-1),(7,31,1),ACO,METAL);[g.livre((x-1,30,-1),(x+1,L,1),lambda X,Y,Z,L=L:(Y<L-2)|(abs(X-x)<.9),pix(T('aco')),METAL,var=0) for x,L in((-6,42),(0,46),(6,42))];mat(g,(1,15,-.5),(4,23,.5),'azul',1,0)
    elif n=='estilingue':haste(g,-6,6);traco(g,[(0,5,0),(4,9,0),(4,15,0)],1.3,1.1,M[2],sim=1);[g.caixa((x,13,-1),(x+2,15,2),COUROC) for x in(-5,3)];[bx(g,s,(i,12.5-i*0+0,2+(4-i)*1.6),(i+1,13.5,4+(4-i)*1.6),'#c8302a') for s in(-1,1) for i in range(5)];g.caixa((-1,11.5,9),(1,14,11),'#8b8e94')
    elif n=='faca':g.caixa((-1,-4,-1),(1,1,1),COUROE);ouro(g,(-2,1,-1),(2,2,1));g.livre((-2,2,-1),(2,14,1),lambda X,Y,Z:(X<1.1-(Y>11)*(Y-11)*.9),lambda X,Y,Z:np.where((X>0)[...,None],H('#dfe8ee'),H('#8a96a2')),METAL,var=0)
    elif n=='chave':haste(g,-8,12,'ferro',1);g.livre((-6,10,-1),(6,21,1),lambda X,Y,Z:(np.hypot(X,Y-15)<5.4)&~((abs(X)<2.1)&(Y>14)),pix(T('aco')),METAL,var=0)
    elif n in('frasco','frascao'):
        k=1 if n=='frasco' else 1;y=0 if n=='frasco' else 24
        if y:haste(g,-16,24,'madeira',1);ouro(g,(-2,22,-2),(2,24,2));traco(g,[(2,24,0),(6,29,0),(5,36,0)],1,.8,OURO,METAL,sim=1)
        g.elip((0,y+5,0),(5,5,5),lambda X,Y,Z:np.where((Y<y+6)[...,None],mist('#28b050','#a0ff90',np.round(acaso(X,Y,Z)*2)/2),H('#c8f0d8')),CRISTAL,var=0);g.caixa((-2,y+9,-2),(2,y+13,2),'#d8f4e4',CRISTAL);g.caixa((-1,y+13,-1),(1,y+15,1),COUROC);y or [g.caixa((a,b,c_),(a+2,b+2,c_+2),'#a0ff90',LUZ) for a,b,c_ in((0,17,0),(-2,21,1),(1,25,-1))]
    elif n=='bengala':haste(g,-13,8,'preto',1);ouro(g,(-1,-14,-1),(1,-12,1));ouro(g,(-2,7,-2),(2,9,2));g.elip((0,11,0),(3,3,3),OUROC,METAL);g.caixa((-1,10,2),(1,12,4),RUB,CRISTAL)
    elif n=='saco':g.elip((0,4,0),(6,5,5),pix(T('bege')),var=0);mat(g,(-2,8,-2),(2,11,2),'bege');ouro(g,(-3,8,-3),(3,9,3));[ouro(g,(x,10,z),(x+2,12,z+1)) for x,z in((-3,0),(0,1),(1,-2))];arte(g,[".#.","###","#..","###","..#","###",".#."],-1,8,5,6,{'#':(OURO,METAL)})
    elif n=='machado_t':haste(g,-10,16,'madeira',1,(-6,2));[mat(g,(-2,y,-2),(2,y+1,2),'vermelho') for y in(8,15)];lamina_m(g,-1,12,10,8,'pedra');[g.caixa((x,1,-.5),(x+1,7,.5),c) for x,c in((1,'#ffc21a'),(2,RUB))]
    elif n=='machado_lenha':haste(g,-12,18);mat(g,(-2,12,-1.5),(3,17,1.5),'ferro');lamina_m(g,-1,14.5,8,6)
    elif n=='cajado_vodu':haste(g,-18,24,'madeira',1,(-10,2));mascara(g,(0,30,1),6,9,'#8a5a30');chama(g,(0,38,-1),2.6,8,FV);[g.caixa((x,15+i,-.5),(x+1,23,.5),c) for i,(x,c) in enumerate(((-3,'#ffc21a'),(-2,RUB),(2,'#2cae9a'),(3,'#ffc21a')))]
    elif n=='cetro_rei':haste(g,-18,26,'madeira',1,(-12,-4,4,12));caveira(g,0,29,0,2);[g.caixa((x,34,z-.5),(x+1,34+L,z+.5),c) for x,z,L,c in((-4,0,9,RUB),(-2,1,12,'#ffc21a'),(0,0,14,'#2cae9a'),(2,1,12,'#ffc21a'),(4,0,9,RUB))]
    elif n=='forcadao':return arma2('forcado',o)
    elif n=='cajado_estrela':haste(g,-18,24,'madeira',1,());[ouro(g,(-2,y,-2),(2,y+1,2)) for y in(-17,-4,6,22)];g.livre((-8,24,-1),(8,40,1),lambda X,Y,Z:(np.hypot(X,Y-32)<7.6)&(np.hypot(X-3,Y-33.5)>6),OUROC,METAL);g.livre((-2,29,-1),(6,37,1),lambda X,Y,Z:(abs(X-2)+abs(Y-33)<3.6),'#fff4b0',LUZ,var=0)
    elif n=='fogo_mao':chama(g,(0,1,0),3.2,11)
    elif n=='fogo_maoz':chama(g,(0,1,0),4,14)
    elif n in('raio_v','raio_g'):
        c=FV if n=='raio_v' else FA;g.elip((0,5,0),(2.2,2.2,2.2),c[3],LUZ,var=0)
        for i in range(9):a,b=i*.7,acaso(i,3)*2.6-1.1;p=np.array((0,5,0.));d=np.array((np.cos(a)*np.cos(b),np.sin(b),np.sin(a)*np.cos(b)));L=[p+d*r+(acaso(i,r)-.5)*1.6 for r in(1,3,5,6.5)];traco(g,L,.7,.55,c[2],LUZ,var=0)
    elif n=='luz_folha':g.elip((0,5,0),(3,3,3),'#c8ffd8',LUZ,var=0);[g.elip((x,y,z),(1.8,1.2,1.8),T('folha')[3]) for x,y,z in((-4,2,0),(4,3,1),(0,1,4),(-2,9,-2))]
    elif n=='runas_mao':g.elip((0,4,0),(1.8,1.8,1.8),'#a8ecff',LUZ,var=0);[(pedras(g,(x-2,y-2.5,z-1),(x+2,y+2.5,z+1),T('pedra'),T('pedra')[1],20),g.caixa((x-1,y-1,z),(x+1,y+1,z+1.0),'#8fe4ff',LUZ,'pinta')) for x,y,z in((-6,8,0),(1,12,1),(6,7,0))]
    elif n=='estrela_mao':g.livre((-6,0,-1),(6,14,1),lambda X,Y,Z:(abs(X)+abs(Y-7)<3.4)|(abs(X)<.9)&(abs(Y-7)<6)|(abs(Y-7)<.9)&(abs(X)<6),'#fff0a0',LUZ,var=0)
    elif n=='elmo_mao':caveira(g,0,5,0,2,0,FV[1]);mat(g,(-5,7,-5),(5,13,4),'preto');mat(g,(-4,13,-4),(4,14,3),'preto');mat(g,(-5,1,-5),(-3,8,3),'preto');mat(g,(3,1,-5),(5,8,3),'preto');ouro(g,(-5,8,-5),(5,9,5));[g.caixa((-1,13,z),(1,17-abs(z)*.3,z+2),pix(T('azul')),var=0) for z in range(-6,5,2)]
    elif n=='cristais':[traco(g,[(x*.3,1,0),(x,5+h_,z)],1.8,.6,'#ffd23c',CRISTAL) for x,z,h_ in((0,0,5),(-3,1,2),(3,-1,3),(0,3,1))]
    elif n=='bacia':mat(g,(-5,0,-5),(5,4,5),'madeira')
    return g
def mascara(g,c,w,hh,cor,cores=('#ffc21a','#e23a34','#2cae9a')):   # máscara de madeira pintada
    x,y,z=c;q=pix(T('madeira'));g.livre((x-w,y-hh,z-1),(x+w,y+hh,z+2),lambda X,Y,Z:abs(X-x)<w*(1-.55*np.clip(-(Y-y)/hh,0,1)**1.5),q,var=0);m=lambda a,b,k,t=0:g.caixa((x+a[0],y+a[1],z+1),(x+b[0],y+b[1],z+3),k,t,var=.03)
    for s in(-1,1):
        X=sorted((s*1,s*(w-1)));m((X[0],1),(X[1],4),'#f4ecd8');X=sorted((s*2,s*(w-2)));m((X[0],1.0),(X[1],3),'#14100e');X=sorted((s*1,s*w));m((X[0],4),(X[1],5),cores[1]);X=sorted((s*(w-1),s*w));m((X[0],-1),(X[1],1),cores[2])
    m((-1,-3),(1,4),cores[0]);m((-w*.5,-hh*.62),(w*.5,-hh*.62+2),'#f4ecd8');[m((k,-hh*.62),(k+1,-hh*.62+2),'#14100e') for k in range(int(-w*.5)+1,int(w*.5),2)];m((-w+1,hh-2),(w-1,hh-1),cores[2])
POSES['magia']={k:dict(v) for k,v in POSES['haste'].items()}
POSES['magia']['parado'].update(bracoE=(-26,0,34),anteE=(-64,16,0),armaE=(0,0,0,W));POSES['magia']['anda'].update(bracoE=(-20,0,30),anteE=(-70,12,0),armaE=(0,0,0,W));POSES['magia']['golpe'].update(bracoE=(-92,0,14),anteE=(-14,0,0),armaE=(0,0,0,W))
POSES['punho']=dict(parado={'bracoD':(8,0,-12),'anteD':(-34,0,6),'bracoE':(8,0,12),'anteE':(-34,0,-6),'armaD':(150,0,0,W),'armaE':(150,0,0,W),'pernaD':(0,-9,-4),'canelaD':(4,0,2),'pernaE':(-4,9,4),'canelaE':(6,0,-2),'cabeca':(2,8,0)},anda={'tronco':(10,-6,0),'bracoD':(30,0,-12),'anteD':(-44,0,0),'bracoE':(-34,0,12),'anteE':(-50,0,0),'armaD':(130,0,0,W),'armaE':(60,0,0,W),'pernaD':(-34,0,0),'canelaD':(24,0,0),'pernaE':(28,0,0),'canelaE':(28,0,0),'cabeca':(-6,4,0)},golpe={'tronco':(12,22,0),'bracoD':(-120,0,-16),'anteD':(-30,0,0),'bracoE':(-40,0,20),'anteE':(-60,0,0),'armaD':(40,0,0,W),'armaE':(70,0,0,W),'pernaD':(22,0,-3),'canelaD':(14,0,0),'pernaE':(-36,0,3),'canelaE':(26,0,0),'cabeca':(-8,-14,0)})
POSES['duas']={k:dict(v) for k,v in POSES['punho'].items()}
POSES['tiro']={k:dict(v) for k,v in POSES['haste'].items()}
POSES['tiro']['golpe']={'tronco':(2,-24,0),'bracoD':(-62,20,-8),'anteD':(-50,-20,0),'armaD':(90,0,0,W),'bracoE':(-84,-10,6),'anteE':(-16,-30,0),'pernaD':(16,-20,-3),'canelaD':(8,0,0),'pernaE':(-18,-8,4),'canelaE':(12,0,0),'cabeca':(2,24,0)}
def pessoa(o):
    o['c']=dict(o.get('c',{}));P=corpo(o);P['cabeca']=(cabeca(o),(0,0,0),'pescoco');membros(o,P);F=o['f'];hy=-F['lf']-F['lm']/2
    if o.get('D'):P['armaD']=(golpes.vira_arma(o['D'],arma(o['D'],o)),(0,hy,o.get('Dz',0)),'anteD')
    if o.get('E'):
        esc_='escudo' in o['E'];mao=o['tipo']=='magia';P['armaE']=(golpes.vira_arma(o['E'],arma(o['E'],o)),(1.5,-F['lf'],F['b']+4.4) if esc_ else (0,hy-F['lm']*(.1 if not mao else -.1),F['b']+1 if mao else 0),'anteE')
    if o.get('asas'):
        for s,l in((-1,'D'),(1,'E')):P['asa'+l]=(asa(s,*o['asas']),(s*3,F['q']+F['h']-4,-F['d']-1),'tronco')
    if not o.get('semxale') and not o.get('cp') and o.get('ro') not in('azul',) and o.get('manto')!='azul':xale(P,o,F)
    if o.get('xp'):o['xp'](P,o,F)
    golpes.prepara(P,o);return P
def xale(P,o,F):
    g=G(60,60,50,34);w,d,h=F['w']+1,F['d']+1,F['h'];y=F['q']+F['h'];L=min(h-1,11)
    mat(g,(-w,-1,-d-2),(w,1.0,1),'azul',2,0);mat(g,(-w,-L,-d-2),(w,1,-d-1),'azul',2,0);ouro(g,(-w,-L,-d-2),(w,-L+1,-d-1));[mx(g,s,(w-3,-4,d-1),(w,1,d+.0),'azul',1,0) for s in(-1,1)];[mx(g,s,(w-3,0,-d-1),(w,1,d),'azul',1,0) for s in(-1,1)];[bx(g,s,(w-2.5,-3,d),(w-.5,-1,d+1),OURO,METAL) for s in(-1,1)]
    for z in range(-w,w,4):g.caixa((z,-L-1,-d-2),(z+2,-L,-d-1),AZULE)
    P['xale']=(g,(0,y,0),'tronco')
def asa(s,L,Hh,mem,oss,ponta=None,fur=0):   # asa de morcego: do punho saem os dedos; entre eles a pele faz curva para dentro
    w=G(int(L*2+30)//2*2,int(Hh*2+40),14,int(Hh+14));C=pix(T(mem) if mem in PAL else mem);p=np.array((.36*L,.52*Hh));D=[np.array(q)*(L,Hh) for q in((1.02,.10),(.92,-.62),(.60,-.92),(.26,-.86),(.02,-.42),(0,0),(.0,.12))];an=np.array([np.arctan2(*(q-p)[::-1]) for q in D]);an=np.where(an>pi/2,an-2*pi,an);R=np.array([np.hypot(*(q-p)) for q in D]);k_=np.array((.30,.24,.24,.20,.02,0));o=np.argsort(an);ANG=an[o]
    def fr(X,Y,Z):
        x,y=X*s-p[0],Y-p[1];t=np.arctan2(y,x);t=np.where(t>pi/2,t-2*pi,t);r=np.hypot(x,y);i=np.clip(np.searchsorted(-an,-t,'left')-1,0,len(an)-2);f=np.clip((t-an[i])/(an[i+1]-an[i]),0,1);a_,b_=R[i],R[i+1];g_=an[i]-an[i+1];corda=a_*b_*np.sin(g_)/(a_*np.sin((1-f)*0+f*g_)*1+b_*np.sin((1-f)*g_)+1e-6);return (t<=an[0]+.02)&(t>=an[-1]-.05)&(r<corda*(1-k_[i]*np.sin(pi*f)))
    w.livre((-L-6,-Hh-6,-1),(L+6,Hh,1),lambda X,Y,Z:fr(X,Y,Z)&(Z>0)&(Z<1)&((fur==0)|(acaso(X//2,Y//2,9)>.05*fur)|(Y>0)),lambda X,Y,Z:C(np.floor(X/2),np.floor(Y/2),Z)*(.70+.42*np.clip((Y+Hh)/(1.5*Hh),0,1))[...,None],var=.02)
    o_=T(oss)[2] if oss in PAL else oss;q3=lambda q:(s*q[0],q[1],.5);traco(w,[(0,0,.5),(s*L*.16,Hh*.20,.5),q3(p)],2.3,1.7,o_)
    for q in D[:4]:m=(p+q)/2+np.array((.03*L,.05*Hh));traco(w,[q3(p),q3(m),q3(q)],1.5,.8,o_)
    traco(w,[q3(p),(s*p[0]*1.04,p[1]+Hh*.16,1)],1.3,.6,ponta or OSSO[2]);return w
ASA=dict(parado=dict(asaD=(0,24,-16),asaE=(0,-24,16)),anda=dict(asaD=(0,10,-16),asaE=(0,-10,16)),golpe=dict(asaD=(0,-10,-28),asaE=(0,10,28)))
def rabo(P,F,L=14,r=1.4,cor=None,ponta=None):   # cauda fina com ponta
    g=G(30,50,60,30);z0=0;traco(g,[(0,0,0),(1,-4,-5),(2,-6,-10),(2,-3,-L)],r,r*.55,cor);
    if ponta=='seta':g.livre((-3,-5,-L-6),(6,3,-L+1),lambda X,Y,Z:(abs(X-2)<(Z+L+5)*.7)&(Z<-L)&(Z>-L-5)&(abs(Y+3)<1),cor)
    elif ponta:g.caixa((0,-7,-L-3),(4,-1,-L+1),fio(ponta),var=0)
    P['rabo']=(g,(0,F['q']+1,-F['d']),'tronco')
def grava(nome,cenas,pre='2',extra=None):   # cenas: pose -> lista de (partes, pose, escala, base); as peças da primeira pose valem para todas
    import leve
    k0=next(iter(cenas));r=leve.salva(nome,[(cenas[k0][i][0],{k:L[i][1:] for k,L in cenas.items()}) for i in range(len(cenas[k0]))],extra=extra);print(nome,r[0],'tri',r[1]//1024,'KB')
    m=Malha.__new__(Malha)
    for P,q,E,b in cenas[k0]:_rosto(nome,P,q,E,b)
def _rosto(nome,P,q,E,b):pass
QUAIS=('parado','anda','golpe')
def faz_pessoa(nome,o):
    P=pessoa(o);K,ex=golpes.tudo(P,o);grava(nome,{k:[(P,q,E2*o.get('grande',1),(0,0,0))] for k,q in K.items()},extra=ex)
