import json,sys,os,random,fotos
R=random.Random(4);GR=['#4f8f34','#5a9c3a','#67aa42','#78b94c'];NO=['#33432c','#3b4d31','#445737','#50643e'];TR=['#4a3a2c','#554334','#614d3b','#6f5a45']
def mata(n,x0,x1,z0,z1,L=('cena_arvore1','cena_arvore2','cena_pinho'),e=1.1):return [[R.choice(L),R.uniform(x0,x1),R.uniform(z0,z1),R.uniform(0,360),0,0,e*R.uniform(.8,1.3)] for _ in range(n)]
def moit(n,x0,x1,z0,z1):return [['cena_'+R.choice(['moita','moita']),R.uniform(x0,x1),R.uniform(z0,z1),R.uniform(0,360),0,0,R.uniform(.5,.9)] for _ in range(n)]
def fila(L,z,x0,dx,g,p='parado',v=0,e=1):return [[n,x0+i*dx,z+(i%2)*.5,g+R.uniform(-8,8),p,v,e] for i,n in enumerate(L)]
TROPA=[[n,x,z,g,'parado',0,1.5] for n,x,z,g in(('bruto',-3.6,5,14),('guardiao',0,5.4,6),('paladino',3.5,5.6,0),('cacadora',7.0,5.2,-10),('machadeiro',10.3,4.8,-16),('lich',-1.9,.6,10),('estilingue',1.8,.4,4),('brigao',5.4,.4,-6),('guarda',9.0,.2,-12))]
C=dict(
forja=dict(w=1600,h=900,fov=34,de=[0,4.4,21],para=[0,4.0,0],ceu='#2a1a1c',noite=True,chao=TR,nevoa=.012,itens=[['anao_sede',0,-17,0,5,0,1.6],['anao_fundicao',-17,-13,28,5,0,1.35],['orc_quartel',18,-13,-28,5,0,1.35],['luz',0,4,'#ff8a2e',2.6,9,17],['luz',-14,-4,'#ff8a2e',5,7,16],['luz',14,-4,'#ff7a22',5,7,16],['orc_fogueira',0,1.2,0,1,0,.7] if 0 else ['troll_fogueira',0,2.4,0,1,0,.62],
 *fila(['guardiao','fuzileiro','paladino'],3.4,-10.4,2.9,34),*fila(['bruto','xama','lorde'],3.4,4.6,2.9,-34),*mata(26,-46,46,-46,-26,('cena_pinho',),1.6)]),
dia=dict(w=1600,h=900,fov=34,de=[0,6.5,27],para=[0,4.6,0],ceu='#7cc4ee',chao=GR,nevoa=.0011,itens=[['humano_sede',5,-15,0,5,0,1.5],['humano_lar',-17,-7,24,5,0,1.25],['elfo_lar',19,-10,-24,5,0,1.3],['mino_torre',14,-18,-10,5,0,1.3],['humano_torre',-7.5,-17,10,5,0,1.4],
 *mata(34,-60,60,-52,-24),*mata(3,-32,-24,-14,0),*mata(3,27,33,-14,0),*moit(18,-16,18,-4,9),['cena_nuvem1',-9,-60,0,0,0,1.5,19],['cena_nuvem2',32,-60,0,0,0,1.6,15.5],['cena_nuvem1',22,-64,0,0,0,1.1,21]]+TROPA))
C['fundo']=dict(C['dia'],itens=C['dia']['itens'][:-len(TROPA)])
def faz(N,sai):
    os.makedirs(sai,exist_ok=True);p=os.path.join(sai,'_c%s.json'%N[0]);json.dump([dict(nome=n,**C[n]) for n in N],open(p,'w'));s=fotos.godot('res://telas/cena.tscn','--windowed','--resolution','320x200','--position','20,20','--',os.path.abspath(p),os.path.abspath(sai));print('\n'.join(l[:900] for l in s.splitlines() if 'rror' in l or 'ERROR' in l or 'FALTA' in l or 'tamanhos' in l or '  at' in l));os.remove(p)
if __name__=='__main__' and sys.argv[1:]==['jogo']:json.dump(dict(nome='menu',**C['dia']),open('../jogo/dados/cenario.json','w'),separators=(',',':'))
elif __name__=='__main__':faz(sys.argv[1:] or list(C),'../provas/ui2')
