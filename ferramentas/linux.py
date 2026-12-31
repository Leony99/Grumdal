"""Monta o AppImage e os dois executáveis nativos. Execute em Linux (linux.Dockerfile)."""
import hashlib, os, shutil, subprocess, sys, tarfile, tempfile, urllib.request, zipfile
from pathlib import Path

FONTES={
 'godot.zip':('https://github.com/godotengine/godot/releases/download/4.8-stable/Godot_v4.8-stable_linux.x86_64.zip','df6cc1aa1dab73ae61bfe9607a4cbcd8e9d8312f1c2792bc7234c2c3bb3b8893'),
 'node.tar.xz':('https://nodejs.org/dist/v24.22.1/node-v24.22.1-linux-x64.tar.xz','6c172a9ab6718f7b801fb5a7bd486af2ee5e32758086a04b84fcce2aa77095e6'),
 'runtime':('https://github.com/AppImage/type2-runtime/releases/download/continuous/runtime-x86_64','617aa77314d57c8b8e4fae9c3f0b35af7b30d5529cb69e98f64f92510ed98a46')
}
def baixar(cache):
    cache.mkdir(exist_ok=True,parents=True)
    for nome,(url,h) in FONTES.items():
        p=cache/nome
        if not p.exists():
            urllib.request.urlretrieve(url,p)
        if hashlib.sha256(p.read_bytes()).hexdigest()!=h:
            raise ValueError('Confira a versão e a soma de '+nome)

def montar(cache,saida):
    from launcher import imagens,A,R
    from PIL import Image
    saida.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp)
        with zipfile.ZipFile(cache/'godot.zip') as z:
            (t/'Grumdal').write_bytes(z.read('Godot_v4.8-stable_linux.x86_64'))
        with tarfile.open(cache/'node.tar.xz') as tar:
            (t/'node').write_bytes(tar.extractfile('node-v24.22.1-linux-x64/bin/node').read())
        with zipfile.ZipFile(saida/'linux.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
            for nome in ['Grumdal','node']:
                p=t/nome
                p.chmod(0o755)
                subprocess.run([p,'--version'],check=True)
                info=zipfile.ZipInfo(nome,(2026,1,1,0,0,0))
                z.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=5)
        base=t/'artes'
        base.mkdir()
        for k,img in imagens():
            img.save(base/(k+'.png'))
        Image.open(R/'jogo/miniaturas/guardiao.webp').crop((62,51,187,176)).resize((128,128)).save(base/'icone.png')
        shutil.copy(A/'endereco-publico.txt',base)
        subprocess.run([sys.executable,'-m','PyInstaller','--noconfirm','--name','AppRun','--add-data',str(base)+':.',str(A/'linux.py')],cwd=t,check=True)
        app=t/'dist/AppRun'
        shutil.copy(base/'icone.png',app/'grumdal.png')
        (app/'.DirIcon').symlink_to('grumdal.png')
        (app/'grumdal.desktop').write_text('[Desktop Entry]\nName=Grumdal\nType=Application\nExec=AppRun\nIcon=grumdal\nCategories=Game;StrategyGame;\nTerminal=false\n')
        subprocess.run(['mksquashfs',app,t/'app.sqfs','-noappend','-all-root','-processors','1','-comp','gzip','-no-progress'],check=True)
        destino=saida/'Grumdal.AppImage'
        with destino.open('wb') as f:
            for parte in [cache/'runtime',t/'app.sqfs']:
                with parte.open('rb') as b:
                    shutil.copyfileobj(b,f)
        destino.chmod(0o755)
        subprocess.run([destino,'--appimage-extract','grumdal.desktop'],cwd=t,check=True)
        assert (t/'squashfs-root/grumdal.desktop').exists()
if __name__=='__main__':
    cache=Path(sys.argv[1]).resolve()
    baixar(cache)
    if len(sys.argv)>2:
        montar(cache,Path(sys.argv[2]).resolve())
