# miniaturas do jogo (sem fundo): python minis.py [u | c | n1…n5] → jogo/miniaturas/<id>.webp, <raca>_<id>.webp e <raca>_<id>_<nível>.webp
import json,sys,os,fotos
from PIL import Image
D=json.load(open(fotos.J+'/dados/catalogo.json',encoding='utf8'));S=fotos.J+'/miniaturas';os.makedirs(S,exist_ok=True)
U=[i['id'] for r in D for g in r['grupos'] for i in g['itens'] if g['tipo']=='unidades'];C=[r['id']+'_'+i['id'] for r in D for g in r['grupos'] for i in g['itens'] if g['tipo']!='unidades']
def lote(L,sf,N,fim=''):
    if not L:return
    for n,im in zip([q+fim for q in L],fotos.tira([q+sf for q in L],N,N,1)):
        b=im.getbbox();assert b,n;im=im.crop(b);k=N/max(im.size)
        q=Image.new('RGBA',(N,N));im=im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))),3);q.alpha_composite(im,((N-im.width)//2,N-im.height));q.save(S+f'/{n}.webp',quality=88,method=4)
if __name__=='__main__':
    parte=sys.argv[1] if len(sys.argv)>1 else 'uc'
    if parte=='muralhas':
        from p_muralhas import modelos
        muros=[r+'_muralha' for r in modelos]
        for k in range(1,6):lote(muros,f':32:{k}::24',112,'_'+str(k))
        lote(muros,':32:5::24',256)
    if parte in('u','uc'):lote(U,':22:parado::6',256)
    if parte in('c','uc'):lote(C,':32:5::24',256)
    if parte[0]=='n':lote(C,f':32:{parte[1]}::24',112,'_'+parte[1])
    if parte[0]=='j':   # o que só existe nos jogos (jogos.json): j0/2, j1/2… divide em partes
        a,b=map(int,parte[1:].split('/')) if '/' in parte else (0,1);M=sorted({(m,n) for j in json.load(open(fotos.J+'/dados/jogos.json',encoding='utf8')) for r in j['racas'] for g in r['grupos'] for i in g['itens'] for m,n in i['mods'] if m[:3] in('pm_','te_')})[a::b]
        lote([m for m,n in M if not n],':22:parado::6',192)
        for k in(1,2,3,4,5):lote([m for m,n in M if n==k],f':32:{k}::24',112,'_%d'%k)
        lote([m for m,n in M if n==5],':32:5::24',256)
