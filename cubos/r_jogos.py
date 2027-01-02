# personagens que só existem no Pimp My Peon: python r_jogos.py [raças | monstros] → pm_<raça>_<classe>_<1..3> e pm_troglodita, pm_brutamontes, pm_espirito
import sys,copy,importlib,gente2,armas2,golpes,racas2
from armas2 import *
gente2.arma2=armas2.arma
MOD=dict(orc=('r_orcs','ORCS','bruto'),morto=('r_mortos','MORTOS','esqueleto'),elfo=('r_elfos','ELFOS','lamina'),anao=('r_anoes','ANOES','guardiao'),demonio=('r_demonios','DEM','diabrete'),goblin=('r_goblins','GOBS','trombadinha'),troll=('r_trolls','TROLLS','brigao'),mino=('r_minos','MINOS','machadeiro'),humano=('gente2','HUM','recruta'))
GUE=dict(humano='espada_g',orc='machadao',morto='machado_d',elfo='glaive',anao='machado_d',demonio='espada_fogo',goblin='clava',troll='machado_rei',mino='machado_mino')
CAJ=dict(humano=('cajado_sol','estrela_mao'),orc=('cajado_osso','raio_v'),morto=('cajado_gelo','raio_g'),elfo=('cajado_galho','luz_folha'),anao=('cajado_runa','runas_mao'),demonio=('cajado_brasa','fogo_mao'),goblin=('cajado_vodu','raio_v'),troll=('cajado_vodu','raio_v'),mino=('cajado_estrela','estrela_mao'))
ESC=dict(humano='escudo_t',orc='escudo_caveira',morto='escudo_caveira',elfo='escudo_o',anao='escudo_redondo',demonio='escudo_demonio',goblin='escudo_redondo',troll='escudo_caveira',mino='escudo_mino')
CLASSES=('guerreiro','arqueiro','mago','invocador','ladino','sacerdote','guardiao','engenheiro','bombardeiro')
def ficha(r,c,k,base=None):
    m,d,n=MOD[r];o=copy.copy(base if base is not None else getattr(importlib.import_module(m),d)[n]);o['c']=dict(o.get('c') or {});H=r=='humano';[o.pop(q,None) for q in('q','golpe','omE','omD','om','Dz','E')];o['c'].pop('ch',None)
    D,E,t,ch,tr={'guerreiro':(GUE[r],None,'haste',('elmo','ferro'),None),'arqueiro':('flecha','arco' if H else 'arco_e' if r=='elfo' else 'arco_o','arco',('bandana','verdeesc'),'verdeesc'),'mago':(*CAJ[r],'magia',('pontudo','azul'),'marinho'),'invocador':('cajado_cav','raio_v','magia',('capuz','roxo'),'roxo'),
        'ladino':('faca','faca','duas',('capuz','preto'),'preto'),'sacerdote':('martelo_r' if r=='anao' else 'martelo',None,'lamina',('tiara',),'creme'),'guardiao':('lanca_o' if r in('orc','morto','goblin') else 'lanca_a','%s'%ESC[r],'haste',('elmo','aco'),'malha' if r in('anao','humano') else None),'engenheiro':('chave',None,'lamina',('minerador',),None),
        'bombardeiro':('bombag' if k==3 else 'bomba','dinamite','magia',('elmo','ferro'),'vermelho')}[c]
    if r=='goblin' and c=='mago':E='raio_v'
    if c=='sacerdote':o['golpe']='corte'
    o.update(D=D,tipo=t)
    if E:o['E']=E
    if tr and r not in('morto',):o['tr']=tr;o['mg']=tr if tr!='malha' else 'malha';o.pop('forte',None) if 0 else None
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
    if H:
        o['chapeu']='capuz' if chs and chs[0][0]=='capuz' else None;o['cab']=o.get('cab') or ('castanho','curto');o['_ch']=[q for q in chs if q[0]!='capuz']
    else:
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
    if r!='humano':faz_pessoa(nome,o);return
    P=gente2.pessoa2(o);h=P['cabeca'][0];[racas2.chapeu(h,q,5,10,5,5) for q in o['_ch']];Q,ex=golpes.tudo(P,o);grava(nome,{ps:[(P,q,E2,(0,0,0))] for ps,q in Q.items()},extra=ex)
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
