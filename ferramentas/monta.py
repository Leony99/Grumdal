# Monta a pasta que o jogador recebe (pronto/Grumdal) e a que vai para o servidor de atualizações (pronto/servidor).
#   python ferramentas/monta.py 0.1.0 "O que mudou nesta versão"
# Um pacote por raça e por tipo: quem já tem o jogo só baixa os que mudaram.
import sys,os,json,re,subprocess,hashlib,glob,shutil,zipfile
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));J=os.path.join(R,'jogo');P=os.path.join(R,'pronto');D=os.path.join(P,'Grumdal','dados');S=os.path.join(P,'servidor');ver,notas=(sys.argv+[''])[1:3]
assert ver=='visual' or re.fullmatch(r'\d+\.\d+\.\d+',ver),'versão no formato 0.1.0'
G=glob.glob(os.path.join(R,'ferramentas/godot/*win64_console.exe'))[0];E=G.replace('_console','')
os.makedirs(D,exist_ok=True);os.makedirs(S,exist_ok=True)
# o visual do atualizador é o mesmo do jogo
A=os.path.join(R,'atualizador');os.makedirs(os.path.join(A,'interface'),exist_ok=True);shutil.copyfile(os.path.join(J,'scripts/estilo.gd'),os.path.join(A,'estilo.gd'))
for f in('painel.png','bot.png','verde.png','cinza.png','vaga.png','vs.png','sel.png','letreiro.png','fundo.webp'):shutil.copyfile(os.path.join(J,'interface',f),os.path.join(A,'interface',f))
if sys.argv[1]=='visual':sys.exit()
subprocess.run([G,'--headless','--path',J,'--import'],capture_output=True);subprocess.run([G,'--headless','--path',os.path.join(R,'atualizador'),'--import'],capture_output=True)
cat=json.load(open(os.path.join(J,'dados/catalogo.json'),encoding='utf8'));dono={i['id']:r['id'] for r in cat for g in r['grupos'] if g['tipo']=='unidades' for i in g['itens']}
def lista(raiz,pacote):
    L={}
    for d,sub,fs in os.walk(raiz):
        sub[:]=sorted(q for q in sub if q not in('editor','shader_cache'))
        for f in sorted(fs):
            c=os.path.join(d,f);r=os.path.relpath(c,raiz).replace('\\','/')
            if (raiz==A and r.endswith(('.cs','.py'))) or r.startswith('.godot/imported/') or r.startswith(('blocos/cena_','blocos/zz_')) or r.endswith(('.md5','.uid.bak','.md','pagina.html','endereco-publico.txt')):continue
            if f+'.import' in fs and f!='icone.svg':continue          # vai só a versão já preparada pelo Godot
            q=pacote(r);L.setdefault(q,[]).append(['res://'+r,c])
            if f.endswith('.import'):
                for m in set(re.findall(r'res://(\.godot/imported/[^"]+)',open(c,encoding='utf8').read())):
                    if os.path.exists(os.path.join(raiz,m)):L[q].append(['res://'+m,os.path.join(raiz,m)])
    return L
def pacote(r):
    n=os.path.basename(r).split('.')[0]
    if r.startswith('blocos/') and n in dono:return 'unidades-%s.pck'%dono[n]
    if r.startswith('blocos/') and not n.startswith('lt_'):return 'construcoes-%s.pck'%n.split('_')[0]
    return 'base.pck'
L={os.path.join(D,k):v for k,v in lista(J,pacote).items()};L[os.path.join(P,'Grumdal','Grumdal.pck')]=lista(os.path.join(R,'atualizador'),lambda r:'x')['x']
# o motor das partidas: o node.exe e as regras. O jogo copia tudo para user://motor quando a versão muda
M=[[os.path.basename(f),f] for f in sorted(glob.glob(os.path.join(R,'regras','*.js'))) if not os.path.basename(f).startswith(('prova','testa_'))]+[['node.exe.bin',shutil.which('node')]];assert M[-1][1],'falta o Node.js'
h=hashlib.sha256()
for n,f in M:h.update(n.encode()+open(f,'rb').read())
mv=os.path.join(P,'motor-versao.txt');open(mv,'w').write(h.hexdigest());L[os.path.join(D,'node.pck')]=[['res://motor/'+n,f] for n,f in M[-1:]]   # à parte: são 94 MB que quase nunca mudam
L[os.path.join(D,'motor.pck')]=[['res://motor/'+n,f] for n,f in M[:-1]]+[['res://motor/versao.txt',mv]]
arq=os.path.join(P,'lista.json');json.dump({k.replace('\\','/'):[[a,b.replace('\\','/')] for a,b in v] for k,v in L.items()},open(arq,'w',encoding='utf8'));print(''.join(l+'\n' for l in subprocess.run([G,'--headless','-s',os.path.join(R,'ferramentas/empacota.gd'),'--',arq],capture_output=True,text=True,encoding='utf8').stdout.splitlines() if 'PACOTE' in l or 'rror' in l));os.remove(arq);os.remove(mv)
F=[]
for f in sorted(os.listdir(D)):
    c=os.path.join(D,f)
    if not f.endswith('.pck'):continue
    if c not in L:os.remove(c);continue
    F.append(dict(nome=f,tam=os.path.getsize(c),sha256=hashlib.file_digest(open(c,'rb'),'sha256').hexdigest()))
if not os.path.exists(os.path.join(D,'endereco.txt')):open(os.path.join(D,'endereco.txt'),'w').close()
x=os.path.join(P,'Grumdal','Grumdal.exe')
if not os.path.exists(x) or os.path.getsize(x)!=os.path.getsize(E):shutil.copyfile(E,x)
# O executável baixado é independente da pasta de desenvolvimento.
from launcher import compilar
compilar(os.path.join(R,'Grumdal.exe'))
# o que vai para o servidor: os pacotes, a página de download e o launcher para quem ainda não tem o jogo
for f in os.listdir(S):os.remove(os.path.join(S,f))
shutil.copyfile(os.path.join(R,'Grumdal.exe'),os.path.join(S,'Grumdal.exe'))
for a in F:shutil.copyfile(os.path.join(D,a['nome']),os.path.join(S,a['nome']))
shutil.copyfile(os.path.join(A,'pagina.html'),os.path.join(S,'index.html'))
for f in('fundo.webp','letreiro.png'):shutil.copyfile(os.path.join(J,'interface',f),os.path.join(S,f))
with zipfile.ZipFile(os.path.join(S,'Grumdal-launcher.zip'),'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for n,c in(('Grumdal.exe',x),('Grumdal.pck',os.path.join(P,'Grumdal','Grumdal.pck')),('dados/endereco.txt',os.path.join(A,'endereco-publico.txt'))):   # data fixa: sem mudança, sai o mesmo arquivo
        q=zipfile.ZipInfo('Grumdal/'+n,(2026,1,1,0,0,0));q.compress_type=zipfile.ZIP_DEFLATED;q.external_attr=0o644<<16;z.writestr(q,open(c,'rb').read())
# o servidor de salas, com as mesmas regras desta versão: a VPS abre e liga sozinha
V=os.path.join(R,'servidor');Z=[('servidor/'+f,os.path.join(V,f)) for f in('servidor.js','salas.js')]+[('regras/'+n+'.js',os.path.join(R,'regras',n+'.js')) for n in('castelo','elfos','elfos_mapas','elfos_tabela','equipes','itens','pimpa','protocolo','racas')]
W=os.path.join(V,'node_modules','ws');assert os.path.exists(W),'rode antes: npm ci --prefix servidor'
Z+=[('servidor/node_modules/ws/'+os.path.relpath(c,W).replace('\\','/'),c) for c in sorted(glob.glob(os.path.join(W,'**','*'),recursive=True)) if os.path.isfile(c) and not c.endswith('.md')]
with zipfile.ZipFile(os.path.join(S,'salas.zip'),'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for n,c in Z:q=zipfile.ZipInfo(n,(2026,1,1,0,0,0));q.compress_type=zipfile.ZIP_DEFLATED;q.external_attr=0o644<<16;z.writestr(q,open(c,'rb').read())
ficha=lambda f:dict(nome=f,tam=os.path.getsize(os.path.join(S,f)),sha256=hashlib.file_digest(open(os.path.join(S,f),'rb'),'sha256').hexdigest())
lin=('Grumdal.AppImage','linux.zip') if os.path.isfile(os.path.join(P,'linux','Grumdal.AppImage')) else ()
for nome in lin:shutil.copyfile(os.path.join(P,'linux',nome),os.path.join(S,nome))
# O manifesto mantém o histórico mesmo depois que o GitHub limpa as versões antigas.
anterior=os.environ.get('GRUMDAL_ANTERIOR')
if anterior:
    with open(anterior,encoding='utf-8-sig') as arq: antes=json.load(arq)
    notas += '\n\nVersão '+antes['versao']+'\n'+antes.get('notas','')
    if antes['versao']=='0.6.19':
        notas += """

Versão 0.6.18
Tamanho e bots por time, caminhos no Unificado e placar com rolagem.

Versão 0.6.17
Modo Unificado, ajustes de classes e dificuldade Mogador nos três jogos.

Versão 0.6.16
Bombardeiro com Carga de cerco nas nove raças do Pimp My Peon.

Versão 0.6.15
Castle Wars com 24 wisps por jogador, além dos wisps das cartas."""
V=json.dumps(dict(versao=ver,notas=notas,arquivos=F,site=[ficha(f) for f in('index.html','fundo.webp','letreiro.png','Grumdal.exe','Grumdal-launcher.zip','salas.zip')+lin]),ensure_ascii=False,indent=1)
for d in(D,S):open(os.path.join(d,'versao.json'),'w',encoding='utf8',newline='\n').write(V)
print('versão',ver,'-',len(F),'pacotes,',round(sum(a['tam'] for a in F)/1e6),'MB; launcher,',round(os.path.getsize(os.path.join(S,'Grumdal.exe'))/1000),'KB')
