# árvores, pedras, moitas e nuvens para os cenários: python cenario.py → jogo/blocos/cena_*.blo
import sys;from obra import *
def ob(n,f):o=Obra(raca='humano');f(o);print(n,o.salva('cena_'+n)[:2])
VD=[fol(('#2f7a2c','#3d8f34','#4fa53e','#66ba4c')),fol(('#4b8f2a','#5da332','#72b83e','#8acb50')),fol(('#1f5f34','#2a7340','#38884c','#4a9d5a'))]
def ar(k,h,r):
    def f(o):
        o.c(0,0,4.4,0,h,CASCA,r2=3);[o.g.cap((0,3,0),(np.cos(a)*9,0,np.sin(a)*9),2.4,1.4,CASCA,var=0) for a in(.3,1.9,3.4,5)];o.copa(0,h+r*.5,0,r,VD[k]);o.copa(r*.6,h+r*.1,r*.2,r*.62,VD[k]);o.copa(-r*.62,h+r*.2,-r*.1,r*.6,VD[k])
    return f
def pinho(o):
    o.c(0,0,4,0,20,CASCA)
    for i in range(6):o.c(0,0,25-i*4,14+i*11,13,VD[2],r2=max(1,13-i*2.6))
def pe(k):
    def f(o):[o.rocha(x,z,r,h,s0=k) for x,z,r,h in(((0,0,20,24),(18,8,11,12)) if k==1 else ((0,0,34,60),(26,12,18,28),(-24,14,16,20)))]
    return f
def nuv(k):
    W=pix(('#eef4fa','#f6fafd','#ffffff'))
    def f(o):[o.b(x,z,w,d,y,h,W,LUZ if 0 else 0) for x,z,w,d,y,h in(((0,0,110,44,10,14),(-14,0,60,36,22,14),(26,0,36,30,22,9)) if k==1 else ((0,0,80,40,10,12),(12,0,40,30,20,12)))]
    return f
def moita(o):
    for i in range(16):a=i*2.4;r=3+i*1.5;o.g.cap((np.cos(a)*r,0,np.sin(a)*r),(np.cos(a)*r*1.15,5+i*7%5,np.sin(a)*r*1.15),1.2,.6,VD[1],var=0);i%4==0 and o.bola(np.cos(a)*r*1.15,8+i*7%5,np.sin(a)*r*1.15,1.8,['#f2f2f2','#f6c844','#e85a3c','#7ab0ff'][i//4])
if __name__=="__main__":
  for n,f in(("arvore1",ar(0,30,24)),('arvore2',ar(1,24,20)),('pinho',pinho),('pedra1',pe(1)),('pedra2',pe(2)),('nuvem1',nuv(1)),('nuvem2',nuv(2)),('moita',moita)):ob(n,f)
