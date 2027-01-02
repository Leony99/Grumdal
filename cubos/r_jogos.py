# personagens que só existem no Pimp My Peon: python r_jogos.py [raças | monstros] → pm_<raça>_<classe>_<1..3> e pm_troglodita, pm_brutamontes, pm_espirito
import sys,copy,importlib,gente2,armas2,golpes,racas2
from armas2 import *
gente2.arma2=armas2.arma
MOD=dict(orc=('r_orcs','ORCS','bruto'),morto=('r_mortos','MORTOS','esqueleto'),elfo=('r_elfos','ELFOS','lamina'),anao=('r_anoes','ANOES','guardiao'),demonio=('r_demonios','DEM','diabrete'),goblin=('r_goblins','GOBS','trombadinha'),troll=('r_trolls','TROLLS','brigao'),mino=('r_minos','MINOS','machadeiro'),humano=('gente2','HUM','recruta'))
GUE=dict(humano='espada_g',orc='machadao',morto='machado_d',elfo='glaive',anao='machado_d',demonio='espada_fogo',goblin='clava',troll='machado_rei',mino='machado_mino')
CAJ=dict(humano=('cajado_sol','estrela_mao'),orc=('cajado_osso','raio_v'),morto=('cajado_gelo','raio_g'),elfo=('cajado_galho','luz_folha'),anao=('cajado_runa','runas_mao'),demonio=('cajado_brasa','fogo_mao'),goblin=('cajado_vodu','raio_v'),troll=('cajado_vodu','raio_v'),mino=('cajado_estrela','estrela_mao'))
ESC=dict(humano='escudo_t',orc='escudo_caveira',morto='escudo_caveira',elfo='escudo_o',anao='escudo_redondo',demonio='escudo_demonio',goblin='escudo_redondo',troll='escudo_caveira',mino='escudo_mino')
CLASSES=('guerreiro','arqueiro','mago','invocador','ladino','sacerdote','guardiao','engenheiro','bombardeiro')
def base_(r):   # a tropa básica da raça como ela é hoje (tropas.py): mesmo corpo e mesmo rosto. Mudou lá, mude aqui
    import tropas as T
    m,d,n=MOD[r]
    if r=='humano':return T.A(**dict(T.HB,bo='aco'),f=dict(T.FIS['humano'],w=7),tr='malha',pe='aco',cinto=('couro','rubi'),sa=('azul',6),tanga=('azul',7,None),mg='azul',an='aco',c=T.HF_(olho='#3a78c8',cab=('castanho','curto'),boca='seria'))
    o=getattr(importlib.import_module(m),d)[n]
    return o if r=='demonio' else T.muda(o,**dict(orc=dict(f=dict(w=9,b=5,cv=14,cz=5,la=10,lf=9,lm=6),tw=4,c=dict(w=5,presas=[(3,0,7,2)],pint=('mascara','#2b62cf'))),morto=dict(f=dict(cv=4)),elfo=dict(f=dict(w=5,q=19)),anao=dict(f=dict(w=9,b=4)),
        goblin=dict(f=dict(w=4,cv=18,cz=5,q=10,la=8,lf=8),c=dict(w=5,to='brilho',olho='#ffe23a')),troll=dict(f=dict(w=8,cv=24,cz=7,la=13,lf=12,lm=6),c=dict(pr=1.7,cab=('fogo','moicano',14))),mino=dict(f=dict(w=9,b=5,cv=10,cz=5),x=T.pinta('#2b62cf'),c=dict(chifre=[])))[r])
def marca(P,o,r,c,k):   # os sinais da tropa básica de hoje por cima da roupa da classe; crescem com o nível do peão
    import tropas as T
    F=o['f'];h=P['cabeca'][0];g=P['tronco'][0];ch=[q[0] for q in o['c'].get('ch') or []];elmo='elmo' in ch;tapa=set(ch)&{'elmo','capuz','pontudo','minerador','aviador'};B=T.lados(P);OS=T.OSSO
    pluma=lambda y=13:[h.caixa((-1,y,z),(1,y+1.5+3*np.sqrt(max(0,1-((z+1)/7.5)**2)),z+1),pix(T.T('azul')),var=.05) for z in range(-8,5)]
    if r=='humano' and elmo:pluma();h.caixa((-1,3,6),(1,12,7.4),OURO,METAL)
    if r=='humano' and not o.get('pe'):   # túnica azul com o leão
        y,z=F['q'],F['d'];T.mat(g,(-4,y+1,z-1),(4,y+F['h']-1,z+1),'azul',1,0);[ouro(g,(x,y+1,z-1),(x+1,y+F['h']-1,z+1.6)) for x in(-5,4)];[g.caixa((i-3,y+F['h']-5-j,z),(i-2,y+F['h']-4-j,z+1.6),OURO,METAL,var=.04) for j,l in enumerate(('#.##.#','######','#.##.#','######','.####.','.#..#.')) for i,q in enumerate(l) if q=='#']
    if r=='orc':
        if not tapa:h.cap((0,11,-4),(0,20,-8),2.2,1,T.fio('preto'),var=0)
        if k>1:[traco(a,[(s*x,3,z),(s*(x+2),8,z),(s*(x+1),13-abs(z)*.5,z)],2,.5,OS[2]) for s,a in B for x,z in(((1,-3),(4,2)) if k==3 else ((3,0),))]
    if r=='morto':
        g.elip((0,F['q']+8,0),(2.4,3,2),T.FV[1],LUZ,'novo',var=0)
        if elmo:pluma();[traco(h,[(s*6,9,0),(s*10,12,0),(s*11,17,1)],1.7,.6,OS[1]) for s in(-1,1)]
    if r=='elfo' and elmo:T.asas_elmo(h)
    if r=='anao' and elmo:pluma(12)
    if r=='goblin' and c!='sacerdote':
        q=G(40,40,60,20);f=pix(T.T('vermelho'));[q.livre((x0-2,-24,-30),(x0+3,2,2),lambda X,Y,Z:(abs(X-x0+np.sin(Z*.3))<1.7)&(abs(Y+1-Z*.3-np.sin(Z*.45+x0)*1.2)<1)&(-Z<L),f,var=.03) for x0,L in((-3,20),(2,14))];P['lenco']=(q,(0,F['q']+F['h'],-F['d']),'tronco');T.mat(h,(-6,-2,-6),(6,2,7),'vermelho',1,0)
    if r=='troll':
        T.espinhos(P,F,5,6)
        if not tapa:h.caixa((-5,10,-6),(5,12,5),pix(T.T('osso')),var=.04);[traco(h,[(s*5,11,2),(s*9,13,3),(s*10,18,5)],1.7,.5,OS[1]) for s in(-1,1)]
        if k>1:[T.caveira(a,s*2,4,5,1,1) for s,a in B]
    if r=='mino':
        T.chif(h,[(5,8,0),(11,9,1),(15,14,2),(14,20,4)],2.8,OS[2],((9,8.6,.6,3.2),));h.caixa((-3,-7,4),(3,-2,9),T.fio('ruivo'),modo='novo',var=0)
        if not tapa:h.livre((-6,6,-7),(6,14,5),lambda X,Y,Z:Y<11+acaso(X,Z)*3,T.fio('ruivo'),modo='novo',var=0)
def ficha(r,c,k,base=None):
    m,d,n=MOD[r];o=copy.copy(base if base is not None else base_(r));o['c']=dict(o.get('c') or {});H=r=='humano';[o.pop(q,None) for q in('q','golpe','omE','omD','om','Dz','E')];o['c'].pop('ch',None)
    D,E,t,ch,tr={'guerreiro':(GUE[r],None,'haste',('elmo','ferro'),None),'arqueiro':('flecha','arco' if H else 'arco_e' if r=='elfo' else 'arco_o','arco',('bandana','verdeesc'),'verdeesc'),'mago':(*CAJ[r],'magia',('pontudo','azul'),'marinho'),'invocador':('cajado_cav','raio_v','magia',('capuz','roxo'),'roxo'),
        'ladino':('faca','faca','duas',('capuz','preto'),'preto'),'sacerdote':('martelo_r' if r=='anao' else 'martelo',None,'lamina',('tiara',),'creme'),'guardiao':('lanca_o' if r in('orc','morto','goblin') else 'lanca_a','%s'%ESC[r],'haste',('elmo','aco'),'malha' if r in('anao','humano') else None),'engenheiro':('chave',None,'lamina',('minerador',),None),
        'bombardeiro':('bombag' if k==3 else 'bomba','dinamite','magia',('elmo','ferro'),'vermelho')}[c]
    if r=='goblin' and c=='mago':E='raio_v'
    if c=='sacerdote':o['golpe']='corte'
    o.update(D=D,tipo=t)
    if E:o['E']=E
    if tr and r not in('morto',):o['tr']=tr;o['mg']=tr if tr!='malha' else 'malha';o.pop('forte',None) if 0 else None
    if H and c not in('guerreiro','guardiao'):o['pe']=None;o['tr']=tr or 'azul'   # sem peitoral, para a cor da classe aparecer
    if c=='engenheiro':o['avental']='couroclaro'
    if c in('mago','invocador','sacerdote'):o['sa']=({'mago':'marinho','invocador':'roxo','sacerdote':'creme'}[c],9)
    if k>1:o['om']={'arqueiro':'couro','mago':None,'invocador':'pelo','ladino':'couro','sacerdote':'latao','engenheiro':'ferro'}.get(c,'aco')
    if k==3:o['om']='latao';o['cp']='azul';o['mo']='latao';o['bo']='latao'
    if not o.get('om'):o.pop('om',None)
    chs=[]
    if k==1:chs=[('capuz',ch[1])] if c in('ladino','invocador') else [('bandana','azul')] if c=='engenheiro' else []
    if k==2:chs=[ch]
    if k==3:chs=[{'guerreiro':('elmo','latao'),'guardiao':('elmo','latao'),'arqueiro':('asas',),'mago':('pontudo','roxo'),'sacerdote':('coroa',),'invocador':ch,'ladino':ch,'engenheiro':('aviador',),'bombardeiro':('elmo','latao')}[c]]+([('asas',)] if c in('guardiao',) else [('oculos_t',)] if c=='engenheiro' else [('tiara',)] if c=='mago' and 0 else [])
    if c=='bombardeiro':chs+= [('oculos_t',)]
    o['c']['ch']=chs
    if chs and chs[0][0] in('elmo','capuz','pontudo','minerador','aviador') and o['c'].get('cab'):q=o['c']['cab'];o['c']['cab']=(q[0],'curto') if q[1] in('moicano','coque','longo') else q
    return o
def faz_classe(r,c,k):
    if r=='anjo':
        paleta=gente2.PAL.copy()
        try:
            import r_anjos
            gente2.PAL.update(r_anjos.PALETA)
            return r_anjos.classe(c,k)
        finally:
            gente2.PAL.clear()
            gente2.PAL.update(paleta)
    o=ficha(r,c,k);nome=f'pm_{r}_{c}_{k}'
    if r=='demonio':import r_demonios;r_demonios.veste(o,c)
    P=pessoa(o);marca(P,o,r,c,k);Q,ex=golpes.tudo(P,o);grava(nome,{ps:[(P,q,E2*o.get('grande',1),(0,0,0))] for ps,q in Q.items()},extra=ex)
def monstros():
    import r_orcs as R;o=copy.deepcopy({k:v for k,v in R.ORCS['ogro'].items() if not callable(v)})
    t=dict(o,pele='orcama',D='clava',tanga=None,sa=('pelo',6),grande=.92);t.pop('q',None);t.pop('omE',None);t.pop('barriga',None);t['c']=dict(t['c'],cab=('castanho','longo',6),pint=None);faz_pessoa('pm_troglodita',t)
    b=dict(o,pele='orcazul',D='clava',grande=1.7,om='pelo',colar=1);b.pop('q',None);b['c']=dict(b['c'],cab=('fogo','moicano',6),chifre=[('touro','osso',1.1,8)]);faz_pessoa('pm_brutamontes',b)
    g=G(30,46,30,10);C=pix(('#6ae8a0','#94f6c0','#c4ffe0','#eafff6'));g.livre((-7,0,-7),(7,26,7),lambda X,Y,Z:np.hypot(X,Z)<np.where(Y>17,np.sqrt(np.maximum(0,49-(Y-19)**2)),6.4*(Y/17)**.5-(acaso(np.floor(X/2),np.floor(Z/2))*4)*(Y<6)),C,LUZ,var=0);[g.caixa((x,17,5),(x+2,21,8),'#0e3a2a') for x in(-4,2)];g.caixa((-2,12,5),(2,14,8),'#0e3a2a')
    a=lambda:(lambda q:(q.cap((0,0,0),(0,-9,3),2,1,'#94f6c0',LUZ),q)[-1])(G(12,30,16,20));P={'tronco':(g,(0,5,0),None),'bracoD':(a(),(-6,16,0),'tronco'),'bracoE':(a(),(6,16,0),'tronco')}
    grava('pm_espirito',{'parado':[(P,{'bracoD':(-30,0,-10),'bracoE':(-30,0,10)},E2*.9,(0,0,0))],'anda':[(P,{'tronco':(14,0,0),'bracoD':(-60,0,-10),'bracoE':(-60,0,10)},E2*.9,(0,0,0))],'golpe':[(P,{'tronco':(24,0,0),'bracoD':(-120,0,-6),'bracoE':(-100,0,6)},E2*.9,(0,0,0))]})
if __name__=='__main__':
    for a in sys.argv[1:]:
        if a=='monstros':monstros();continue
        r,*c=a.split(':')
        for q in(c or CLASSES):
            for k in(1,2,3):faz_classe(r,q,k)
