# peças de interface em pixels (4 px por quadradinho, como os modelos): molduras, botões, letreiro → provas/ui2/*.png
import numpy as np,sys,os,fotos
from PIL import Image
O='../provas/ui2/';R=np.random.default_rng(5);h=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],float)
def sal(n,a,k=4):Image.fromarray(np.clip(a,0,255).astype('uint8')).resize((a.shape[1]*k,a.shape[0]*k),0).save(O+n+'.png')
def ruido(H,W,q=.09,g=1):
    a=R.normal(0,1,(H//g+1,W//g+1));return 1+q*np.kron(a,np.ones((g,g)))[:H,:W]*.7+q*.5*R.normal(0,1,(H,W))
def placa(n,base,luz,som,borda,b=3,H=24,W=24,q=.05,pe=0,fio=None,reb=None,alfa=255,tab=0,cor=1):
    # moldura de 9 partes: contorno, chanfro claro em cima e escuro embaixo, pé grosso (pe) e rebites
    a=np.zeros((H,W,4));m=np.ones((H,W))
    a[...,:3]=h(base);r=ruido(H,W,q)
    if tab:
        for y in range(0,H,tab):a[y:y+tab,:,:3]*=1+.07*((y//tab*7)%3-1);a[y,:,:3]*=.72
    a[...,:3]*=r[...,None];a[...,3]=alfa
    for i in range(1,1+b):
        f=h(luz);s=h(som);a[i,i:W-i,:3]=f*r[i,i:W-i,None];a[i:H-i-pe,i,:3]=(f*.8+h(base)*.2)*r[i:H-i-pe,i,None];a[H-1-i-pe,i:W-i,:3]=s;a[i:H-i-pe,W-1-i,:3]=s*1.08;a[1:H-1,[i,W-1-i],3]=255;a[[i,H-1-i],1:W-1,3]=255
    if fio:
        i=b+1;c=h(fio);a[i,i:W-i,:3]=c;a[H-1-i-pe,i:W-i,:3]=c*.8;a[i:H-i-pe,i,:3]=c*.95;a[i:H-i-pe,W-1-i,:3]=c*.8;a[[i,H-1-i-pe],i:W-i,3]=255;a[i:H-i-pe,[i,W-1-i],3]=255
    if pe:a[H-1-pe:H-1,1:W-1,:3]=h(som)*.8;a[H-1-pe:H-1,1:W-1,3]=255
    a[[0,-1],:,:3]=h(borda);a[:,[0,-1],:3]=h(borda);a[[0,-1],:,3]=255;a[:,[0,-1],3]=255
    if reb:
        for y,x in((2,2),(2,W-4),(H-4-pe,2),(H-4-pe,W-4)):a[y:y+2,x:x+2,:3]=h(reb);a[y,x,:3]=np.minimum(255,h(reb)*1.35);a[y+1,x+1,:3]=h(reb)*.55
    if cor:
        for y,x in((0,0),(0,-1),(-1,0),(-1,-1)):a[y,x,3]=0
    sal(n,a)
def tabuas(n,cs,H=48,W=96,t=12):
    a=np.zeros((H,W,4));a[...,3]=255
    for y in range(0,H,t):
        c=h(cs[(y//t)%len(cs)]);v=ruido(t,W,.07);v=v*(1+.05*np.sin(np.arange(W)*.7+y)[None]*np.sin(np.arange(t)*1.9)[:,None]);a[y:y+t,:,:3]=c*v[...,None];a[y,:,:3]*=1.18;a[y+t-1,:,:3]*=.5;e=(y//t*37+20)%W;a[y:y+t,e,:3]*=.5
        for x in((e+3)%W,(e-3)%W):a[y+t//2,x,:3]=h('#2a2018')
    sal(n,a)
def papel(n,c='#e9d6a8',H=64,W=64):a=np.zeros((H,W,4));a[...,3]=255;a[...,:3]=h(c)*(1+.022*R.normal(0,1,(H,W))+.018*np.kron(R.normal(0,1,(H//4,W//4)),np.ones((4,4))))[...,None];sal(n,a)
L=dict(G=".#####. ##...## ##..... ##..... ##.#### ##...## ##...## ##...## .#####.",R="######. ##...## ##...## ##...## ######. ##.##.. ##..##. ##...## ##...##",U="##...## ##...## ##...## ##...## ##...## ##...## ##...## ##...## .#####.",M="##...## ###.### ####### ##.#.## ##.#.## ##...## ##...## ##...## ##...##",D="#####.. ##..##. ##...## ##...## ##...## ##...## ##...## ##..##. #####..",A=".#####. ##...## ##...## ##...## ####### ##...## ##...## ##...## ##...##",L="##..... ##..... ##..... ##..... ##..... ##..... ##..... ##..... #######")
def letreiro(n,cs,lado,borda,k=8,e=2,prof=3):   # letras de blocos: cada quadradinho vira e×e com luz em cima
    P=[L[c].split() for c in 'GRUMDAL'];m=np.array([[ch=='#' for p in P for ch in p[y]+'.'] for y in range(9)]);m=np.kron(np.pad(m,1),np.ones((e,e)))>0;H,W=m.shape;a=np.zeros((H+prof,W,4));g=np.linspace(0,1,H)
    for d in range(prof,0,-1):s=np.zeros((H+prof,W),bool);s[d:d+H]=m;a[s]=[*(h(lado)*(1-.12*d)),255]
    c=np.array([h(cs[min(len(cs)-1,int(t*len(cs)))]) for t in g])[:,None]*np.kron(ruido(H//e,W//e,.05),np.ones((e,e)))[...,None];up=m&~np.roll(m,1,0);le=m&~np.roll(m,1,1);c=np.where(up[...,None],c*1.0+60,np.where(le[...,None],c+25,c));q=a[:H];q[m]=np.concatenate([c,np.full((H,W,1),255.)],2)[m]
    s=a[...,3]>0;b=np.zeros_like(s)
    for y in(-1,0,1):
        for x in(-1,0,1):b|=np.roll(np.roll(s,y,0),x,1)
    a[b&~s]=[*h(borda),255];sal(n,a,k)
# A · ferro e brasa
placa('a_painel','#24211f','#6d6a68','#17151a','#0a0808',b=3,fio='#a8702c',reb='#d9a24a',alfa=238,H=32,W=32)
placa('a_bot','#3b3836','#6f6b68','#232122','#0a0808',b=1,q=.07,pe=2);placa('a_sel','#d9801f','#ffd070','#9a4a10','#2a1004',b=1,q=.06,pe=2);placa('a_vaga','#1a1716','#100e0d','#4a4643','#0a0808',b=1,alfa=235);placa('a_vs','#4a2a12','#ffc860','#e08a2a','#2a1004',b=1,q=.06)
# B · blocos claros
placa('b_painel','#f4ecd8','#ffffff','#d8c8a4','#3a2f22',b=1,q=.012,pe=2);placa('b_bot','#4aa0e0','#8cd0ff','#2f78b8','#1b3a5c',b=1,q=.02,pe=2);placa('b_verde','#5cb83c','#a4ec78','#3c8a26','#1d4412',b=1,q=.02,pe=2);placa('b_sel','#ffc438','#fff0a0','#d08a14','#5c3a08',b=1,q=.02,pe=2);placa('b_vaga','#e6d8b8','#c8b48c','#fbf5e4','#8a7450',b=1,q=.015);placa('b_cinza','#c9bda2','#e8dec6','#a3967a','#4a4030',b=1,q=.02,pe=2);placa('b_verm','#e0563c','#ff9a7a','#a83420','#4e140a',b=1,q=.02,pe=2)
placa('b_vs','#ffe08a','#d08a14','#fff4c8','#5c3a08',b=1,q=.015)
# C · madeira e pergaminho
tabuas('c_mesa',['#5a3a22','#643f26','#533520','#5e3c24']);papel('c_papel');placa('c_pag','#ead8ac','#f8ebc8','#c8ac74','#6a4a26',b=1,q=.02,H=32,W=32);placa('c_mad','#8a5a30','#b8824a','#5a3818','#2a180a',b=1,q=.06,pe=2,tab=6);placa('c_mold','#7a4c28','#b07a44','#4a2c14','#24140a',b=2,q=.07,H=32,W=32,reb='#d9a24a');placa('c_sel','#c8382c','#f07a5c','#8a2018','#3a0a06',b=1,q=.04,pe=2);placa('c_vaga','#dcc48e','#b89a60','#f2e2ba','#8a6a3a',b=1,q=.02);placa('c_vs','#f6e6b0','#fff6d0','#d8b060','#c8382c',b=1,q=.01);placa('c_couro','#6a2c20','#94483a','#3e160e','#1c0a06',b=2,q=.06,H=32,W=32,fio='#d9a24a')
letreiro('l_a',['#fff0b0','#ffd468','#f8a838','#e87820','#b84a14'],'#4a2410','#120806');letreiro('l_b',['#ffffff','#fdf2c0','#ffd850','#ffb828'],'#a8580c','#4a2606');letreiro('l_c',['#f4d890','#e0b45c','#c88c38'],'#4a2a12','#1e1006')
def recorta(im):return im.crop(im.getbbox())
if __name__=='__main__' and 'm' in sys.argv:
    N=[f'humano_sede:30:{n}::14' for n in(1,2,3,4,5)]
    for n,im in enumerate(fotos.tira(N,900,900,1)):recorta(im).save(O+f'nv{n+1}.png')
