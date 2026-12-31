# árvores, pedras e moitas leves para os mapas (milhares na tela): python leves.py → jogo/blocos/lt_*.blo
import sys;from obra import *
from cenario import fol
C=dict(floresta=[('#2a6e2c','#378434','#479a3c','#5cb14a'),('#3f8a2c','#509c34','#63b03f','#7cc64f')],neve=[('#dfeaf0','#eaf2f7','#f4f9fc','#ffffff'),('#2f6a5a','#38786a','#cfe0e8','#e8f2f7')],outono=[('#c9541e','#d96a22','#e88428','#f4a03a'),('#b8382a','#cc4a30','#dc6038','#ea7a44'),('#d9a52e','#e4b63a','#eec64c','#f7d868')],pantano=[('#3f5a34','#4b6a3a','#587842','#688a4c'),('#54683a','#627842','#70884a','#829a56')])
def copa(o,l,m):[o.b(x,z,w,d,y,h,m) for x,z,w,d,y,h in l]
def red(m,h=26,torta=0):
    def f(o):t=8 if torta else 0;o.b(0,0,8,8,0,h//2,CASCA);o.b(t/2,0,8,8,h//2,h//2+4,CASCA);copa(o,[(t,0,44,40,h,18),(t+4,2,32,30,h+18,12),(t-14,6,24,26,h-6,16),(t+16,-8,24,22,h-4,14)],m)
    return f
def pin(m,m2=None):
    def f(o):
        o.b(0,0,8,8,0,14,CASCA)
        for i,(w,h) in enumerate(((46,12),(36,12),(26,12),(14,14))):o.b(0,0,w,w,12+i*13,h,m if i%2==0 or m2 is None else m2)
        if m2 is not None:[o.b(0,0,w-2,w-2,12+i*13+h,1.01,m2) for i,(w,h) in enumerate(((46,12),(36,12),(26,12),(14,14)))]
    return f
PE=man(('#6d7077','#7d8087','#898c92','#96999e'));PQ=man(('#8d959e','#9aa3ab','#dfe8ee','#f0f6fa'));PM=man(('#5f5a48','#6b6652','#4f6a3a','#5d7a44'))
def ped(m):
    def f(o):o.b(0,0,34,28,0,16,m);o.b(-6,3,22,18,16,8,m);o.b(17,6,16,16,0,9,m)
    return f
def tufo(c):
    def f(o):[o.b(x,z,3,3,0,h,fol(c)) for x,z,h in((0,0,11),(5,3,8),(-5,2,9),(2,-5,7),(-3,-4,6))]
    return f
FL={}
for t in C:
    for i,c in enumerate(C[t]):FL[f'lt_{t}{i+1}']=(pin(fol(C[t][1]),fol(C[t][0])) if i==0 else pin(fol(C['floresta'][0]),fol(C[t][0]))) if t=='neve' else red(fol(c),26 if i==0 else 20,t=='pantano')
FL['lt_floresta3']=pin(fol(('#1f5f34','#2a7340','#38884c','#4a9d5a')))
FL.update(lt_pedra=ped(PE),lt_pedran=ped(PQ),lt_pedram=ped(PM),lt_tufo=tufo(('#5da332','#72b83e','#8acb50','#a2dc66')),lt_flor=tufo(('#5da332','#72b83e','#f6c844','#f2f2f2')))
def paredao(o):o.b(0,0,52,52,0,46,PE);o.b(-8,6,34,34,46,14,PE);o.b(18,-16,20,20,46,7,PE)
FL['lt_paredao']=paredao
if __name__=='__main__':
    for n,f in FL.items():o=Obra(W=80,Hh=90,D=80,raca='humano');f(o);print(n,o.salva(n)[:2])
