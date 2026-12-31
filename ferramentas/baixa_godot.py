# Baixa o Godot para ferramentas/godot e confere a soma (godot.sha256). Usado na montagem do GitHub.
import hashlib,io,os,sys,urllib.request,zipfile
try:
    A=os.path.dirname(os.path.abspath(__file__));D=os.path.join(A,'godot');V='4.8-stable';os.makedirs(D,exist_ok=True)
    b=urllib.request.urlopen(f'https://github.com/godotengine/godot/releases/download/{V}/Godot_v{V}_win64.exe.zip',timeout=120).read();z=zipfile.ZipFile(io.BytesIO(b))
    for l in open(os.path.join(A,'godot.sha256')):
        s,n=l.split();c=z.read(n);h=hashlib.sha256(c).hexdigest()
        if h!=s:sys.exit(f'::error::soma diferente em {n}: {h}')
        open(os.path.join(D,n),'wb').write(c);print('ok',n)
except Exception as e:sys.exit(f'::error::{type(e).__name__}: {e}')
