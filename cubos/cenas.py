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
 *mata(34,-60,60,-52,-24),*mata(3,-32,-24,-14,0),*mata(3,27,33,-14,0),*moit(18,-16,18,-4,9),['cena_nuvem1',-9,-60,0,0,0,1.5,19],['cena_nuvem2',32,-60,0,0,0,1.6,15.5],['cena_nuvem1',22,-64,0,0,0,1.1,21]]+TROPA),
pimpa=dict(w=800,h=900,fov=32,de=[0,3.6,13.5],para=[0,2.6,0],ceu='#e8a04c',cor_sol='#ffd2a0',chao=['#a8743c','#b58046','#c08c50','#cc9a5c'],nevoa=.0035,itens=[['orc_quartel',0,-14,0,5,0,1.3],['bruto',0,2.2,24,'parado',0,1.35],['recruta',-2.9,1,40,'golpe@0.9',1],['guardiao',2.9,1,-40,'golpe@0.7',1],['guardiao',-4.8,-3,30,'anda',0],['lamina',4.8,-3,-30,'anda',0],['xama',-1.8,-3.4,10,'golpe',0],['cavaleiro',2.0,-4.2,-10,'anda',1],*moit(6,-7,7,-2,2)]),
castelo=dict(w=800,h=900,fov=32,de=[0,4.4,17.5],para=[0,4.7,0],ceu='#7cc4ee',chao=GR,nevoa=.0014,itens=[['humano_sede',0,-15,0,5,0,1.75],['bruto',2.5,5.2,-68,'golpe',1,1.1],['recruta',-2.4,5.2,66,'golpe',0,1.1],['guardiao',4.2,1.6,-60,'golpe',1],['paladino',-4.2,1.6,62,'golpe',0],['ogro',.8,0,-40,'golpe',1],['cavaleiro',-1.6,-1.5,50,'golpe',0],*mata(16,-30,30,-36,-20),*moit(8,-9,9,-2,6)]),
elfos=dict(w=800,h=900,fov=32,de=[0,4.4,18],para=[0,4.6,0],ceu='#142338',noite=True,chao=NO,nevoa=.016,itens=[['elfo_sede',0,-9,0,4,0,1.55],['luz',0,1,'#8fdcff',4,5,14],['luz',-3,-3,'#ffc870',5,6,14],['arqueira',-2.1,3.6,48,'golpe@0.6',0,1.1],['druida',-3.9,1.6,50,'parado',0,1.1],['brigao',2.2,3.4,-40,'golpe@0.6',1,1.2],['lanceiro',4.1,1.2,-35,'parado',1,1.15],*mata(26,-26,26,-34,-14,e=1.6),*mata(2,-9,-7,-2,2,e=1.5),*mata(2,8,10,-3,1,e=1.5),*moit(10,-8,8,-1,6)]))
C['fundo']=dict(C['dia'],itens=C['dia']['itens'][:-len(TROPA)])
def faz(N,sai):
    os.makedirs(sai,exist_ok=True);p=os.path.join(sai,'_c%s.json'%N[0]);json.dump([dict(nome=n,**C[n]) for n in N],open(p,'w'));s=fotos.godot('res://telas/cena.tscn','--windowed','--resolution','320x200','--position','20,20','--',os.path.abspath(p),os.path.abspath(sai));print('\n'.join(l[:900] for l in s.splitlines() if 'rror' in l or 'ERROR' in l or 'FALTA' in l or 'tamanhos' in l or '  at' in l));os.remove(p)
def capas():   # recorta as três capas para o jogo
    from PIL import Image
    faz(['pimpa','castelo','elfos'],'../provas/ui2')
    for n,y in(('pimpa',400),('castelo',540),('elfos',540)):Image.open(f'../provas/ui2/{n}.png').convert('RGB').crop((0,y,800,y+360)).save(f'../jogo/interface/capa_{n}.webp',quality=90)
if __name__=='__main__' and sys.argv[1:]==['capas']:capas()
elif __name__=='__main__' and sys.argv[1:]==['jogo']:json.dump(dict(nome='menu',**C['dia']),open('../jogo/dados/cenario.json','w'),separators=(',',':'))
elif __name__=='__main__':faz(sys.argv[1:] or list(C),'../provas/ui2')
