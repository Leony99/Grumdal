# Estilo 2: castelo, torre de vigia e mercado
from predio2 import *
def ameias(C,x0,x1,z0,z1,y,f,p=8,h=7):
    for x in range(int(x0),int(x1),p*2):
        for z in(z0,z1-p):C((x,y,z),(x+p,y+h,z+p),f)
    for z in range(int(z0),int(z1),p*2):
        for x in(x0,x1-p):C((x,y,z),(x+p,y+h,z+p),f)
def piramide(C,cx,cz,w,y,n,h=7):
    for i in range(n):r=w*(1-i/n);C((cx-r,y+i*h,cz-r),(cx+r,y+i*h+h,cz+r),lambda X,Y,Z:f_telha()(X+Z,Y,Z))
def castelo():
    g=G(232,250,232,6);C=lambda a,b,c,t=0,m='+':g.caixa(a,b,c,t,m,var=0)
    C((-92,-5,-92),(92,6,92),f_pedra);C((-86,6,-86),(86,8,86),f_clara);C((-72,8,-72),(72,56,72),f_pedra);C((-60,40,-60),(60,60,60),'#8a7a5c',0,'-');C((-75,52,-75),(75,58,75),f_clara);C((-60,50,-60),(60,60,60),'#000000',0,'-');C((-60,44,-60),(60,50,60),f_tabua);ameias(C,-75,75,-75,75,58,f_clara)
    for sx in(-1,1):
        for sz in(-1,1):
            x,z=sx*70,sz*70;C((x-24,-5,z-24),(x+24,12,z+24),f_pedra);C((x-20,12,z-20),(x+20,86,z+20),f_pedra)
            for a in(-21,13):
                for b in(-21,13):C((x+a,12,z+b),(x+a+8,86,z+b+8),f_clara)
            C((x-24,80,z-24),(x+24,88,z+24),f_clara);ameias(C,x-24,x+24,z-24,z+24,88,f_clara);C((x-15,88,z-15),(x+15,102,z+15),f_reboco);[C((x+a,88,z+b),(x+a+5,102,z+b+5),f_tronco(0)) for a in(-16,11) for b in(-16,11)]
            for q in(-1,1):g.caixa((x-5,91,z+(15 if q>0 else -16.5)),(x+5,100,z+(16.5 if q>0 else -15)),'#ffc65a',LUZ,var=0);g.caixa((x+(15 if q>0 else -16.5),91,z-5),(x+(16.5 if q>0 else -15),100,z+5),'#ffc65a',LUZ,var=0)
            C((x-23,100,z-23),(x+23,102,z+23),f_tronco(1));piramide(C,x,z,24,102,7);C((x-2,150,z-2),(x+2,157,z+2),OURO,METAL)
            C((x-2,40,z+sz*20-(.0 if sz>0 else 1.5)),(x+2,54,z+sz*20+(1.5 if sz>0 else 0)),'#15161b');C((x+sx*20-(0 if sx>0 else 1.5),40,z-2),(x+sx*20+(1.5 if sx>0 else 0),54,z+2),'#15161b')
    # torre central
    C((-40,8,-46),(40,118,34),f_pedra)
    for x in(-41,31):
        for z in(-47,25):C((x,8,z),(x+10,118,z+10),f_clara)
    C((-44,86,-50),(44,92,38),f_clara);C((-44,112,-50),(44,120,38),f_clara);ameias(C,-44,44,-50,38,120,f_clara);C((-32,120,-38),(32,134,26),f_reboco)
    for x in(-33,-3,27):
        for z in(-39,21):C((x,120,z),(x+6,134,z+6),f_tronco(0))
    [janela(g,x,121,27,14,11) for x in(-22,8)];C((-46,132,-52),(46,135,40),f_tronco(1))
    for i in range(10):r=1-i/10;C((-46*r,135+i*7,-6-46*r),(46*r,142+i*7,-6+46*r),lambda X,Y,Z:f_telha()(X+Z,Y,Z))
    C((-2,200,-8),(2,232,-4),f_tronco(0));C((-3,232,-9),(3,237,-3),OURO,METAL);g.livre((2,212,-7),(34,230,-5),lambda X,Y,Z:abs(Y-221+np.sin(X*.25)*1.5)<9-(X>26)*(abs(Y-221)<3)*9,lambda X,Y,Z:pix(TA)(np.floor(X/2),np.floor(Y/2),0*Z),var=0)
    for x in(-26,10):janela(g,x,92,35,16,18);C((x,70,34),(x+16,84,35.5),'#15161b',0,'pinta')
    for c in(-22,22):
        C((c-8,60,36),(c+8,112,37),lambda X,Y,Z:pix(TA)(np.floor(X/2),np.floor(Y/2),0*Z)) if 0 else None
    # portão
    C((-28,-5,66),(28,78,84),f_clara);ameias(C,-28,28,66,84,78,f_clara,6,6);C((-14,6,60),(14,40,90),'#120d0a',0,'-');C((-14,34,60),(-9,40,84),f_clara);C((9,34,60),(14,40,84),f_clara);[C((x,8,78),(x+2,40,80),ACOE,METAL) for x in range(-13,13,5)];[C((-14,y,78),(14,y+2,80),ACOE,METAL) for y in(18,28)]
    C((-10,44,84),(10,72,85),lambda X,Y,Z:pix(TA)(np.floor(X/2),np.floor(Y/2),0*Z));[C((x,44,84),(x+1,72,86),OURO,METAL) for x in(-10,9)];C((-11,71,84),(11,74,87),OURO,METAL);arte(g,['#..#.','#####','.####','##e##','.####','.##e#','..###','..###','...##','....#'],-5,68,85,86,{'#':(OUROC,METAL),'e':(OUROE,METAL)},espelho=1);C((-20,-5,84),(20,4,96),f_clara)
    for x in(-24,20):C((x,32,84),(x+4,34,89),ACOE,METAL);C((x,24,85),(x+4,32,89),'#ffcf62',LUZ)
    for s in(-1,1):   # estandartes nas laterais e atrás
        for a in(-34,34):C((s*72-(0 if s>0 else 1.5),22,a-8),(s*72+(1.5 if s>0 else 0),50,a+8),lambda X,Y,Z:pix(TA)(np.floor(Z/2),np.floor(Y/2),0*X));C((s*72-(0 if s>0 else 2),49,a-9),(s*72+(2 if s>0 else 0),52,a+9),OURO,METAL)
    return g
def torre():
    g=G(70,120,70,4);C=lambda a,b,c,t=0,m='+':g.caixa(a,b,c,t,m,var=0);C((-24,-3,-24),(24,8,24),f_pedra);C((-18,8,-18),(18,62,18),f_pedra)
    for a in(-19,11):
        for b in(-19,11):C((a,8,b),(a+8,62,b+8),f_clara)
    C((-23,58,-23),(23,65,23),f_clara);ameias(C,-23,23,-23,23,65,f_clara,6,6);C((-6,8,18),(6,26,19.5),lambda X,Y,Z:f_tabua(Y,X,Z*0,l=4));[C((a,65,b),(a+4,84,b+4),f_tronco(0)) for a in(-15,11) for b in(-15,11)];C((-19,83,-19),(19,85,19),f_tronco(1));piramide(C,0,0,20,85,5,6);C((-2,113,-2),(2,116,2),OURO,METAL)
    C((-3,65,-3),(3,72,3),f_tronco(0));C((-12,72,-2),(12,75,2),f_tronco(1));C((-2,72,-10),(2,76,14),f_tronco(0));C((-1,75,-6),(1,77,20),ACOC,METAL);[C((-3,38,s*18-(0 if s>0 else 1.5)),(3,50,s*18+(1.5 if s>0 else 0)),'#15161b') for s in(-1,1)];C((-5,30,18),(5,36,19.5),AZUL) if 0 else None;return g
def mercado():
    g=G(70,70,70,4);C=lambda a,b,c,t=0,m='+':g.caixa(a,b,c,t,m,var=0);C((-24,-3,-22),(24,3,22),f_tabua);[C((a,3,b),(a+4,38 if b<0 else 30,b+4),f_tronco(0)) for a in(-22,18) for b in(-20,16)];C((-22,3,-20),(22,24,-17),f_tabua);C((-20,3,6),(20,15,16),f_tabua);C((-22,15,4),(22,17,18),f_tronco(1))
    for i in range(9):z=-24+i*6;y=41-i*1.4;C((-26,y,z),(26,y+3,z+6),lambda X,Y,Z:np.where(((np.floor((X+26)/6.5)%2)<1)[...,None],pix(TA)(X,Y,Z),pix(('#dcd6c6','#ece7da','#f8f5ec'))(X,Y,Z)))
    C((-26,24,30),(26,30,31),lambda X,Y,Z:np.where(((np.floor((X+26)/6.5)%2)<1)[...,None],pix(TA)(X,Y,Z),pix(('#dcd6c6','#ece7da','#f8f5ec'))(X,Y,Z)))
    for x,c in((-18,'#d8463a'),(-8,'#e8a72e'),(2,'#6fae3e')):C((x,17,6),(x+8,20,15),f_tabua);[C((x+1+i*2,19,7+j*3),(x+3+i*2,22,9+j*3),c) for i in range(3) for j in range(3)]
    C((12,17,7),(18,21,13),OURO,METAL);C((13,21,8),(17,23,12),OUROC,METAL);C((-34,-3,4),(-26,9,14),f_tabua);C((26,-3,2),(34,11,10),lambda X,Y,Z:f_tabua(Y,X,Z,l=3));C((26,4,2),(34,6,10),ACOE,METAL);return g
if __name__=='__main__':
    for n,f in(('castelo',castelo),('torre',torre),('mercado',mercado)):f().malha(Malha(),1/16).grava('2_'+n)
