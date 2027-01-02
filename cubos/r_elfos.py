from r_mortos import *
CA=T('casca');FO=T('folha')
def ef(**k):return dict(dict(w=5,h=10,d=5,ye=5,nariz=[(2,3,5,1)],orelha=(7,.55,3),sob=1,boca='labio',bc='#b85a58',bochecha=1),**k)
def folhagem(g,c,r,s=0):g.elip(c,r,lambda X,Y,Z:np.stack([H(q) for q in FO])[np.clip((acaso(X,Y,Z)*2.4+np.clip((Y-c[1])/r[1],-1,1)*.8+.8).astype(int),0,3)],var=0);F=g.f.copy();felpa(g,.16,s)
def galhos(h,k=1,luz=None,y=8):
    for s in(-1,1):
        L=[(s*3,y,-1),(s*7*k,y+7*k,-2),(s*10*k,y+15*k,-1),(s*9*k,y+22*k,1)];traco(h,L,1.5,.7,CA[2]);traco(h,[(s*6*k,y+6*k,-2),(s*12*k,y+9*k,2)],1,.6,CA[2]);traco(h,[(s*9*k,y+12*k,-1),(s*15*k,y+17*k,0)],1,.6,CA[2])
        for i,(x,yy,z) in enumerate(((12,10,2),(15,18,0),(9,23,1),(7,9,-2),(10,16,-1))):h.elip((s*x*k,y+yy*k,z),(2.1,1.5,1.7),FO[1+i%3]);luz and i%2==0 and h.caixa((s*x*k-1,y+yy*k+1.6,z-1),(s*x*k+1,y+yy*k+3.6,z+1),luz,LUZ,var=0)
def folhaco(g,F,Y):   # peitoral de folhas de prata
    d=F['d'];[g.livre((x-3,Y(4),d),(x+3,Y(12),d+2),lambda X,Y_,Z,x=x:abs(X-x)<2.4*np.sin(np.clip((Y_-Y(4))/(Y(12)-Y(4)),0,1)*3.0),ACOC,METAL) for x in(-2.6,2.6,0)];g.caixa((-1,Y(11),d+1),(1,Y(13),d+3),ESM,CRISTAL)
def saia_prata(g,F,Y):[g.livre((x-2,F['q']-6,F['d']+1),(x+2,F['q'],F['d']+3),lambda X,Y_,Z,x=x:abs(X-x)<1.8*np.clip((Y_-F['q']+6)/3,0,1),ACOC,METAL) for x in(-5,5)]
SYL=dict(f='elfo',pele='elfo',tr='verdeesc',cor='marrom',laco=0,cinto=('couro','esm'),sa=('verdeesc',4),mg='verdeesc',an='couro',mo='couro',om='aco',ca='marrom',bo='couro',cp='azul',cpy=12)
ELFOS=dict(
 lamina=A(f='elfo',pele='elfo',tr='verdeesc',cor='marrom',laco=0,x=lambda g,F,Y:(folhaco(g,F,Y),saia_prata(g,F,Y)),cinto=('couro','esm'),sa=('roxo',7),tanga=('azul',9,None),tw=2,mg='verdeesc',an='couro',mo='couro',om='aco',ca='verdeesc',bo='couro',D='glaive',tipo='haste',c=ef(cab=('branco','longo',9),ch=[('tiara',ACO,'#9fe6ff')],olho='#8a6ad8',sobc='#c4c6c6',boca='seria')),
 arqueira=A(f='elfo',pele='elfov',tr='verde',cor='marrom',manto='folha',cinto=('couro','esm'),sa=('verde',6),mg='verde',mangac=1,an='couro',mo='pele',ca='bege',bo='couro',D='flecha',E='arco_e',tipo='arco',bolsa=(-1,),tanga=('azul',5,None),tw=2,c=ef(cab=('ruivo','longo',5),ch=[('folhas',)],olho='#4fc05a',pint=('risco','#3a8442'),orelha=(8,.3,3),boca='sorriso')),
 druida=A(f=dict(FIS['elfo'],w=6,b=3),pele='elfo',ro='verdeesc',ro2='verde',manto='folha',cinto=('couro','esm'),tanga=('creme',9,None),mg='verde',an='verde',boca_manga=1,mo='pele',D='cajado_galho',E='luz_folha',tipo='magia',c=ef(cab=('castanho','longo',4),barba=('castanho','longa',7),to='brilho',olho='#b0ffc0',nariz=[(2,3,6,2)],sob=3,boca='linha',x=lambda h:galhos(h,.6))),
 cacadora=dict(SYL,tipo='montado',D='flecha',E='arco_e',x=folhaco,grande=1.0,c=ef(cab=('gelo','longo',8),ch=[('tiara',OURO,'#9fe6ff')],olho='#3a9ad8',cic=-1,sobc='#94d8ec',orelha=(8,.7,3))))
CERN=A(f=dict(FIS['orc'],w=6,b=3,h=15,q=14,cz=1),pele='elfov',forte=1,manto='folha',cinto=('couro','esm'),sa=('folha',3),munheca='couro',D='cajado_galho',E='luz_folha',tipo='magia',colar=1,c=ef(cab=('laranja','longo',6),barba=('laranja','longa',8),to='brilho',olho='#b0ffc0',nariz=[(4,3,5,2)],sob=3,boca='linha',orelha=(6,-.3,4),x=lambda h:galhos(h,.95,'#c8ffd8')))
def wisp():
    P={};g=G(60,80,60,40);g.elip((0,0,0),(8,8,8),lambda X,Y,Z:mist('#58c8f0','#f0ffff',np.round(np.clip(acaso(X,Y,Z)*.6+(Y+8)/26,0,1)*3)/3),LUZ,var=0);[g.livre((-9,-9,-9),(9,9,9),lambda X,Y,Z,a=a:(abs(np.hypot(X,Y,)-8.4)<.7)&(abs(Z+a)<1) if a else (abs(np.hypot(Z,Y)-8.4)<.7)&(abs(X)<1),'#e8ffff',LUZ,var=0) for a in(0,.01)]
    for i in range(6):
        a=i*pi/3+pi/6;ca,sa=np.cos(a),np.sin(a);0
        for t in np.linspace(0,1,16):r=5+13*t;y=-10+t**1.7*(11+(i%2)*7);w_=3.6*np.sin(np.clip(t,0.05,1)*2.9);n=np.array((-sa,ca));[g.caixa((ca*r+n[0]*q-.8,y-.8,sa*r+n[1]*q-.8),(ca*r+n[0]*q+.8,y+.8,sa*r+n[1]*q+.8),FO[1 if abs(q)>w_*.5 else 2],var=.08,modo='novo') for q in np.arange(-w_,w_+.1,1)]
    [traco(g,[(np.cos(a)*4,-8,np.sin(a)*4),(np.cos(a+.6)*5,-16,np.sin(a+.6)*5),(np.cos(a+1.4)*2,-28-i%3*4,np.sin(a+1.4)*2)],1,.5,'#a8ecff',LUZ) for i,a in enumerate(np.arange(0,2*pi,pi/4))];mat(g,(-4,-10,-4),(4,-8,4),'azul',1,0)
    [g.caixa((x,y,z),(x+2,y+2,z+2),c,LUZ,var=0) for x,y,z,c in((-20,12,4),(18,20,-2),(16,-12,8),(-14,-18,6),(4,24,0)) for c in(('#c8ff9a'),)] if 0 else [g.caixa((x,y,z),(x+2,y+2,z+2),c,LUZ,var=0) for x,y,z,c in((-20,12,4,'#c8ff9a'),(18,20,-2,'#a8ecff'),(16,-12,8,'#c8ff9a'),(-14,-18,6,'#a8ecff'),(4,24,0,'#ffe89a'))]
    P['tronco']=(g,(0,0,0),None);return P
def felino(pl,pn,olho,cl,time=1):return dict(W=5,H=9,L=16,Q=13,r=2,pl=pl,ombro=1,corcova=1,pesc=(4,7,4),cara=lambda:cara_fera(pl,w=5,hh=8,d=4,foc=(3,-3,1,3),olho=olho,luz=1,ore=(3,3),nariz=pn,claro=cl,x=lambda h:[bx(h,s,(3+i*1.5,-1+q,7.5),(4.5+i*1.5,-.4+q,8.1),'#f0f0f0') for s in(-1,1) for i in range(3) for q in(-1,0.6)]),rabo=lambda:rabo_fino(pl,20,None),x=(lambda g:(mat(g,(-6,14,-9),(6,24,1),'azul',2,0),ouro(g,(-6,14,-9),(6,15,1)),ouro(g,(-6,14,-9),(6,24,-8)),ouro(g,(-6,14,0),(6,24,1)),[bx(g,s,(6,16-i%2,3+i*2),(8,22-i%2,5+i*2),ACOC,METAL) for s in(-1,1) for i in range(3)])),xpesc=lambda n:(mat(n,(-5,1,-5),(5,4,5),'couro'),ouro(n,(-1,0,5),(1,3,6)),n.caixa((-1,-2,5),(1,0,7),'#9fe6ff',CRISTAL)))
PANT=felino(PAL['pelop'],'#0c0e12','#4fe0ff',('#30363f','#454c57','#59616d'));PANB=felino(PAL['pelob'],'#c87a7a','#4fc0ff',None)
def cervo_cara(gal=1):
    pl=PAL['couroclaro'];h=G(90,120,70,30);bloco(h,(-4,-3,-4),(4,5,4),pl,0,0);bloco(h,(-3,-3,4),(3,2,10),pl,0,0,2);bloco(h,(-2,-3,8),(2,1,12),PAL['creme'],0,0,3);h.caixa((-1,-1,11),(1,1,13),'#1a1412')
    for s in(-1,1):bx(h,s,(3.4,1,1),(4.6,3,3),'#7cf0ff',LUZ,var=0);bx(h,s,(4,2,-3),(9,4,-1),pl[2]);bx(h,s,(5,2.6,-2),(8,3.6,-1),'#e0b0a0',modo='pinta')
    gal and galhos(h,gal,'#a8ecff',4);return h
def cervo_corpo(g):
    f=pix(PAL['creme']);franja(g,(-7,20,-15),(7,31,6),'folha',5,2);[g.caixa((s*7-.0 if s>0 else -7.9,y,z),(s*7+.9 if s>0 else -7,y+1.5,z+1.5),PAL['creme'][3]) for s in(-1,1) for y,z in((17,-10),(19,-4),(16,2),(18,7),(15,-13))]
CERVO=dict(W=6,H=13,L=16,Q=20,r=2,pl=PAL['couroclaro'],ombro=1,corcova=2,ventre=PAL['creme'],casco=1,pesc=(4,15,4),cara=lambda:cervo_cara(1.15),rabo=lambda:rabo_peludo(PAL['creme'],6,2.6),x=cervo_corpo,xpesc=lambda n:(franja(n,(-5,-8,-3),(5,11,7),'pelob',5,2),[n.caixa((x,1-abs(x)*-.4,7),(x+1,2.4-abs(x)*-.4,8),ACOC,METAL) for x in range(-4,5,2)],n.caixa((-1,-2,7),(1,1,9),'#9fe6ff',CRISTAL),mat(n,(-5,8,-5),(5,10,5),'azul',1,0)),xpata=lambda k,i,h:franja(k,(-3,-h+2,-3),(3,-h+9,4),'pelob',3,i))
def ent():
    P={};f=lambda X,Y,Z:np.stack([H(q) for q in CA])[np.clip((acaso(np.floor(X+np.sin(Y*.4)),np.floor(Z),2)*2.6+acaso(X,np.floor(Y/3),Z)*1.6).astype(int),0,3)];mus=lambda g,c,r:g.elip(c,r,lambda X,Y,Z:pix(FO)(X,Y,Z),modo='novo',var=0)
    g=G(80,90,70,8);g.torno((0,0),(12,18,26,38,44),(11,9.5,10.5,12.5,9),f,var=0);g.livre((-14,30,-13),(14,44,13),lambda X,Y,Z:np.hypot(X,Z)<14,f,modo='pinta',var=0)
    for s in(-1,1):bx(g,s,(2,33,8),(6,37,15),0,modo='-') if 0 else None;bx(g,s,(2,33,11),(6,37,13.4),'#120c08',var=0);bx(g,s,(3,34,12),(5,36,14),'#c8ff6a',LUZ,var=0);bx(g,s,(1,37,11),(8,39,15),CA[0])
    g.caixa((-2,28,12),(2,35,16),CA[3],var=.08);g.caixa((-1.5,26,12),(1.5,29,15),CA[2]);g.caixa((-5,22,9),(5,24,12.6),'#120c08',var=0);franja(g,(-6,14,9),(6,22,14),'folha',6,1);[mus(g,c,r) for c,r in(((-9,42,0),(7,4,7)),((9,42,2),(7,4,7)),((-8,16,6),(3,4,3)),((9,24,-6),(3,5,4)))]
    g.livre((-13,17,-13),(13,33,13),lambda X,Y,Z:(abs(Y-24-X*.45)<1.8)&(np.hypot(X,Z)<12.6),pix(T('azul')),var=0);folhagem(g,(0,52,-1),(17,9,15));[folhagem(g,c,r,i) for i,(c,r) in enumerate((((-13,48,3),(8,6,8)),((13,49,-2),(9,6,8)),((2,59,-2),(10,6,9))))];P['tronco']=(g,(0,14,0),None)
    for s,l in((-1,'D'),(1,'E')):
        a=G(40,60,40,40);a.cap((0,1,0),(s*2,-14,0),5,4,f,var=0);folhagem(a,(s*1,3,0),(7,5,7),3);b=G(50,60,50,40);b.cap((0,1,0),(0,-13,1),4,5.2,f,var=0);[traco(b,[(x,-14,z),(x*1.5,-19,z*1.4),(x*1.3,-23,z*1.8)],2,.9,CA[2]) for x,z in((-3,2),(0,4),(3,2),(s*-4,-1))];mus(b,(s*3,-6,0),(3,4,4));P['braco'+l]=(a,(s*14,38,0),'tronco');P['ante'+l]=(b,(s*2,-14,0),'braco'+l)
        c=G(40,50,40,30);c.cap((0,2,0),(0,-9,0),6,5.4,f,var=0);[traco(c,[(x*.5,-9,z*.5),(x*1.1,-13,z*1.1),(x*1.6,-14,z*1.6)],2.4,1.2,CA[1]) for x,z in((-4,3),(0,6),(4,3),(-4,-4),(4,-4))];P['perna'+l]=(c,(s*7,14,0),None)
    return P
ENTQ=dict(parado={'bracoD':(4,0,-14),'anteD':(-22,0,4),'bracoE':(4,0,14),'anteE':(-22,0,-4)},anda={'tronco':(6,-6,0),'bracoD':(30,0,-14),'anteD':(-30,0,0),'bracoE':(-34,0,14),'anteE':(-34,0,0),'pernaD':(-26,0,0),'pernaE':(24,0,0)},golpe={'tronco':(12,14,0),'bracoD':(-140,0,-18),'anteD':(-24,0,0),'bracoE':(-120,0,18),'anteE':(-30,0,0),'pernaD':(14,0,-3),'pernaE':(-20,0,3)})
def asa_fada(s):   # asa de borboleta: duas pétalas com nervuras claras
    w=G(100,110,10,50);C=[H(q) for q in('#6a2a86','#9a3aa8','#d858b8','#ffa8dc')]
    def d(X,Y):x=X*s;a=np.hypot((x-16)/19,(Y-14-x*.35)/15);b=np.hypot((x-12)/14,(Y+10)/12);return np.minimum(a,b),np.where(a<b,np.arctan2(Y+2,x+4),np.arctan2(Y-3,x+3))
    def cor(X,Y,Z):k,an=d(X,Y);c=np.stack(C)[np.clip((3.4-k*3.2+acaso(X//2,Y//2)*.8).astype(int),0,3)];c=np.where((abs((an*7)%1-.5)<.10)[...,None],H('#ffd8f4'),c);return np.where((k>.90)[...,None],H('#fff0fa'),np.where(((k>.72)&(k<.84)&(np.sin(an*16)>.55))[...,None],H('#7cf0d8'),c))
    w.livre((-46,-30,-.6),(46,46,.6),lambda X,Y,Z:(X*s>0)&(d(X,Y)[0]<1),cor,CRISTAL if 0 else 0,var=.03);return w
def fada():
    pl=('#4a1c66','#642a84','#763696','#a05cc0');return dragao(dict(pl=pl,ventre=('#c89ab0','#e0b8c8','#e8c4d2','#f8e0e8'),W=5,H=9,L=9,Q=8,r=2,pesc=(4,3,4),cauda=(6,3.4,4),esp='#ff9ae0',cara=lambda:cara_dragao(pl,('#c89ab0','#e0b8c8','#f8e0e8'),4,6,'#ffe85a',('#f4d8c0',.8),cri='#ff7ad0'),asa=asa_fada,x=lambda g:(mat(g,(-6,10,-3),(6,18,2),'azul',1,0),ouro(g,(-6,10,-3),(6,11,2))),ponta=lambda n,z:folhagem(n,(0,0,z-1),(3,3,3)) if 0 else n.elip((0,0,z-1),(2.6,2.6,2.6),'#ff9ae0',LUZ)))
def aurithil():
    pl=('#125a30','#1c7a40','#268c4c','#4cb46c');return dragao(dict(pl=pl,ventre=('#b8a860','#d4c67e','#e0d490','#f4ecb8'),W=8,H=14,L=16,Q=14,r=3,pesc=(5,5,6),cauda=(8,5.4,6),esp='#ffd873',cara=lambda:cara_dragao(pl,('#d4c67e','#e0d490','#f4ecb8'),6,11,'#ffe23a',('#e8dcb0',1.5),cri='#ffd873'),asa=lambda s:asa(s,54,40,('#14663a','#1c7e48','#249056','#48b87c'),pl[2]),xpesc=lambda n:(ouro(n,(-6,-6,1),(6,6,4)),n.caixa((-2,-7,1),(2,-5,4),'#9fe6ff',CRISTAL)),x=lambda g:(mat(g,(-10,14,-7),(10,30,3),'azul',1,0),ouro(g,(-10,14,-7),(10,15,3)),ouro(g,(-10,14,-7),(10,30,-6)),ouro(g,(-10,14,2),(10,30,3)))))
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]:
        if n in("guardabosque", "cacadora", "dragao"):import herois,h_elfos;herois.HEROIS[n]();continue   # os heróis ficam em h_elfos.py
        if n in ELFOS and n!='cacadora':faz_pessoa(n,ELFOS[n])
        if n=='wisp':grava(n,{ps:[(wisp(),dict(tronco=(t,a,0)),E2*.8,(0,0,0))] for ps,t,a in(('parado',0,0),('anda',16,20),('golpe',-14,50))})
        if n=='pantera':faz_fera(n,PANT,None,E2*1.12)
        if n=='cacadora':faz_fera(n,PANB,ELFOS[n],E2*1.2,E2*1.0,24)
        if n=='cervo':faz_fera(n,CERVO,None,E2*1.12,q={k:dict(v,pesc=(v['pesc'][0]-14,0,0),cara=(v['cara'][0]+10,0,0)) for k,v in FER.items()})
        if n=='ent':maquina(n,ent(),ENTQ,E2*1.15)
        if n=='fada':faz_fera(n,dict(P=fada()),None,E2*1.0,q=DRG)
        if n=='dragao':faz_fera(n,dict(P=aurithil()),None,E2*1.2,q=DRG)
        if n=='guardabosque':
            B=fera(CERVO);B.pop('pesc');B.pop('cara');R=pessoa(CERN);[R.pop(q+l) for q in('perna','canela') for l in 'DE'];C={}
            Q,ex=golpes.tudo(R,CERN)
            for ps in Q:b=ps if ps in('parado','anda') else 'parado';t=-min(0,FER[b].get('tronco',(0,0,0))[0]);C[ps]=[(B,FER[b],E2*1.08,(0,0,0)),(R,{k:v for k,v in Q[ps].items() if 'perna' not in k and 'canela' not in k},E2*1.08,(0,(17+t*.35)*E2*1.08,11*E2*1.08))]
            grava(n,C,extra=ex)
