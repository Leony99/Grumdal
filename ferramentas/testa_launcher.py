"""Usa um servidor de teste e um perfil temporário, separados dos dados do jogador."""
from launcher import compilar, R
from pathlib import Path
import tempfile, json, os, hashlib, threading, subprocess, http.server, shutil, sys
with tempfile.TemporaryDirectory(prefix='grumdal-') as t:
    t=Path(t)
    s=R/'pronto/servidor'
    exe=t/'Grumdal.exe'
    compilar(exe, R/'ferramentas/TesteLauncher.cs')
    v=json.loads((s/'versao.json').read_text(encoding='utf8'))
    baixas=[]
    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def do_GET(self):
            n=self.path[1:]
            if n=='versao.json':
                c=json.loads(json.dumps(v))
                if (t/'proxima').exists():
                    c['versao']='99.0.0'
                    a=next(x for x in c['arquivos'] if x['nome']=='motor.pck')
                    a.update(tam=4,sha256=hashlib.sha256(b'test').hexdigest())
                    if (t/'ruim').exists():a['sha256']='a'*64
                data=json.dumps(c).encode()
            else:
                assert n in [a['nome'] for a in v['arquivos']+v['site']]
                baixas.append(n)
                data=b'test' if (t/'proxima').exists() and n=='motor.pck' else (s/n).read_bytes()
            self.send_response(200);self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler)
    threading.Thread(target=srv.serve_forever,daemon=True).start()
    p=subprocess.run([exe],env=dict(os.environ,GRUMDAL_TESTE_RAIZ=str(t),GRUMDAL_TESTE_SITE='http://127.0.0.1:'+str(srv.server_port)),timeout=180)
    srv.shutdown()
    print((t/'resultado.txt').read_text(encoding='utf8'))
    if len(sys.argv)>1:
        for img in t.glob('*.png'):shutil.copy(img,sys.argv[1])
    assert not p.returncode and baixas.count('base.pck')==2 and baixas.count('motor.pck')==4
