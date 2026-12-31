# GIF dos golpes: python filme.py saida.gif colunas lado id id …
import sys;from fotos import *
def filme(sai,col,w,ids,T=2.0,n=20):
    fr=[Image.new('RGB',(w*col,w*-(-len(ids)//col)),'#4e7079') for _ in range(n)];L=[f'{i}:55:golpe@{k*T/n+.001:.3f}:0:12:f' for i in ids for k in range(n)];W=round(w*1.42);a=(W-w)//2;R=[q.crop((a,a,a+w,a+w)) for q in tira(L,W,W)]
    for a,i in enumerate(ids):
        for k in range(n):fr[k].paste(R[a*n+k],(a%col*w,a//col*w))
    return fr
if __name__=='__main__':
    fr=filme(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4:]);p=fr[0].quantize(200,method=2);fr=[f.quantize(palette=p,dither=0) for f in fr];fr[0].save(D+'/poses/'+sys.argv[1],save_all=True,append_images=fr[1:],duration=100,loop=0,optimize=False)
