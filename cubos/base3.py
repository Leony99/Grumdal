# Estilo 3: castelo, torre de vigia e mercado
from estilo3 import *
W=madeira();L='#ffc24a'
def pt(g):return lambda a,b,q,t=0,m='+',v=.02:g.caixa(a,b,q,t,m,v)
def castelo():
    g=G(72,84,72,2);c=pt(g);R='#f3e2b8'
    c((-29,-1,-29),(29,2,29),pedra);c((-23,2,-23),(23,17,23),pedra);c((-19,15,-19),(19,19,19),'#000000',0,'-');c((-19,14,-19),(19,15,19),W);c((-24,17,-24),(24,18,24),clara);c((-20,17,-20),(20,19,20),'#000000',0,'-')
    for x in range(-24,24,4):[c((x,18,z),(x+2,20,z+1),clara) for z in(-24,23)];[c((z,18,x),(z+1,20,x+2),clara) for z in(-24,23)]
    for sx in(-1,1):
        for sz in(-1,1):
            x,z=sx*22,sz*22;f=lambda r,x=x,z=z:lambda X,Y,Z:np.hypot(X-x,Z-z)<r;g.livre((x-8,-1,z-8),(x+8,3,z+8),f(7.6),pedra,var=.02);g.livre((x-8,3,z-8),(x+8,27,z+8),f(6.5),pedra,var=.02);g.livre((x-9,26,z-9),(x+9,28,z+9),f(8),clara,var=.02);g.livre((x-9,28,z-9),(x+9,30,z+9),lambda X,Y,Z:f(8)(X,Y,Z)&~f(6.6)(X,Y,Z)&((np.floor((np.arctan2(Z-z,X-x)+pi)*10/2/pi)%2)==0),clara,var=.02);g.livre((x-6,28,z-6),(x+6,33,z+6),f(5),R,var=.02)
            [c((x+a,29,z+b),(x+a+(2 if a in(-1,) else 1),32,z+b+(2 if b in(-1,) else 1)),L,LUZ,'pinta') for a,b in((-1,4),(-1,-5),(4,-1),(-5,-1))]
            for i in range(14):g.livre((x-9,33+i,z-9),(x+9,34+i,z+9),f(8.4-i*.6),telha(2),var=.02)
            c((x-1,47,z-1),(x+1,49,z+1),OURO,METAL)
            for a,b in((0,sz*6),(sx*6,0)):c((x+a-1,14,z+b-1),(x+a+1,18,z+b+1),'#1a1b22',0,'pinta')
    c((-13,2,-15),(13,36,11),pedra)
    for x in(-13,11):
        for z in(-15,9):c((x,2,z),(x+2,36,z+2),clara)
    c((-14,27,-16),(14,28,12),clara);c((-14,36,-16),(14,37,12),clara)
    for q in range(-14,14,4):[c((q,37,z),(q+2,39,z+1),clara) for z in(-16,11)]
    for q in range(-16,12,4):[c((x,37,q),(x+1,39,q+2),clara) for x in(-14,13)]
    c((-10,37,-12),(10,41,8),R);[c((x,37,z),(x+1,41,z+1),W) for x in(-10,-1,9) for z in(-12,7)];[c((x,38,7),(x+4,40,8),L,LUZ) for x in(-7,3)]
    for i in range(12):r=14*(1-i/12.5);c((-r,41+i*1.0+i*.5//1*0,-2-r),(r,42+i,-2+r),telha(2)) if 0 else c((-round(r),41+i,-2-round(r)),(round(r),42+i,-2+round(r)),telha(2))
    c((0,53,-2),(1,66,-1),W);c((-0,66,-2),(1,68,-1),OURO,METAL);c((1,60,-2),(10,65,-1),AZUL);c((1,62,-2),(10,63,-1),AZULC);c((9,62,-2),(10,63,-1),AZUL,0,'-')
    for x in(-8,4):c((x-1,28,11),(x+5,35,12),W);c((x,29,11),(x+4,34,12),L,LUZ)
    c((-9,-1,21),(9,24,27),clara);[c((x,24,z),(x+2,26,z+1),clara) for x in range(-9,9,4) for z in(21,26)];c((-4,2,18),(4,12,28),'#120d0a',0,'-');c((-4,11,20),(-3,12,27),clara);c((3,11,20),(4,12,27),clara);[c((x,2,25),(x+1,12,26),ACOE,METAL) for x in(-4,-2,0,2)];c((-4,6,25),(4,7,26),ACOE,METAL);c((-4,9,25),(4,10,26),ACOE,METAL)
    c((-3,14,27),(3,22,28),AZUL);c((-2,13,27),(2,14,28),AZUL);c((-3,21,27),(3,22,28),OURO,METAL);[c((x,y,28),(x+1,y+1,28.9),OURO,METAL) for x,y in((-2,19),(1,19),(-2,18),(-1,18),(0,18),(1,18),(-1,17),(0,17),(-1,16),(0,16))];c((-6,-1,27),(6,1,31),clara)
    for x in(-7,6):c((x,8,27),(x+1,9,28),ACOE,METAL);c((x,9,27),(x+1,11,28),'#ff9a2a',LUZ,v=.06)
    for s in(-1,1):
        for a in(-9,9):x0,x1=sorted((s*23,s*24));c((x0,6,a-3),(x1,15,a+3),AZUL);c((x0,5,a-2),(x1,6,a+2),AZUL);c((x0,14,a-3),(x1,15,a+3),OURO,METAL)
    return g
def torre():
    g=G(28,46,28,2);c=pt(g);f=lambda r:lambda X,Y,Z:np.hypot(X,Z)<r;g.livre((-9,-1,-9),(9,2,9),f(8.2),pedra,var=.02);g.livre((-9,2,-9),(9,20,9),f(6.6),pedra,var=.02);g.livre((-9,19,-9),(9,21,9),f(8.2),clara,var=.02);g.livre((-9,21,-9),(9,23,9),lambda X,Y,Z:f(8.2)(X,Y,Z)&~f(6.8)(X,Y,Z)&((np.floor((np.arctan2(Z,X)+pi)*10/2/pi)%2)==0),clara,var=.02)
    [c((a,21,b),(a+1,27,b+1),W) for a in(-5,4) for b in(-4,3)]
    for i in range(10):g.livre((-9,27+i,-9),(9,28+i,9),f(7.6-i*.75),telha(2),var=.02)
    c((-1,36,-1),(1,39,1),OURO,METAL);c((-2,2,5),(2,8,7),W);c((-4,23,-1),(4,24,1),W);c((0,24,-3),(1,25,8),ACOC,METAL);c((-1,12,5),(1,15,7),'#1a1b22',0,'pinta');return g
def mercado():
    g=G(30,28,30,2);c=pt(g);S=lambda X,Y,Z:np.where(((np.floor((X+9)/2)%2)<1)[...,None],H(AZUL),H('#f4efe2'));c((-8,-1,-7),(8,1,7),W);[c((a,1,b),(a+1,12,b+1),W) for a in(-8,7) for b in(-7,6)];c((-7,1,-7),(7,8,-6),W);c((-7,1,2),(7,5,5),W);c((-8,5,1),(8,6,6),'#a06c3a')
    for i in range(6):c((-9,14-i//2,-8+i*3),(9,15-i//2,-5+i*3),S)
    c((-9,10,9),(9,12,10),S)
    for x,q in((-6,RUBI),(-3,'#f2b233'),(0,'#6fbf45')):[c((x+i,6,2+j),(x+i+1,7,3+j),q,v=.06) for i in(0,1) for j in(0,1,2)]
    c((4,6,2),(6,7,4),OURO,METAL);c((4,7,2),(5,8,3),OURO,METAL);c((9,-1,0),(12,3,3),W);c((9,1,0),(12,2,3),ACOE,METAL);c((-12,-1,2),(-9,2,5),W);return g
if __name__=='__main__':
    for n,f,e in(('castelo',castelo,.2),('torre',torre,.18),('mercado',mercado,.18)):f().malha(Malha(),e,redondo=.13).grava('3_'+n)
