# Estilo 2: quartel em blocos de 1 metro (16 pontos), com texturas pixeladas
from estilo2 import *
B=16
def f_pedra(X,Y,Z,c=('#6d7077','#7d8087','#898c92','#96999e'),j='#4c4f57'):
    U=np.floor(X+Z);V=np.floor(Y);r=np.floor(V/4);u=U+(r%2)*4;b=np.floor(u/8);C=np.stack([H(q) for q in c])[(acaso(b,r,1)*4).astype(int)];C=C*(.95+.10*acaso(X,Y,Z))[...,None];C=np.where(((V%4)==3)[...,None],C*1.14,C);return np.where((((V%4)==0)|((u%8)==0))[...,None],H(j),C)
def f_clara(X,Y,Z):return f_pedra(X,Y,Z,('#92959a','#9fa2a6','#abadaf','#b5b6b7'),'#6b6e74')
def f_tabua(X,Y,Z,c=('#6f4524','#7c4f2a','#895a31','#95653a'),l=4):
    V=np.floor(Y);U=np.floor(X+Z);r=np.floor(V/l);C=np.stack([H(q) for q in c])[((acaso(np.floor((U+r*5)/16),r)*2+acaso(np.floor(U/3),V,r)*2)).astype(int)];return np.where(((V%l==0)|((U+r*5)%16==0))[...,None],H('#4a2c16'),C)
def f_tronco(ax=1):
    def f(X,Y,Z):
        a=(Y,X+Z)[ax] if ax<2 else X;q=[X+Z,Y][ax==0] if 0 else (X+Z if ax==0 else Y);l=Y if ax==0 else X+Z
        return np.stack([H(c) for c in('#3d2413','#4c2e19','#5a3820','#684327')])[(acaso(q,np.floor(l/5+acaso(q,1)*3))*4).astype(int)]
    return f
def f_reboco(X,Y,Z):return np.stack([H(c) for c in('#d5c49c','#dfcfa9','#e6d8b5','#ece0c1')])[(acaso(np.floor(X/2),np.floor(Y/2),np.floor(Z/2))*2+acaso(X,Y,Z)*2).astype(int)]
def f_telha(eixo='x'):
    def f(X,Y,Z):
        U=np.floor(X if eixo=='x' else Z);L=np.floor(Y);r=np.floor(L/4);u=U+(r%2)*4;b=np.floor(u/8);C=np.stack([H(c) for c in('#234f9f','#2b5cb4','#336ac8','#3f7ad9')])[(acaso(b,r,2)*4).astype(int)]*(.95+.1*acaso(X,Y,Z))[...,None];C=np.where((L%4==3)[...,None],C*1.18,C);return np.where(((u%8==0)|(L%4==0))[...,None],C*.66,C)
    return f
def janela(g,x,y,z,w=16,h=16,d=1):   # vidro aceso com caixilho
    g.caixa((x,y,z-2),(x+w,y+h,z),lambda X,Y,Z:np.stack([H(c) for c in('#ffb23e','#ffc65a','#ffd97c')])[(acaso(np.floor(X/2),np.floor(Y/2),1)*3).astype(int)],LUZ,var=0)
    for a in((x,y,x+w,y+1),(x,y+h-1,x+w,y+h),(x,y,x+1,y+h),(x+w-1,y,x+w,y+h),(x+w/2-1,y,x+w/2+1,y+h),(x,y+h/2-1,x+w,y+h/2+1)):g.caixa((a[0],a[1],z-2),(a[2],a[3],z+1),'#4c2e19')
def quartel():
    g=G(180,190,160,6);C=lambda a,b,c,t=0,m='+':g.caixa(a,b,c,t,m,var=0)
    C((-64,-4,-48),(64,8,48),f_pedra);C((-56,8,-40),(56,40,40),f_pedra)
    for x in(-56,40):
        for z in(-40,24):C((x-1,8,z-1),(x+17,40,z+17),f_clara)
    C((-56,40,-40),(56,72,40),f_reboco)
    for x in(-56,-24,16,48):C((x-1,40,-41),(x+9 if x!=48 else x+9,72,41),f_tronco(0))
    for z in(-40,-4,32):C((-57,40,z-1),(-55,72,z+9),f_tronco(0));C((55,40,z-1),(57,72,z+9),f_tronco(0))
    for y in(40,64):C((-58,y,-42),(58,y+8,42),f_tronco(1))
    for x in(-44,28):janela(g,x+0,46,41,16,18)
    janela(g,-40,16,41,16,16);janela(g,24,16,41,16,16)
    for x in(-40,24):
        C((x-2,12,40),(x+18,16,46),f_tabua);[C((x-1+i,16,41),(x+i,17+int(acaso(i,x)*4),45),('#3f8a34','#4e9c3c','#e2483c','#ffd044')[int(acaso(i,x,4)*4)]) for i in range(18)]
        for s in(-6,16):C((x+s,15,40),(x+s+6,33,42),lambda X,Y,Z:f_tabua(X,Y,Z,('#1f4796','#2854ab','#3362bf','#3f72d2'),3))
    # porta dupla em arco de blocos
    C((-14,8,38),(14,42,44),f_clara);C((-9,8,40),(9,34,45),'#1c130c',0,'-');C((-9,8,38),(9,34,42),lambda X,Y,Z:f_tabua(Y,X,Z*0,l=4));C((-9,31,40),(-5,34,45),f_clara);C((5,31,40),(9,34,45),f_clara)
    for y in(13,26):C((-9,y,41),(9,y+2,43),ACOE,METAL)
    C((-1,8,41),(1,34,42.9),'#2a180c');C((-4,19,42),(-2,22,44),OURO,METAL);C((2,19,42),(4,22,44),OURO,METAL)
    C((-16,-4,48),(16,4,56),f_clara);C((-20,-4,56),(20,0,64),f_clara);C((-14,4,44),(14,8,52),f_clara)
    # telhado em degraus de meio bloco
    for i in range(8):
        y=72+i*6;d=56-i*7
        for s in(-1,1):a,b=sorted((s*(d-9),s*d));C((-68,y,a),(68,y+6,b),f_telha());
        C((-56,y,-d+7),(56,y+6,d-7),f_reboco)
        for x in(-68,62):
            for s in(-1,1):a,b=sorted((s*(d-10),s*(d+1)));C((x-1,y-1,a),(x+7,y+7,b),f_tronco(1))
    C((-70,118,-5),(70,125,5),f_tronco(1));[C((x-3,117,-6),(x+3,127,6),OURO,METAL) for x in(-66,0,66)]
    for x in(-57,56):C((x,76,-4),(x+1,112,4),f_tronco(0));C((x,88,-30),(x+1,94,30),f_tronco(1))
    # mansarda
    C((-14,78,20),(14,100,50),f_reboco);[C((x,78,48),(x+4,100,51),f_tronco(0)) for x in(-14,10)];janela(g,-8,82,51,16,16)
    for i in range(4):
        y=98+i*5;w=22-i*6
        for s in(-1,1):a,b=sorted((s*(w-7),s*w));C((max(a,-22),y,8),(b,y+5,55),f_telha('z'))
        if w>7:C((-w+6,y,14),(w-6,y+5,50),f_reboco)
    # torre quadrada
    tx,tz=62,-26;C((tx-24,-4,tz-24),(tx+24,10,tz+24),f_pedra);C((tx-20,10,tz-20),(tx+20,104,tz+20),f_pedra)
    for a in(-20,12):
        for b in(-20,12):C((tx+a-1,10,tz+b-1),(tx+a+9,104,tz+b+9),f_clara)
    C((tx-24,100,tz-24),(tx+24,108,tz+24),f_clara)
    for a in range(-24,24,16):
        for s in(-1,1):C((tx+a,108,tz+(16 if s>0 else -24)),(tx+a+8,116,tz+(24 if s>0 else -16)),f_clara);C((tx+(16 if s>0 else -24),108,tz+a),(tx+(24 if s>0 else -16),116,tz+a+8),f_clara)
    C((tx-14,108,tz-14),(tx+14,128,tz+14),f_reboco);[C((tx+a,108,tz+b),(tx+a+5,128,tz+b+5),f_tronco(0)) for a in(-15,10) for b in(-15,10)];janela(g,tx-6,112,tz+15,12,12)
    g.caixa((tx+13,112,tz-6),(tx+15.5,124,tz+6),'#ffc65a',LUZ,var=0)
    for i,w in enumerate((22,20,16,13,10,7,5,3)):C((tx-w,126+i*6,tz-w),(tx+w,132+i*6,tz+w),lambda X,Y,Z:f_telha()(X+Z,Y,Z))
    C((tx-23,125,tz-23),(tx+23,127,tz+23),f_tronco(1));C((tx-2,174,tz-2),(tx+2,180,tz+2),OURO,METAL)
    for y in(30,60):C((tx-2,y,tz+19),(tx+2,y+12,tz+20.5),'#17181d');C((tx+19,y,tz-2),(tx+20.5,y+12,tz+2),'#17181d')
    C((-46,104,-30),(-32,138,-16),lambda X,Y,Z:f_pedra(X,Y,Z,('#824f3f','#8f5a48','#9a6552','#a5705c'),'#54332a'));C((-48,134,-32),(-30,139,-14),f_clara);C((-43,136,-27),(-35,142,-19),'#121212',0,'-')
    # estandartes com espadas, lampiões
    for c in(-17,17):
        C((c-6,42,42),(c+6,70,43),lambda X,Y,Z:pix(TA)(np.floor(X/2),np.floor(Y/2),0*Z));[C((c+a,42,42),(c+a+1,70,43.6),OURO,METAL) for a in(-6,5)];C((c-6,42,42),(c+6,43,43.6),OURO,METAL);C((c-7,69,41),(c+7,72,45),OURO,METAL)
        for i in range(12):
            for s in(-1,1):x=c-1+s*(i-5.5)*.8;x=np.floor(x);C((x,48+i*1.5,42),(x+2,50+i*1.5,44),(OURO if i<3 else ACOC),METAL)
    for x in(-18,14):C((x,30,43),(x+4,32,48),ACOE,METAL);C((x,23,44),(x+4,29,48),'#ffcf62',LUZ);C((x-.0,29,43.9),(x+4,30,48),ACOE,METAL);C((x,22,43.9),(x+4,23,48),ACOE,METAL)
    # pátio
    for x,z in((-62,58),(-50,64)):C((x,-4,z),(x+10,9,z+10),lambda X,Y,Z:f_tabua(Y,X,Z,l=3));[C((x-.0,y,z-0.),(x+10,y+2,z+10),ACOE,METAL) for y in(-1,5)];C((x+1,8,z+1),(x+9,9,z+9),'#6f4524')
    C((44,-4,58),(46,16,60),f_tronco(0));C((66,-4,58),(68,16,60),f_tronco(0));C((44,12,58),(68,14,60),f_tronco(1))
    for x in(49,55,61):C((x,-4,60),(x+1,30,61),'#7c4f2a');arte(g,[".a.","aab","aab","aab",".o."],x-1,34,60,61,{'a':(ACOC,METAL),'b':(ACO,METAL),'o':(OURO,METAL)})
    return g
def arvore(s,tipo=0):
    g=G(80,130,80,3);rng=np.random.default_rng(s);C=lambda a,b,c,t=0:g.caixa(a,b,c,t,var=0)
    if tipo==0:
        C((-5,-2,-5),(5,44,5),f_tronco(0));[C(a,b,f_tronco(0)) for a,b in(((-8,-2,-3),(8,4,3)),((-3,-2,-8),(3,3,8)))]
        V=[H(c) for c in('#2a6426','#35792d','#429034','#57a83f')];fo=lambda X,Y,Z:np.stack(V)[np.clip((acaso(X,Y,Z)*2.2+np.clip((Y-36)/40,0,1)*2).astype(int),0,3)]
        for a,b in(((-24,36,-24),(24,60,24)),((-16,60,-16),(16,76,16)),((-30,42,-12),(30,56,12)),((-12,42,-30),(12,56,30)),((-10,76,-8),(8,82,10))):g.livre(a,b,lambda X,Y,Z:(acaso(X,Y,Z)>.04),fo,var=0)
    else:
        C((-4,-2,-4),(4,28,4),f_tronco(0));V=[H(c) for c in('#1d4a38','#255a42','#2f6c4d','#418560')]
        for i,w in enumerate((28,22,26,18,20,12,13,6)):y=16+i*9;g.livre((-w,y,-w),(w,y+9,w),lambda X,Y,Z:(acaso(X,Y,Z)>.03)&((abs(X)<w*.72)|(abs(Z)<w*.72)),lambda X,Y,Z:np.stack(V)[np.clip((acaso(X,Y,Z)*2.4+(Y-y)/9*1.5).astype(int),0,3)],var=0)
        C((-2,88,-2),(2,95,2),'#418560')
    return g
def rocha(ouro=0):
    g=G(50,40,50,3)
    for a,b in(((-14,-2,-10),(8,14,10)),((2,-2,-14),(16,9,6)),((-8,14,-6),(4,20,6))):g.caixa(a,b,lambda X,Y,Z:np.stack([H(c) for c in('#6c6f76','#7c7f86','#8b8e94','#989ba0')])[(acaso(np.floor(X/2),np.floor(Y/2),np.floor(Z/2))*3+acaso(X,Y,Z)).astype(int)],var=0)
    if ouro:g.livre((-16,-2,-16),(18,20,14),lambda X,Y,Z:acaso(np.floor(X/3),np.floor(Y/3),np.floor(Z/3))>.62,lambda X,Y,Z:np.stack([H(c) for c in('#c98a1e','#eab23a','#ffd968')])[(acaso(X,Y,Z)*3).astype(int)],METAL,'pinta',0)
    else:g.livre((-16,8,-16),(18,20,14),lambda X,Y,Z:acaso(np.floor(X/2),np.floor(Y/2),np.floor(Z/2))>.7,lambda X,Y,Z:pix(('#4f7f35','#5f9140'))(X,Y,Z),0,'pinta',0)
    return g
if __name__=='__main__':
    quartel().malha(Malha(),1/19).grava('2_quartel')
    for n,g,e in(('arvore0',arvore(1),1/19),('arvore1',arvore(2),1/21),('pinheiro',arvore(3,1),1/19),('rocha',rocha(),1/19),('ouro',rocha(1),1/17)):g.malha(Malha(),e).grava('2_'+n)
