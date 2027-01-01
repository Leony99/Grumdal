# Monta regras/ponte_elfos.js: a lógica da tela original do Troll and Elves, copiada, com o que é do navegador trocado pela ponte.
#   python ferramentas/faz_ponte_elfos.py      (lê ../Struplay, só para leitura, e as partes daqui em ferramentas/ponte_elfos.partes.js)
import os,re
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
o=open(os.path.join(R,'../Struplay/site/troll-and-elves/jogo.js'),encoding='utf8').read();p=open(os.path.join(R,'ferramentas/ponte_elfos.partes.js'),encoding='utf8').read()
def pega(a,b,*trocas):
    assert o.count(a)==1,(o.count(a),a);i=o.index(a);s=o[i:o.index(b,i)]
    for x,y in trocas:
        assert x in s,x;s=s.replace(x,y)
    return s.rstrip()+'\n'
V={
'PAINEL':pega('// os botões mudam quando','for (const i of [\'grupos\'',("Lobby.vitrine(false); corpo.className = 'jogo ' + ({ troll: 'troll', elfo: 'elfo' }[papel] || 'bicho'); ",'')),
'ALVO':pega('const ehObra = k','\n/* ---------- o Elfo caiu'),
'CARTAS':pega('let escolheu = false;',"$('cartas').addEventListener",("tela.focus({ preventScroll: true }); ",'')),
'DICAS':pega('const DICAS =','let alvoB = null, segurou'),
'HUD':pega('const escreve = ','const barra = '),
'HUD2':pega('function hud() {','const nivelBt',(" mini();",'')),
'AVISO':pega('// o Troll sabe no que','/* ---------- minimapa'),
'LEMBRA':pega('// o Troll lembra no minimapa','function mini() {'),
'CANTO':pega('const canto = g','function alvoEm('),
'ARVORE':pega('// a árvore livre mais perto','let cx = null',('M.chao(...nd(x, y))','M.chao()')),
'EVENTOS':pega('let ultAtaque = -99;',"$('f-denovo').onclick",("$('f-denovo').focus(); ",''),('não tiver uma Mina de Ouro','não tiver uma Casa')),
}
V['DICAS']=re.sub(r'const cartao = .*\n','',V['DICAS'])
V['DICAS']=V['DICAS'].replace("'Normal', 'Bravo'][v]", "'Normal', 'Bravo', 'Mogador'][v]").replace("decide rápido. Os aliados jogam normal.'];", "decide rápido. Os aliados jogam normal.', 'Os adversários recebem 2,75 vezes os recursos e reagem em frações de segundo.'];")
for k in V: V[k]=V[k].replace('Um Ent. Longe','Um druida. Longe')   # aqui o Elfo é o druida
for k,v in V.items():
    assert p.count('//@'+k+'\n')==1,k;p=p.replace('//@'+k+'\n',v)
open(os.path.join(R,'regras/ponte_elfos.js'),'w',encoding='utf8',newline='\n').write(p);print('ponte_elfos.js',len(p)//1000,'KB')
