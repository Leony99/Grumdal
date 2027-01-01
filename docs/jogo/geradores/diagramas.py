# Gera os diagramas do projeto (menos a arquitetura, que se edita à mão): python docs/jogo/geradores/diagramas.py
# O código mostrado no fluxo é lido dos arquivos: se um trecho mudar de lugar, o script avisa.
import os,re
from xml.sax.saxutils import escape as X
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))
FU,CA,BO,TX,FR='#0d1117','#161b22','#30363d','#e6edf3','#8b949e'
AZ,VE,LA,RO,VM='#58a6ff','#3fb950','#f0883e','#bc8cff','#f85149'
class S:
    def __init__(s,w,h):s.w,s.h,s.o=w,h,[]
    def r(s,x,y,w,h,f=CA,b=BO,e=1.2,rx=8,tr=''):s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{b}" stroke-width="{e}"{" stroke-dasharray=%s"%chr(34)+tr+chr(34) if tr else ""}/>')
    def t(s,x,y,t,tam=14,cor=TX,p=400,a='start',mono=0):s.o.append(f'<text x="{x}" y="{y}" font-size="{tam}" fill="{cor}" font-weight="{p}" text-anchor="{a}"{" class=%sm%s"%(chr(34),chr(34)) if mono else ""} xml:space="preserve">{X(t)}</text>')
    def l(s,pts,cor=FR,tr=''):s.o.append(f'<polyline points="{" ".join("%s,%s"%p for p in pts)}" fill="none" stroke="{cor}" stroke-width="2"{" stroke-dasharray=%s5 5%s"%(chr(34),chr(34)) if tr else ""} marker-end="url(#s{cor[1:]})"/>')
    def salva(s,f):
        m=''.join(f'<marker id="s{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for c in(FR,AZ,VE,LA,RO,VM))
        open(os.path.join(R,'docs',f),'w',encoding='utf8',newline='\n').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" font-family="Segoe UI, Arial, sans-serif"><style>.m{{font-family:Consolas,Menlo,monospace;font-variant-ligatures:none}}</style><defs>{m}</defs><rect width="{s.w}" height="{s.h}" fill="{FU}"/>'+'\n'.join(s.o)+'</svg>');print(f,s.w,s.h)
# ---- pastas
P=[('Grumdal/','o projeto inteiro',0,TX),('Grumdal.exe','o launcher do Windows',1,FR),('README.md · AGENTS.md','entrada do projeto e contexto para IAs',1,FR),
('jogo/','o jogo, em Godot',1,AZ),('scripts/','telas, partida, modelos que se mexem',2,AZ),('blocos/','os modelos (.blo)',2,AZ),('miniaturas/ · interface/','fotos dos modelos e molduras',2,AZ),('dados/','textos, números e ícones',2,AZ),('shaders/ · sons/ · telas/','desenho na placa de vídeo, efeitos sonoros, cenas',2,AZ),
('regras/','as regras dos três jogos e o motor (Node.js)',1,VE),('pimpa.js · castelo.js · elfos.js','um arquivo de regras por jogo',2,VE),('itens.js','os 6 espaços de itens, para qualquer jogo',2,VE),('motor.js · ponte*.js','ligam as regras ao Godot',2,VE),('testa_*.js','os testes de cada jogo',2,VE),
('atualizador/','os launchers: Windows (C#) e Linux (Python)',1,LA),
('cubos/','código que desenha modelos e miniaturas (Python)',1,RO),
('ferramentas/','montar a versão, testar, gerar dados',1,RO),('godot/ · blender/','os programas, sem instalação',2,RO),
('servidor/','as salas do online (Node.js)',1,VE),('vps/','o servidor que entrega as versões',1,LA),('.github/workflows/','monta e publica a versão a cada envio',1,LA),
('docs/','segurança, ferramentas externas e diagramas',1,FR),
('pronto/','gerado pelo monta.py',1,LA),('Grumdal/','o jogo montado, para testar sem instalar',2,LA),('servidor/','o que vai para o servidor de atualizações',2,LA),
('imagens/ · provas/','artes aprovadas e fotos de conferência',1,FR),('modelos/','modelos antigos, do Blender: fora de uso',1,FR)]
s=S(1000,70+len(P)*34+30);s.t(30,42,'Pastas do projeto',22,TX,700);pai={}
for i,(n,d,k,c) in enumerate(P):
    y=70+i*34;x=30+k*34
    if k:py=pai[k-1];s.o.append(f'<path d="M{x-20} {py+26}V{y+14}H{x-4}" fill="none" stroke="{BO}" stroke-width="1.5"/>')
    pai[k]=y;s.r(x,y,300,27,CA,c if n.endswith('/') else BO);s.t(x+12,y+18,n,13.5,TX,600,mono=1);s.t(440,y+18,d,14,FR)
s.salva('jogo/estrutura-pastas.svg')
# ---- telas
s=S(1180,560);s.t(30,42,'Telas do jogo',22,TX,700);s.t(30,66,'Cada tela é um script em jogo/scripts/. Quem troca é o principal.gd.',14,FR)
def cx(x,y,n,arq,ls,c):
    s.r(x,y,250,76+len(ls)*20,CA,c,1.6);s.t(x+16,y+28,n,17,TX,700);s.t(x+16,y+48,arq,12.5,c,mono=1)
    for i,l in enumerate(ls):s.t(x+16,y+74+i*20,l,13,FR)
cx(30,110,'Launcher','Launcher.cs · linux.py',['Instala, atualiza e desinstala','Outro programa: abre o jogo'],LA)
cx(400,110,'Menu','tela_menu.gd',['Nome, criar sala ou entrar com código','Configurações: configuracoes.gd'],AZ)
cx(400,370,'Enciclopédia','tela_enciclopedia.gd',['Dados: catalogo.json, jogos.json','Modelos: blocos/*.blo'],AZ)
cx(770,110,'Sala','tela_sala.gd',['Jogo, mapa, times · rede.gd','Depois: raça e classe, ou lado'],AZ)
cx(770,370,'Partida','tela_partida.gd',['Dados: o motor, em regras/','Os três jogos'],VE)
s.l([(280,168),(398,168)],LA);s.t(339,158,'Jogar',13,LA,600,'middle');s.l([(650,150),(768,150)],AZ);s.t(709,140,'Criar sala',13,AZ,600,'middle');s.l([(770,190),(652,190)]);s.t(711,210,'Voltar',13,FR,400,'middle')
s.l([(500,226),(500,368)],AZ);s.t(488,300,'Enciclopédia',13,AZ,600,'end');s.l([(550,370),(550,228)]);s.t(562,300,'Voltar',13,FR)
s.l([(870,226),(870,368)],VE);s.t(858,300,'Começar e escolher',13,VE,600,'end');s.l([(930,370),(930,228)]);s.t(942,300,'Sair',13,FR)
s.t(30,530,'Na sala, o Começar abre a escolha de personagem; no online, ela dura até 30 segundos. Na partida, Esc abre a pausa.',13.5,FR)
s.salva('jogo/telas.svg')
# ---- pedidos do motor
Q=[('abrir','jogo, raça, times, força do computador, semente','mapa, cores, construções, painel','ao entrar na partida'),('q','tempo e quantos passos andar','tropas, tiros, efeitos; painel a cada 0,16 s','30 ou 10 vezes por segundo'),('cmd','o botão apertado','painel novo e avisos','ao apertar um botão'),('tecla','a tecla','igual ao cmd','atalhos'),('clique','botão do mouse e ponto do mapa','marca no chão, painel','clique no mapa ou no minimapa'),('caixa','quem ficou dentro da caixa','quem está selecionado','arrastar no mapa (Pimp My Peon)'),('carta','qual das três, ou "depois"','painel sem a cartinha','escolha da cartinha'),('olha','o botão embaixo do mouse','o balão com a explicação','passar o mouse'),('placar · pausa · ver','liga ou desliga','painel','Tab, Esc e assistir ao resto'),('esc','','fecha o que está aberto ou pede a pausa','tecla Esc')]
s=S(1240,176+len(Q)*46+90);s.t(30,42,'Pedidos do jogo ao motor',22,TX,700);s.t(30,66,'motor.gd (Godot) escreve uma linha de JSON; motor.js (Node.js) responde na mesma ordem. Quem atende é a ponte de cada jogo.',14,FR)
for x,h in((30,'Pedido'),(220,'Leva'),(600,'Traz'),(960,'Quando')):s.t(x+12,108,h,13,FR,700)
for i,(a,b,c,d) in enumerate(Q):
    y=122+i*46;s.r(30,y,1180,38,CA,BO);s.t(42,y+24,a,14,VE,700,mono=1);s.t(232,y+24,b,13.5);s.t(612,y+24,c,13.5);s.t(972,y+24,d,13.5,FR)
y=122+len(Q)*46+18;s.r(30,y,1180,84,CA,VM);s.t(46,y+26,'Vai em todo pedido durante a partida:',13.5,TX,600);s.t(320,y+26,'a câmera, o ponto do mapa e quem está embaixo do mouse.',13.5,FR);s.t(46,y+48,'Vem em toda resposta:',13.5,TX,600);s.t(320,y+48,'efeitos, avisos, sons e nomes de modelos novos.',13.5,FR);s.t(46,y+70,'Se der errado:',13.5,VM,600);s.t(320,y+70,'a resposta vem com t = "erro" e a mensagem; o próximo pedido segue normal.',13.5,FR)
s.salva('regras/pedidos.svg')
# ---- fluxo: comprar a Arma
def pega(arq,ini,fim=None,n=1):
    t=open(os.path.join(R,arq),encoding='utf8').read();i=t.find(ini);assert i>=0,(arq,ini);f=t.find(fim,i)+len(fim) if fim else t.find('\n',i);return t[i:f]
COR=re.compile(r"""(?P<c>//.*|(?<!\w)#.*)|(?P<s>'[^']*'|"[^"]*"|`[^`]*`)|(?P<k>\b(?:func|var|if|else|return|const|for|in|while|not|and|or|case|break|let|new|true|false|null|void|match|function|await)\b)|(?P<n>\b\d+(?:\.\d+)?\b)|(?P<f>\b\w+(?=\())""")
T=dict(c=FR,s='#a5d6ff',k='#ff7b72',n='#79c0ff',f='#d2a8ff')
def cod(s,x,y,l):
    o='';p=0
    for m in COR.finditer(l):o+=X(l[p:m.start()])+f'<tspan fill="{T[m.lastgroup]}">{X(m.group())}</tspan>';p=m.end()
    s.o.append(f'<text x="{x}" y="{y}" font-size="12.5" fill="{TX}" class="m" xml:space="preserve">{o+X(l[p:])}</text>')
g=pega
E=[(AZ,'1','O botão foi apertado','jogo/scripts/comando.gd',[g('jogo/scripts/comando.gd','if e is InputEventMouseButton','clicou.emit(id)')+' …'],['Cada botão sabe o próprio id: aqui, "arma".','O painel repassa o sinal para a tela da partida.'],None),
(AZ,'2','A tela monta o pedido','jogo/scripts/tela_partida.gd',[g('jogo/scripts/tela_partida.gd','func _comando'),'',g('jogo/scripts/tela_partida.gd','m.r = [','motor.pede(m)')],['Junta a câmera e o que está embaixo do mouse.','Vira { "t": "cmd", "k": "arma", … }.'],None),
(AZ,'3','O pedido sai do Godot','jogo/scripts/motor.gd',[g('jogo/scripts/motor.gd','_cano.store_buffer','_cano.flush()'),g('jogo/scripts/motor.gd','var t := _le(8)','_le(8)')+' …'],['Numa linha à parte, para a tela não travar.','A resposta começa com o tamanho, em 8 caracteres.'],'Processo parado → t = "erro"'),
(VE,'4','O motor entrega à ponte','regras/motor.js',[g('regras/motor.js','P.req = m;','return r;')],['A ponte é a do jogo aberto: ponte_pimpa.js.','Leva junto os efeitos e avisos (P.fx).'],'Exceção → t = "erro" com a mensagem'),
(VE,'5','A ponte lê o comando','regras/ponte_pimpa.js',[g('regras/ponte_pimpa.js',"case 'cmd':",'break;'),'',g('regras/ponte_pimpa.js','if (LOJA[k])',"som('nao');")+' msg(…) } }'],['"arma" está na loja: tenta comprar.','É a mesma função do jogo no navegador.'],'Sem ouro → som e aviso "Falta ouro."'),
(RO,'6','A regra decide','regras/pimpa.js',[g('regras/pimpa.js','J.comprar = (p, k) =>','return false;'),'  '+g('regras/pimpa.js','const [o, m] = LOJA[k].custo(p.up[k]); p.ouro','p.up[k]++;')+' recalc(p);','  '+g('regras/pimpa.js',"J.ev.push({ t: 'compra', p, k });",'return true;')+' };'],['Confere de novo se pode, cobra e sobe o nível.','Anota o acontecimento "compra".'],'Não pode → false, e nada muda'),
(VE,'7','A resposta é montada','regras/ponte_pimpa.js',[g('regras/ponte_pimpa.js',"if (m.t !== 'q') r.hud",'painelHud();')+' …'],['O painel inteiro, já com o preço novo.','O som sai no próximo passo, ao ler "compra".'],None),
(AZ,'8','A tela mostra','jogo/scripts/tela_partida.gd',[g('jogo/scripts/tela_partida.gd','mundo.novos(r.m); if r.has("hud")','painel.poe(r.hud)'),'…','_efeitos(r.fx)'],['Só o que mudou é redesenhado.','A tropa troca de modelo no próximo passo.'],None)]
W=1320;s=S(W,0);s.t(30,42,'Fluxo do código: comprar a Arma no Pimp My Peon',22,TX,700)
x=30
for c,n in((AZ,'Godot (desenha e recebe cliques)'),(VE,'Motor e ponte (Node.js)'),(RO,'Regras'),(VM,'Quando dá errado')):s.r(x,62,14,14,c,c,1,3);s.t(x+22,74,n,13.5,FR);x+=62+len(n)*7.4
s.t(30,104,'O caminho se repete em toda ordem: botão ou tecla → tela_partida.gd → motor.gd → motor.js → ponte → regra → painel.',14,TX)
y=126
import textwrap
for i,(c,n,t,arq,ls,ex,er) in enumerate(E):
    L=[]
    for l in ls:
        l=l.replace('\t','  ');q=textwrap.wrap(l,100,subsequent_indent='    ',drop_whitespace=True) if len(l)>100 else [l];L+=q
    h=max(70+len(L)*19,122);s.r(30,y,W-60,h,CA,c,1.4);s.o.append(f'<circle cx="58" cy="{y+27}" r="14" fill="{c}"/>');s.t(58,y+32,n,14,FU,700,'middle');s.t(82,y+32,t,16,TX,700);s.t(850,y+32,arq,12.5,c,600,'end',1)
    s.r(46,y+44,810,h-56,FU,BO,1,6)
    for k,l in enumerate(L):cod(s,58,y+64+k*19,l)
    for k,l in enumerate(ex):s.t(880,y+32+k*22,l,13.5,FR)
    if er:s.r(880,y+h-46,390,30,FU,VM,1.2,6);s.t(894,y+h-26,er,13,VM,600)
    if i<len(E)-1:s.l([(58,y+h),(58,y+h+24)],c)
    y+=h+26
s.r(30,y,W-60,64,CA,VM);s.t(46,y+27,'Caminho do erro',15,VM,700);s.t(200,y+27,'Compra recusada: a regra devolve false, a ponte escolhe a frase, e o painel mostra o aviso em vermelho com o som de "não".',13.5,TX);s.t(200,y+49,'Falha no motor: a resposta vem com t = "erro"; a tela anota o erro e continua pedindo os próximos passos.',13.5,TX)
s.h=y+90;s.salva('jogo/fluxo.svg')
