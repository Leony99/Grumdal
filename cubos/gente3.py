# Estilo 3 (cubos grandes de canto arredondado): monta as mesmas fichas
from estilo3 import *
from fichas import *
import gente2,sys
V=.03
def cr(n):return PAL[n][2] if n!='malha' else ACOE
def mt(n):return METAL if n in METAIS or n=='malha' else 0
def fio3(cor):L=PELO[cor];return lambda X,Y,Z:np.stack([H(q) for q in L[1:]])[(acaso(X,Z,2+np.floor(Y/3))*2.99).astype(int)]
def pt(g):
    def c(a,b,q,t=None,m='+',v=V):
        if isinstance(q,str) and q[0]!='#':t=mt(q) if t is None else t;q=cr(q)
        g.caixa(a,b,q,t or 0,m,v)
    return c
def corpo3(o):
    P={};g=G(26,26,24,3);c=pt(g);O='ouro'
    if o.get('ro'):
        n=o['ro'];c((-5,1,-3),(5,4,4),n);c((-4,4,-3),(4,7,4),n);c((-4,7,-2),(4,14,3),n);c((-5,1,-3),(5,2,4),O);c((-4,0,1),(-1,1,5),'couro');c((1,0,1),(4,1,5),'couro')
        if o.get('es'):c((-2,2,4),(2,8,5),o['es'][0]);c((-2,1,4),(2,2,5),O);c((-1,3,4),(1,7,5),'#ffd873',METAL);c((-2,5,4),(2,6,5),'#ffd873',METAL)
    else:c((-4,8,-2),(4,14,3),o['tr'])
    if o.get('co'):n=o['co'];c((-5,8,-3),(5,14,-2),n);[c((min(s*1,s*5),8,-3),(max(s*1,s*5),14,4),n) for s in(-1,1)];c((-1,8,3),(1,14,4),o['tr'],None,'-')
    if o.get('cor'):c((-5,8,-3),(5,12,4),o['cor']);[c((x,y,3),(x+1,y+1,4),'#ecd9ae') for x,y in((-1,9),(0,10),(-1,11))]
    if o.get('ta'):n=o['ta'][0];c((-3,8,3),(3,14,4),'aco');c((-2,8,3),(2,14,4),n);c((-2,8,-3),(2,14,-2),n);c((-1,10,3),(1,12,4),O);c((-2,12,3),(-1,13,4),O);c((1,12,3),(2,13,4),O)
    if o.get('pe'):
        n=o['pe'];c((-4,11,3),(4,14,4),n);c((-4,8,-3),(4,14,-2),n);c((-4,8,3),(4,10,4),'acoesc' if n!='ouro' else 'aco');c((-4,10,3),(4,11,4),O)
        if n!='ouro':c((-1,11,3),(1,14,4),O)
        if o.get('nucleo'):c((-2,10,3),(2,14,5),O);c((-1,11,3),(1,13,5.0),'#8fe0ff',CRISTAL,v=0)
    c((-5,7,-3),(5,8,4),o['cinto'][0]) if not o.get('ro') else c((-5,7,-3),(5,8,4),o['cinto'][0])
    if o['cinto'][1]:c((-1,7,4),(1,8,5),O if o['cinto'][1]=='rubi' else 'aco')
    if not o.get('ro'):
        n,L=o['sa'];b=O if n!='creme' or o.get('pe') else 'couroclaro';c((-5,5,-3),(5,7,4),n);c((-5,5,-3),(5,6,4),b);c((-4,5,-2),(4,7,3),n,None,'-')
        if o.get('av'):c((-2,4,3),(2,8,5),o['av'])
        if o.get('ta2'):c((-2,3,3),(2,7,5),o['ta2']);c((-2,3,3),(2,4,5),O);c((-1,5,4),(1,6,5),O)
    if o.get('ma'):n=o['ma'];c((-5,12,-3),(5,14,4),n);c((-4,14,-3),(4,15,3),n);c((-5,11,-3),(5,12,4),O)
    if o.get('gola'):g.livre((-6,13,-4),(6,16,5),lambda X,Y,Z:((abs(X)>3)|(Z<-2))&(Y<14+acaso(X,Z)*2.2),lambda X,Y,Z:mist('#a5a298','#dedbd2',acaso(X,Y,Z)),var=0)
    if o.get('cp'):n=o['cp'];c((-5,2,-5),(5,12,-4),n);c((-5,2,-5),(5,3,-4),O);c((-4,12,-4),(4,14,-3),n)
    if o.get('aljava'):q=G(8,16,8,6);k=pt(q);k((-1,-4,-1),(1,3,1),'couro');k((-1,2,-1),(1,3,1),'couroclaro');[k((x,3,z),(x+1,5,z+1),cc) for x,z,cc in((-1,-1,'#f4f1ea'),(0,0,'#e0483c'),(-1,0,'#e0483c'),(0,-1,'#f4f1ea'))];P['aljava']=(q,(1,11.5,-4.2),'tronco')
    P['tronco']=(g,(0,8,0),None);P['pescoco']=(G(2,2,2),(0,14.6 if o.get('ma') else 14,0),'tronco');return P
def cabeca3(o):
    h=G(22,34,22,10);c=pt(h);pl=PELES[o['pele']];ch=o.get('chapeu');O='ouro';p2=mist(pl[2],PELE,.35)
    if ch=='titan':
        c((-4,-1,-4),(4,8,4),'aco');c((-5,0,-4),(5,4,5),'acoesc');c((-4,4,3),(4,6,5),'#12151c',0,v=0);[c((min(s*1,s*3),4,3),(max(s*1,s*3),6,4.99),'#a8ecff',LUZ,v=0) for s in(-1,1)];c((-5,6,-5),(5,7,5),O);c((-4,7,-4),(4,9,4),'aco');c((-1,0,4),(1,9,5),O);c((-1,8,-4),(1,10,4),O)
        [c((x,y,4),(x+1,y+1,5),'#12151c',0,v=0) for x in(-3,2) for y in(1,2)]
        for s in(-1,1):[c((min(s*x,s*(x+1)),y,-1),(max(s*x,s*(x+1)),y+l,1),q,0) for x,y,l,q in((5,6,3,'#f0be4c'),(6,8,3,'#ffd86e'),(7,10,3,'#f0be4c'))]
        return h
    c((-4,0,-3),(4,7,4),p2)
    if ch=='fechado':
        c((-5,-1,-4),(5,8,4),'aco');c((-4,-1,3),(4,8,5),'aco');c((-4,4,4),(4,5,5),'#12151c',0,v=0);c((-5,5,-4),(5,6,5),O);c((-1,0,4),(1,4,5),O);[c((x,y,4),(x+1,y+1,5),'#12151c',0,v=0) for x in(-3,2) for y in(1,2)];c((-4,8,-3),(4,9,4),'aco');c((-1,9,-1),(1,11,3),AZUL);c((-1,9,-4),(1,12,-1),AZULC);c((-1,7,-6),(1,11,-4),AZUL);return h
    def px(x0,x1,y0,y1,q,l=(1,-1)):
        for s in l:a,b=sorted((s*x0,s*x1));h.caixa((a,y0,3),(b,y1,4),q,0,'pinta',var=0)
    cc=PELO[(o.get('cab') or('castanho',))[0]][1];dois=ch!='elmo';px(2,3,3,5,'#ffffff');px(1,2,3,5,o['olho']);px(3,4,2,3,mist(p2,'#f07858',.35))
    if dois:px(1,4 if o.get('sob',1)>1 else 3,5,6,cc if cc!=PELO['branco'][1] else '#c9cccc')
    bo=o.get('boca');px(0,1,1,2,'#a85640')
    if bo=='sorriso':px(1,2,1,2,'#a85640',(1,));px(1,2,2,3,'#a85640',(1,)) if 0 else None
    if o.get('cic'):px(3,4,3,6,'#e9b9a0',(o['cic'],))
    w,al,pr=o['nariz'];c((-w//2 if w>2 else -1,2,4),(w//2 if w>2 else 1,3,5),mist(pl[3],PELEC,.3)) if o.get('barba') or w>2 else None
    ca,ba=o.get('cab'),o.get('barba')
    if ca and ch!='capuz':
        F=fio3(ca[0]);c((-5,6,-4),(5,8,5),F);c((-4,8,-3),(4,9,4),F);c((-5,1,-4),(5,7,0),F,0,'novo');c((-5,3,0),(5,7,2),F,0,'novo');c((-3,6,4),(-1,7,5),F,0,'-');c((2,6,4),(3,7,5),F,0,'-')
    if ch=='capuz':
        F=fio3(ca[0]);c((-4,6,3),(4,7,4),F);px(3,4,5,6,cc);h.livre((-5,-1,-5),(5,9,5),lambda X,Y,Z:((abs(X)>4)|(Y>7)|(Z<-3)),lambda X,Y,Z:mist(AZUL,AZULC,acaso(X,Y,Z)*.3),var=.02);h.livre((-5,-1,4),(5,9,5),lambda X,Y,Z:(abs(X)>4)|(Y>7),AZUL,var=V);h.livre((-5,-1,4),(5,8,5),lambda X,Y,Z:(abs(X)>4)|(Y>7),OURO,METAL,var=V);c((-4,9,-4),(4,10,3),'azul');c((-3,7,-7),(3,9,-5),'azul');[c((x,8,4),(x+1,9,5),O,None,'-') for x in(-5,4)]
    if ba:
        F=fio3(ba[0]);c((-5,0,-1),(5,3,3),F,0,'novo');c((-4,-1,3),(4,1,5),F);c((-4,1,4),(-1,2,5),F);c((1,1,4),(4,2,5),F);c((-4,2,4),(-3,3,5),F);c((3,2,4),(4,3,5),F);c((-3,2,4),(-1,3,4.99),F);c((1,2,4),(3,3,4.99),F);px(0,1,1,2,'#a85640')
        if ba[1]!='curta':c((-3,-2,2),(3,-1,5),F)
        if ba[1]=='longa':c((-2,-5,3),(2,-2,5),F);c((-1,-7,3),(1,-5,5),F)
    if ch=='palha':F=lambda X,Y,Z:np.stack([H(q) for q in PAL['palha'][1:]])[(acaso(np.maximum(abs(X),abs(Z)),np.floor((X+Z)/2))*2.99).astype(int)];h.livre((-8,7,-8),(8,8,8),lambda X,Y,Z:abs(X)+abs(Z)<12.1,F,var=V);c((-4,8,-4),(4,10,4),F);c((-3,10,-3),(3,11,3),F);c((-4,8,-4),(4,9,4),'#d23a30',0,'pinta')
    if ch=='elmo':
        c((-5,-1,-4),(5,8,3),'acoesc',None,'novo');c((-5,5,-4),(5,8,5),'aco');c((-4,8,-3),(4,9,4),'aco');c((-5,5,-4),(5,6,5),O);c((-1,8,-4),(1,9,5),O);c((-1,6,4),(1,8,5),O);c((-1,9,-1),(1,12,2),AZUL);c((-1,10,-4),(1,13,-1),AZULC);c((-1,8,-6),(1,12,-4),AZUL)
    return h
def membros3(o,P):
    for s,l in((-1,'D'),(1,'E')):
        a=G(14,18,14,12);c=pt(a);O='ouro';c((-1,-3,-1),(2,1,2),o['mg']);om=o.get('om') or(o.get('ma') and 'ma')
        if om=='ma':c((-2,-1,-2),(3,1,3),o['ma']);c((-1,1,-1),(2,2,2),o['ma']);c((-2,-1,-2),(3,0,3),O)
        elif om:c((-2,-1,-2),(3,2,3),om);c((-2,-1,-2),(3,0,3),O);c((0,2,0),(1,3,1),RUBI,CRISTAL);[c((x,1,z),(x+1,2,z+1),om,None,'-') for x in(-2,2) for z in(-2,2)]
        b=G(14,18,14,12);c=pt(b);n=o['an'];pe=mist(PELES[o['pele']][2],PELE,.35)
        if n=='pele':c((-1,-3,-1),(2,0,2),pe);c((-1,-1,-1),(2,0,2),o['mg'])
        else:
            c((-1,-3,-1),(2,0,2),n)
            if mt(n):c((-1,-3,-1),(2,-2,2),O)
            elif n=='couro':c((-1,-2,-1),(2,-1,2),'couroclaro')
        if o.get('boca_manga'):c((-2,-4,-2),(3,-2,3),n);c((-2,-4,-2),(3,-3,3),O)
        c((-1,-5 if not o.get('boca_manga') else -6,-1),(2,-3 if not o.get('boca_manga') else -4,2),pe if o['mo']=='pele' else o['mo'],0);P['braco'+l]=(a,(s*5.9-.5,12.2,0),'tronco');P['ante'+l]=(b,(0,-3,0),'braco'+l)
        if o.get('ro'):continue
        k=G(12,16,14,10);c=pt(k);bt=o['bo'];x0,x1=(-2,1) if s<0 else(-1,2);c((x0,-4,-1),(x1,1,2),o['ca'])
        if mt(bt):c((x0,-4,-1),(x1,-1,2),bt);c((x0,-2,-1),(x1,-1,2),O);c((x0,-5,-1),(x1,-3,4),bt);c((x0,-5,-1),(x1,-4,4),'couro')
        else:c((x0,-4,-1),(x1,-1,2),bt);c((x0,-2,-1),(x1,-1,2),'couroclaro');c((x0,-5,-1),(x1,-3,4),bt);c((x0,-5,-1),(x1,-4,4),'#3a2416',0)
        P['perna'+l]=(k,(s*2.6,5,0),None)
def arma3(n,o):
    g=G(26,56,16,20);c=pt(g);O='ouro';M_='madeira'
    if n=='espada':c((0,-2,0),(1,1,1),'couro');c((0,-3,0),(1,-2,1),O);c((-2,1,0),(3,2,1),O);c((0,1,0),(1,2,1),RUBI,CRISTAL);c((-1,2,0),(2,9,1),'aco');c((0,2,0),(1,10,1),ACOC,METAL)
    elif n=='forcado':c((0,-8,0),(1,12,1),M_);c((-2,12,0),(3,13,1),'acoesc');[c((x,13,0),(x+1,17,1),'aco') for x in(-2,0,2)];c((0,11,0),(1,12,1),O)
    elif n=='cajado_sol':
        c((0,-8,0),(1,12,1),M_);[c((0,y,0),(1,y+1,1),O) for y in(-9,3,11)];g.livre((-3,12,0),(4,19,1),lambda X,Y,Z:(np.hypot(X-.5,Y-15.5)<3.3)&(np.hypot(X-.5,Y-15.5)>1.9),OURO,METAL,var=V);g.livre((-2,13,0),(3,18,1),lambda X,Y,Z:np.hypot(X-.5,Y-15.5)<1.9,'#fff0b8',LUZ,var=0);[c((x,y,0),(x+1,y+1,1),O) for x,y in((0,19),(-4,15),(4,15),(-3,18),(3,18),(-3,12),(3,12))]
    elif n in('martelo','martelo_g'):
        c((0,-5,0),(1,3,1),M_);c((0,-6,0),(1,-5,1),O);w,d=(4,2) if n=='martelo' else(4,2);c((-3,3,-1),(4,7,2),'acoesc');c((-4,3,-1),(-2,7,2),O);c((3,3,-1),(5,7,2),O);[c((0,4,z),(1,6,z+1),'#ffe27a' if n=='martelo' else '#8fdcff',CRISTAL,v=0) for z in(-1,1)]
    elif n=='lanca':
        c((0,-7,0),(1,9,1),M_);c((-1,2,-1),(2,3,2),O);g.caixa((0,9,0),(1,23,1),lambda X,Y,Z:mist('#f4f1ea',AZUL,((np.floor(Y)%4)<2)*1.),var=V);c((0,23,0),(1,26,1),ACOC,METAL);c((0,22,0),(1,23,1),O);[c((1,y,0),(1+w,y+1,1),AZUL) for y,w in((21,4),(20,5),(19,5),(18,4))]
    elif n=='estandarte':c((0,-8,0),(1,28,1),M_);c((0,28,0),(1,30,1),'#ffd860',METAL);c((-4,26,0),(5,27,1),O);c((-4,14,1),(5,26,2),AZUL);[c((x,14,1),(x+1,26,2),O) for x in(-4,4)];c((-3,13,1),(4,14,2),O);c((-1,12,1),(2,13,2),O);[c((x,y,1),(x+1,y+1,2),'#ffd860',METAL,'pinta') for y,l in((23,(-2,0,2)),(22,(-2,-1,0,1,2)),(21,(-2,0,2)),(20,(-2,-1,0,1,2)),(19,(-1,1)),(18,(-1,0,1)),(17,(0,))) for x in l]
    elif n=='flecha':c((0,-2,0),(1,6,1),'#d3b07c');c((0,6,0),(1,7,1),ACOC,METAL);c((0,-3,0),(1,-1,1),RUBI)
    elif n=='arco':[c((0,y,z),(1,y+1,z+1),q) for y in range(-7,8) for z,q in((2-int(abs(y)>2)-int(abs(y)>4)-2*int(abs(y)>6),'madeira' if abs(y) not in(0,3,7) else 'ouro'),)];c((0,-6,-3),(1,7,-2),'#f2ecdf');[c((0,y,-2),(1,y+1,1),'madeira') for y in(-7,7)]
    elif n in('escudo','escudo_o'):
        g=G(14,16,8,8);c=pt(g);q=AZUL if n=='escudo' else '#f4ecd6';c((-4,-3,0),(4,5,1),O);c((-3,-2,0),(3,4,1),q);c((-3,-4,0),(3,-3,1),O);c((-2,-3,0),(2,-2,1),q);c((-2,-5,0),(2,-4,1),O);c((-1,-4,0),(1,-3,1),q);c((-2,0,1),(2,3,2),O);c((-1,-1,1),(1,0,2),O);[c((x,3,1),(x+1,4,2),O) for x in(-2,1)];[c((x,1,1),(x+1,2,2),'#8a5a14',0,'pinta') for x in(-1,0)] if 0 else None
    elif n=='escudo_t':g=G(14,22,8,10);c=pt(g);c((-4,-7,0),(4,7,1),O);c((-3,-6,0),(3,6,1),AZUL);c((-2,0,1),(2,3,2),O);c((-1,-2,1),(1,0,2),O);[c((x,3,1),(x+1,4,2),O) for x in(-2,1)]
    return g
def pessoa3(o):
    P=corpo3(o);P['cabeca']=(cabeca3(o),(0,0,0),'pescoco');membros3(o,P)
    if o.get('D'):P['armaD']=(arma3(o['D'],o),(0,-4,0),'anteD')
    if o.get('E'):P['armaE']=(arma3(o['E'],o),(1,-3.2,3.4) if 'escudo' in o['E'] else (0,-4,0),'anteE')
    return P
def cavalo3():
    P={};g=G(20,28,34,3);c=pt(g);pe=lambda X,Y,Z:mist('#74492a','#8a5a36',acaso(X,Y,Z));O='ouro';c((-3,8,-7),(3,14,7),pe)
    for z0,z1,y in((-8,-1,6),(-1,2,8),(2,7,6)):c((-4,y,z0),(4,15,z1),'azul');c((-4,y,z0),(4,y+1,z1),O)
    c((-3,8,-7),(3,14,6),pe);[c((x,10,z),(x+1,13,z+3),O) for x in(-5,4) for z in(-6,3)];[c((x,12,z+1),(x+1,13,z+2),O,None,'-') for x in(-5,4) for z in(-6,3)];c((-3,15,-3),(3,16,2),'couro');c((-2,16,-4),(2,17,-3),'couro');P['tronco']=(g,(0,11,0),None)
    n=G(14,22,16,5);c=pt(n);c((-2,-2,-2),(2,8,2),pe);c((-1,0,-4),(1,10,-2),fio3('crina'));c((-3,-2,-3),(3,2,3),'azul');c((-3,2,-3),(3,3,3),O);P['pesc']=(n,(0,13,5.5),'tronco')
    h=G(14,16,20,5);c=pt(h);c((-2,-2,-2),(2,2,3),pe);c((-1,-2,3),(1,1,6),pe);c((-2,-2,3),(2,0,5),pe);c((-1,-2,5),(1,-1,6.0),'#3a2418');c((-1,2,-1),(1,3,3),'aco');c((-1,1,3),(1,2,5),'aco');c((0,3,1),(1,6,2),'#ffd860',METAL);[c((x,2,-2),(x+1,4,-1),'#74492a') for x in(-2,1)];[c((x,0,1),(x+1,1,2),'#17120e',0,'pinta',0) for x in(-2,1)];c((-1,2,-3),(1,4,-1),fio3('crina'));P['cara']=(h,(0,8.4,.6),'pesc')
    r=G(8,16,8,13);c=pt(r);c((-1,-8,-1),(1,1,1),fio3('crina'));P['rabo']=(r,(0,13,-7.4),'tronco')
    for i,(x,z) in enumerate(((-2,4.6),(2,4.6),(-2,-5),(2,-5))):k=G(8,16,8,12);c=pt(k);c((-1,-8,-1),(1,1,1),pe);c((-1,-9,-1),(1,-7,1),'#2a1e19');P['pata%d'%i]=(k,(x,9,z),None)
    return P
def grifo3():
    P={};PT=lambda X,Y,Z:mist('#b2834a','#cfa264',acaso(X,Y,Z));PB=lambda X,Y,Z:mist('#e2dccd','#fbf8f0',acaso(X,Y,Z));O='ouro';g=G(20,28,34,3);c=pt(g);c((-3,8,-8),(3,14,1),PT);c((-3,7,0),(3,15,7),PB);c((-4,9,-5),(4,15,1),'azul');c((-3,8,-5),(3,14,1),PT);c((-4,9,-5),(4,10,1),O);c((-3,8,-5),(3,14,1),PT);c((-3,15,-4),(3,16,1),'couro');P['tronco']=(g,(0,11,0),None)
    n=G(14,22,20,5);c=pt(n);c((-2,-2,-2),(2,4,3),PB);c((-3,3,-2),(3,8,3),PB);c((-2,4,3),(2,6,5),'#f0b034');c((-1,2,4),(1,5,6),'#d99420');[c((x,5,2),(x+1,7,3),'#ffc93c',0,'pinta',0) for x in(-3,2)];[c((x,5,2),(x+1,6,3),'#17120e',0,'pinta',0) for x in(-2,1)];[c((x,6,1),(x+1,7,2),'#17120e',0,'pinta',0) for x in(-3,2)];[c((min(s*1,s*3),8,-2),(max(s*1,s*3),11,-1),PB) for s in(-1,1)];P['pesc']=(n,(0,13,5.5),'tronco')
    for s,l in((-1,'D'),(1,'E')):
        w=G(60,30,8,15);f=lambda X,s=s:np.clip(X*s/24,0,1);w.livre((-25,-13,-1),(25,11,0),lambda X,Y,Z,s=s:(X*s>0)&(X*s<24)&(Y<3+np.sin(f(X)*2.4)*5)&(Y>-3-7*np.sin(f(X)*2.7)+(np.floor(X*s/2)%2)+np.where(X*s>19,(X*s-19)*1.8,0)),lambda X,Y,Z,s=s:np.where((Y>np.sin(f(X)*2.4)*5)[...,None],PT(X,Y,Z),np.where((Y>-4)[...,None],PB(X,Y,Z),mist('#a08a68','#bda884',acaso(np.floor(X/2),1)))),var=V);P['asa'+l]=(w,(s*2.6,13,2),'tronco')
    for i,(x,z,t) in enumerate(((-2,4.6,0),(2,4.6,0),(-2,-6,1),(2,-6,1))):k=G(8,16,10,12);c=pt(k);c((-1,-4,-1),(1,1,1),PT if t else PB);c((-1,-8,-1),(1,-4,1),PT if t else '#eab038');c((-1,-8,1),(1,-7,3),PT if t else '#eab038');P['pata%d'%i]=(k,(x,8.4,z),None)
    r=G(8,20,8,16);c=pt(r);c((0,-9,0),(1,1,1),PT);c((-1,-12,-1),(2,-9,2),'#6d4a28');P['rabo']=(r,(0,12.6,-8),'tronco');return P
def trabuco3():
    P={};O='ouro';M_=lambda X,Y,Z:mist('#6d4526','#94643e',acaso(X,np.floor(Y/2),Z));g=G(34,40,40,3);c=pt(g)
    for s in(-1,1):
        a,b=sorted((s*4,s*6));c((a,3,-12),(b,5,12),M_);a,b=sorted((s*4,s*5))
        for i in range(12):
            for q in(-1,1):z=int(round(q*(7-i*.55)));c((a,5+i,z-1),(b,6+i,z+1),M_)
        a,b=sorted((s*4,s*6));c((a,16,-2),(b,19,2),M_);c((a,17,-1),(b,18,1),O)
    for z in(-11,0,9):c((-4,3,z),(4,4,z+2),M_)
    c((-4,17,0),(4,18,1),'acoesc');c((-3,4,9),(3,6,12),'couro');[c((x,6,z),(x+2,8,z+2),'#8d9199') for x,z in((-3,9),(1,10))];c((-1,6,9),(1,7,11),'#9da1a8');[ (c((x,10,-2),(x+1,15,3),'azul'),c((x,10,-2),(x+1,11,3),O)) for x in(-7,6)];P['tronco']=(g,(0,4,0),None)
    b=G(16,24,60,12);c=pt(b);c((-1,-1,-22),(1,1,8),M_);[c((-1,-1,z),(1,1,z+1),'acoesc') for z in(-15,-6,3)];c((-3,-8,5),(3,-2,10),'acoesc');[c((-3,y,5),(3,y+1,10),O) for y in(-8,-3)];c((-1,-2,6),(1,2,9),'acoesc');c((-2,1,-23),(2,2,-19),'couro');b.elip((0,4,-21),(2.2,2.2,2.2),'#ff9a3a',LUZ,var=.15);P['alav']=(b,(0,17.5,0),'tronco')
    for i,(x,z) in enumerate(((-7,-8),(7,-8),(-7,8),(7,8))):r=G(8,12,12,6);r.livre((-1,-4,-4),(1,4,4),lambda X,Y,Z:np.hypot(Y,Z)<4.1,lambda X,Y,Z:np.where((np.hypot(Y,Z)>2.9)[...,None],H('#54361e'),np.where((np.hypot(Y,Z)<1)[...,None],H('#a4b0bc'),H('#9a6a42'))),var=V);P['roda%d'%i]=(r,(x,4,z),None)
    return P
E3=1.8/22
def faz(n):gente2.faz(n,E3,pessoa3,cavalo3,grifo3,trabuco3,RD,'3',(8.6,8))
if __name__=='__main__':
    for n in sys.argv[1:]:faz(n)
