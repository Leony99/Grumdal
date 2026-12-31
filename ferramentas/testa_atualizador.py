# Confere o atualizador com um servidor falso neste computador: do zero, sem novidade, versão nova, arquivo com defeito, lista maliciosa e servidor fora do ar.
import os,sys,json,shutil,subprocess,threading,tempfile,http.server,functools,hashlib
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));X=os.path.join(R,'pronto/Grumdal/Grumdal.exe');T=tempfile.mkdtemp();S=os.path.join(T,'servidor');D=os.path.join(T,'dados');os.makedirs(D);shutil.copytree(os.path.join(R,'pronto/servidor'),S)
pedidos=[]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pedidos.append(s.path)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=S));threading.Thread(target=srv.serve_forever,daemon=True).start();porta=srv.server_port
open(os.path.join(D,'endereco.txt'),'w').write('http://127.0.0.1:%d'%porta)
foto=os.path.join(R,'provas','atualizador.png');ruim=0
def roda(nome,espera,baixa=None,f='x.png'):
    global ruim
    pedidos.clear();r=subprocess.run([X,'--windowed','--position','80,80','--','--dados',D,'--teste',foto if f=='foto' else os.path.join(T,f)],capture_output=True,text=True,encoding='utf8',errors='replace',timeout=15);o=[l for l in r.stdout.splitlines() if l.startswith('ESTADO')];o=o[0] if o else 'SEM RESPOSTA '+r.stdout[-300:]+r.stderr[-600:]
    b=sorted(p[1:] for p in pedidos if p.endswith('.pck'));ok=all(e in o for e in espera) and (baixa is None or b==baixa);ruim+=not ok;print('ok ' if ok else 'RUIM',nome,'|',o,'|',b)
v=json.load(open(os.path.join(S,'versao.json'),encoding='utf8'));grava=lambda q:json.dump(q,open(os.path.join(S,'versao.json'),'w',encoding='utf8'),ensure_ascii=False);todos=sorted(a['nome'] for a in v['arquivos'])
roda('do zero',['Atualizado','jogar true'],todos);roda('sem novidade',['mais nova','jogar true'],[],'foto')
a=v['arquivos'][0];c=os.path.join(S,a['nome']);b=open(c,'rb').read()+b'mais';open(c,'wb').write(b);v2=json.loads(json.dumps(v));v2['versao']='9.0.1';v2['arquivos'][0].update(tam=len(b),sha256=hashlib.sha256(b).hexdigest());grava(v2);roda('versão nova: só o que mudou',['Atualizado','9.0.1','jogar true'],[a['nome']])
v3=json.loads(json.dumps(v2));v3['versao']='9.0.2';v3['arquivos'][0]['sha256']='0'*64;grava(v3);roda('arquivo com defeito não entra',['defeito','jogar true'],[a['nome']])
assert hashlib.sha256(open(os.path.join(D,a['nome']),'rb').read()).hexdigest()==v2['arquivos'][0]['sha256'],'o arquivo bom foi trocado'
v4=json.loads(json.dumps(v2));v4['arquivos'][0]['nome']='../fora.pck';grava(v4);roda('nome malicioso',['veio errada','jogar true'],[])
srv.shutdown();srv.server_close();roda('servidor fora do ar',['Não consegui falar','jogar true'],[])
open(os.path.join(D,'endereco.txt'),'w').write('http://exemplo.invalid');roda('endereço sem cadeado',['recusado'],[])
shutil.rmtree(T,ignore_errors=True);print('RUINS:',ruim);sys.exit(ruim>0)
