"""Executado no Xvfb. Não usa o perfil de quem está desenvolvendo."""
from pathlib import Path
import os,sys,json,functools,http.server,threading,tempfile,subprocess,time,shutil
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'atualizador'))

def validar(pacotes,saida,t):
    import linux as l
    copia=t/'Grumdal.AppImage'
    shutil.copy(saida/copia.name,copia)
    copia.chmod(0o755)
    proc=subprocess.Popen([copia,'--appimage-extract-and-run'],start_new_session=True)
    try:
        for _ in range(60):
            if proc.poll()!=None: raise RuntimeError('AppImage fechou antes de abrir')
            if '"Grumdal"' in subprocess.check_output(['xwininfo','-root','-tree'],text=True):
                print('ok janela do AppImage',flush=True)
                break
            time.sleep(.25)
        else: raise RuntimeError('Janela do launcher não abriu')
    finally:
        if proc.poll() is None:
            import signal
            os.killpg(proc.pid,signal.SIGTERM)
            proc.wait(10)
    if not pacotes:
        return
    web=t/'web';web.mkdir()
    v=json.loads((pacotes/'versao.json').read_text())
    for a in v['arquivos']:
        (web/a['nome']).symlink_to(pacotes/a['nome'])
    z=saida/'linux.zip'
    (web/z.name).symlink_to(z)
    v['site']=[dict(nome=z.name,tam=z.stat().st_size,sha256=l.soma(z))]
    (web/'versao.json').write_text(json.dumps(v))
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=web))
    threading.Thread(target=srv.serve_forever,daemon=True).start()
    l.SITE='http://127.0.0.1:'+str(srv.server_port)
    l.CONFIG.mkdir(parents=True,exist_ok=True)
    pai=t/'Meus jogos';pai.mkdir()
    p=l.destino(pai)
    l.instalar(p,l.consultar(),lambda n,m:None)
    assert l.instalado(p) and not (p/'dados/node.pck').exists()
    print('ok instalação',flush=True)
    for nome in ['elfos','castelo','pimpa']:
        foto=t/(nome+'.png')
        r=subprocess.run([p/'Grumdal','--main-pack',p/'dados/base.pck','--windowed','--resolution','800x450','--audio-driver','Dummy','--max-fps','12','--','--tela','partida:'+nome+':1',foto],cwd=p,capture_output=True,timeout=300)
        log=(r.stdout+r.stderr).decode(errors='replace')
        print(log[:1400],flush=True)
        assert not r.returncode and foto.is_file() and 'SCRIPT ERROR' not in log and 'A partida não abriu' not in log
        if os.environ.get('FOTOS'):shutil.copy(foto,os.environ['FOTOS'])
    v['versao']='88.0.0'
    (web/'versao.json').write_text(json.dumps(v))
    l.instalar(p,l.consultar(),lambda n,m:None)
    assert l.instalado(p)['versao']=='88.0.0'
    srv.shutdown()
    (pai/'pessoal').write_text('ok')
    l.remover()
    assert not p.exists() and (pai/'pessoal').exists() and copia.exists()
    print('ok atualização e remoção')
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp)
        os.environ.update(HOME=tmp,XDG_CONFIG_HOME=tmp+'/config',XDG_DATA_HOME=tmp+'/data',XDG_CACHE_HOME=tmp+'/cache',LP_NUM_THREADS='1')
        validar(Path(sys.argv[2]).resolve() if len(sys.argv)>2 else None,Path(sys.argv[1]).resolve(),t)
