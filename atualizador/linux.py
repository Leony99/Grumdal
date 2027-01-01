"""Launcher independente do Grumdal para Linux x86-64."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import queue
import re
import shutil
import subprocess
import threading
import tkinter as tk
from tkinter import filedialog, messagebox
import urllib.request
import zipfile

ARTES = Path(__file__).resolve().parent
SITE = (ARTES / 'endereco-publico.txt').read_text().strip().rstrip('/')
DADOS = Path(os.environ.get('XDG_DATA_HOME') or Path.home()/'.local/share')
CONFIG = Path(os.environ.get('XDG_CONFIG_HOME') or Path.home()/'.config') / 'grumdal'
PERFIL = DADOS/'godot/app_userdata/Grumdal'
NATIVOS = {'Grumdal': '282e94c68452b889e85f8ce42bc08ddc3bab8fce0633c567ddd4856c02e1942a',
           'node': 'e32e2d16081cf644f88392934288086e7662529d0d43277c34f7aad2207cfafb'}
MARCA = '.grumdal-instalacao'
REGISTRO = CONFIG/'instalacao.json'

def exigir(ok, texto):
    if not ok:
        raise ValueError(texto)

def soma(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1024*1024), b''):
            h.update(b)
    return h.hexdigest()

def conferir(d):
    exigir(re.fullmatch(r'\d+\.\d+\.\d+', d['versao']), 'Versão inválida.')
    itens = [a for a in d['arquivos'] if a['nome'] != 'node.pck']
    for a in itens:
        exigir(re.fullmatch(r'[a-z0-9_-]{1,40}\.pck', a['nome']), 'Nome inválido.')
    itens += [a for a in d['site'] if a['nome'] == 'linux.zip']
    nomes = set(a['nome'] for a in itens)
    exigir({'linux.zip','base.pck','motor.pck'} <= nomes and len(nomes)==len(itens)<=150, 'Versão Linux incompleta.')
    for a in itens:
        exigir(0 < a['tam'] <= 2_000_000_000 and re.fullmatch('[a-f0-9]{64}',a['sha256']), 'Pacote inválido.')
    return {a['nome']:a for a in itens}

def consultar():
    with urllib.request.urlopen(SITE+'/versao.json',timeout=15) as f:
        d=json.loads(f.read(1048576))
    conferir(d)
    return d

def gravar(p, texto):
    tmp=p.with_name(p.name+'.parte')
    tmp.unlink(missing_ok=True)
    with tmp.open('x') as f:
        f.write(texto)
    tmp.replace(p)

def destino(pai):
    p=Path(pai).expanduser().resolve()
    if p.name!='Grumdal' or (p.exists() and any(p.iterdir())):
        p=p/'Grumdal'
    exigir(not p.is_symlink() and (not p.exists() or (p.is_dir() and not any(p.iterdir()))),
           'Já há arquivos nesse destino. Escolha outra pasta.')
    exigir(p != PERFIL.resolve() and PERFIL.resolve() not in p.parents,'Pasta reservada para as preferências.')
    return p

def localizar():
    if not REGISTRO.is_file():
        return None
    r=json.loads(REGISTRO.read_text())
    p=Path(r['pasta'])
    exigir(p.is_absolute() and p.name=='Grumdal' and p==p.resolve() and not (p/MARCA).is_symlink()
           and (p/MARCA).is_file() and (p/MARCA).read_text()==r['id'] and not (p/'dados').is_symlink(),
           'Pasta original indisponível. Confira se o disco está conectado.')
    return p

def valido(p,a):
    return not p.is_symlink() and p.is_file() and p.stat().st_size==a['tam'] and soma(p)==a['sha256']

def instalado(p):
    if not p or not (p/'dados/versao.json').is_file():
        return None
    v=json.loads((p/'dados/versao.json').read_text())
    if all((p/k).is_file() and not (p/k).is_symlink() and soma(p/k)==h and os.access(p/k,os.X_OK)
           for k,h in NATIVOS.items()) and all(valido(p/'dados'/k,a) for k,a in conferir(v).items() if k!='linux.zip'):
        return v

def livre(p):
    for exe in Path('/proc').glob('[0-9]*/exe'):
        try:
            aberto=exe.readlink()
        except OSError:
            continue
        exigir(aberto!=p/'Grumdal','Feche o jogo antes de continuar.')

def instalar(p,v,aviso):
    itens=conferir(v)
    if not REGISTRO.exists():
        exigir(p==destino(p),'O destino mudou. Escolha outra pasta.')
        p.mkdir(parents=True,exist_ok=True)
        chave=os.urandom(16).hex()
        with (p/MARCA).open('x') as f:
            f.write(chave)
        gravar(REGISTRO,json.dumps({'pasta':str(p),'id':chave}))
    exigir(localizar()==p,'Instalação não reconhecida.')
    livre(p)
    dados=p/'dados'
    dados.mkdir(exist_ok=True)
    fila={}
    for k,a in itens.items():
        if k=='linux.zip':
            if all((p/n).is_file() and not (p/n).is_symlink() and soma(p/n)==h for n,h in NATIVOS.items()):
                continue
        elif valido(dados/k,a):
            continue
        fila[k]=a
    total=sum(a['tam'] for a in fila.values())
    feito=0
    for k,a in fila.items():
        tmp=dados/(k+'.parte')
        if not valido(tmp,a):
            tmp.unlink(missing_ok=True)
            with urllib.request.urlopen(SITE+'/'+k,timeout=45) as s, tmp.open('xb') as f:
                while True:
                    b=s.read(512*1024)
                    if not b:
                        break
                    exigir(f.tell()+len(b)<=a['tam'],'Download maior do que o previsto.')
                    f.write(b)
                    aviso(feito+f.tell(),total)
            exigir(valido(tmp,a),'Falha na verificação de '+k+'. Tente novamente.')
        feito+=a['tam']
    if 'linux.zip' in fila:
        with zipfile.ZipFile(dados/'linux.zip.parte') as z:
            for n,h in NATIVOS.items():
                tmp=p/(n+'.parte')
                tmp.unlink(missing_ok=True)
                exigir(z.getinfo(n).file_size<350000000,'Executável inválido.')
                with z.open(n) as src, tmp.open('xb') as f:
                    shutil.copyfileobj(src,f)
                exigir(soma(tmp)==h,'Executável incompatível. Baixe o launcher atualizado.')
                tmp.chmod(0o755)
    livre(p)
    for k in fila:
        if k!='linux.zip':
            (dados/(k+'.parte')).replace(dados/k)
    if 'linux.zip' in fila:
        for n in NATIVOS:
            (p/(n+'.parte')).replace(p/n)
        (dados/'linux.zip.parte').unlink()
    for n in NATIVOS:
        exigir(not (p/n).is_symlink(),'Executável inválido.')
        (p/n).chmod(0o755)
        exigir(os.access(p/n,os.X_OK),'O disco escolhido não permite executar programas.')
    gravar(dados/'versao.json', json.dumps(v))

def vazia(p):
    if p.is_dir() and not any(p.iterdir()):
        p.rmdir()

def remover():
    p=localizar()
    livre(p)
    if PERFIL.is_dir() and not PERFIL.is_symlink():
        for nome in ['preferencias.json','ultima_sala.json']:
            (PERFIL/nome).unlink(missing_ok=True)
        for nome in ['shader_cache','vulkan','objectdb_snapshots']:
            pasta=PERFIL/nome
            if pasta.is_dir() and not pasta.is_symlink():
                shutil.rmtree(pasta)
        for nome,regra in [('logs',r'godot.*\.log'),('motor',r'(motor|ponte(_(pimpa|castelo|elfos))?|pimpa|castelo|elfos|racas|equipes|protocolo)\.js|versao\.txt')]:
            pasta=PERFIL/nome
            if pasta.is_dir() and not pasta.is_symlink():
                for f in pasta.iterdir():
                    if re.fullmatch(regra,f.name) and f.is_file():
                        f.unlink()
                vazia(pasta)
        vazia(PERFIL)
    dados=p/'dados'
    if dados.is_dir():
        for f in dados.iterdir():
            if re.fullmatch(r'((base|motor|(construcoes|unidades)-(anao|anjo|demonio|elfo|goblin|humano|mino|morto|orc|pm|te|troll))\.pck|versao\.json)(\.parte)?|linux\.zip\.parte',f.name):
                f.unlink()
        vazia(dados)
    for n in NATIVOS:
        for sufixo in ('','.parte'):
            (p/(n+sufixo)).unlink(missing_ok=True)
    (p/MARCA).unlink()
    REGISTRO.unlink()
    vazia(p)

def jogar(p):
    exigir(p==localizar(),'Confira a pasta instalada.')
    livre(p)
    ambiente=os.environ.copy()
    original=ambiente.pop('LD_LIBRARY_PATH_ORIG',None)
    ambiente.pop('LD_LIBRARY_PATH',None)
    if original:
        ambiente['LD_LIBRARY_PATH']=original
    subprocess.Popen([p/'Grumdal','--main-pack',p/'dados/base.pck'],cwd=p,start_new_session=True,env=ambiente)


class Tela:
    def __init__(self,janela):
        self.j=janela
        janela.title('Grumdal')
        janela.resizable(False,False)
        janela.geometry('900x540')
        self.img={k:tk.PhotoImage(file=str(ARTES/(k+'.png'))) for k in ['fundo','jogar','remover','inativo','icone']}
        janela.iconphoto(True,self.img['icone'])
        self.canvas=c=tk.Canvas(janela,width=900,height=540,highlightthickness=0)
        c.pack()
        c.create_image(0,0,anchor='nw',image=self.img['fundo'])
        def label(x,y,t='',tam=16,cor='#faf8ef'):
            return c.create_text(x,y,text=t,anchor='nw',width=530,font=('DejaVu Sans',-tam,'bold'),fill=cor)
        label(62,163,'Histórico de atualizações',23,'#ffc455')
        self.notas=tk.Text(janela,wrap='word',font=('DejaVu Sans',-17,'bold'),bg='#1a1d20',fg='#faf8ef',borderwidth=0,highlightthickness=0)
        self.notas.place(x=64,y=203,width=766,height=123)
        scroll=tk.Scrollbar(janela,command=self.notas.yview)
        scroll.place(x=831,y=203,width=14,height=123)
        self.notas.configure(yscrollcommand=scroll.set,state='disabled')
        self.estado=label(62,388,'Procurando atualização…',21)
        self.detalhe=label(62,451,'',15,'#c2c7cd')
        c.create_rectangle(64,425,590,441,fill='#383b42',outline='')
        self.barra=c.create_rectangle(64,425,64,441,fill='#ffc455',outline='')
        def botao(y,h,t,a,k,tam):
            b=tk.Button(janela,text=t,command=a,image=self.img[k],compound='center',borderwidth=0,highlightthickness=0,
                        font=('DejaVu Sans',-tam,'bold'),relief='flat',fg='#fffcef',activeforeground='#fffcef' if k=='remover' else '#191b1f',disabledforeground='#a0a6af',cursor='hand2')
            b.place(x=625,y=y,width=210,height=h)
            return b
        self.acao=botao(374,78,'Instalar',self.clicar,'inativo',28)
        self.excluir=botao(458,40,'Desinstalar',self.confirmar,'remover',16)
        self.fila=queue.Queue()
        self.nova=self.minha=self.pasta=None
        self.ocupado=False
        janela.protocol('WM_DELETE_WINDOW',self.fechar)
        self.tarefa(self.iniciar)
        janela.after(60,self.eventos)

    def fechar(self):
        if not self.ocupado:
            self.j.destroy()

    def mensagem(self,t,d='',fracao=0):
        self.canvas.itemconfig(self.estado,text=t)
        self.canvas.itemconfig(self.detalhe,text=d)
        self.canvas.coords(self.barra,64,425,64+526*fracao,441)

    def tarefa(self,func):
        self.ocupado=True
        self.acao.configure(state='disabled',image=self.img['inativo'])
        self.excluir.configure(state='disabled')
        def rodar():
            try:
                func()
                self.fila.put(('fim',None))
            except Exception as e:
                self.fila.put(('erro',str(e)))
        threading.Thread(target=rodar,daemon=True).start()

    def eventos(self):
        while not self.fila.empty():
            tipo,dado=self.fila.get()
            if tipo=='progresso':
                n,total=dado
                self.mensagem('Baixando o Grumdal…',f'{n/1e6:.1f} de {total/1e6:.1f} MB',n/total)
                continue
            self.ocupado=False
            self.mostrar()
            if tipo=='erro':
                messagebox.showerror('Grumdal',dado,parent=self.j)
        self.j.after(60,self.eventos)

    def iniciar(self):
        self.pasta=localizar()
        self.minha=instalado(self.pasta)
        try:
            self.nova=consultar()
        except (OSError,ValueError,KeyError):
            self.nova=None

    def mostrar(self):
        v=self.nova or self.minha
        self.notas.config(state='normal')
        self.notas.delete('1.0','end')
        self.notas.insert('1.0','Versão '+v['versao']+'\n\n'+v.get('notas','') if v else 'Não foi possível consultar as novidades.')
        self.notas.config(state='disabled')
        self.excluir.config(state='normal' if self.pasta else 'disabled')
        if not self.minha:
            nome='Instalar'
            self.mensagem('Concluir a instalação' if self.pasta else 'Pronto para instalar',
                          'Sem conexão. Clique em Instalar para tentar de novo.' if not v else 'Escolha onde instalar o Grumdal.')
        elif self.nova and (self.nova['versao']!=self.minha['versao'] or conferir(self.minha)!=conferir(self.nova)):
            nome='Atualizar'
            self.mensagem('Atualização disponível',self.minha['versao']+' → '+self.nova['versao'])
        else:
            nome='Jogar'
            self.mensagem('Pronto para jogar',('Versão ' if self.nova else 'Sem conexão. Versão instalada ')+v['versao'],1)
        self.acao.config(text=nome,state='normal',image=self.img['jogar'],fg='#191b1f')

    def clicar(self):
        try:
            if self.acao['text']=='Jogar':
                jogar(self.pasta)
                self.j.destroy()
                return
            p=self.pasta
            if not p:
                pai=filedialog.askdirectory(parent=self.j,title='Onde instalar o Grumdal?',initialdir=str(DADOS if DADOS.exists() else Path.home()))
                if not pai:
                    return
                p=destino(pai)
                if not messagebox.askokcancel('Instalar Grumdal',f'Instalar o jogo em\n{p}?',parent=self.j):
                    return
            self.mensagem('Preparando instalação…')
            def baixar():
                self.nova=consultar()
                try:
                    instalar(p,self.nova,lambda n,t:self.fila.put(('progresso',(n,t))))
                finally:
                    self.pasta=localizar()
                    self.minha=instalado(self.pasta)
            self.tarefa(baixar)
        except Exception as e:
            messagebox.showerror('Grumdal',str(e),parent=self.j)

    def confirmar(self):
        if not messagebox.askyesno('Desinstalar Grumdal',f'Desinstalar o jogo em {self.pasta}?\n\nAs preferências, a última sala e os caches também serão removidos. O AppImage será mantido.',default='no',parent=self.j):
            return
        self.mensagem('Desinstalando…')
        def tirar():
            remover()
            self.pasta=self.minha=None
        self.tarefa(tirar)

if __name__=='__main__':
    CONFIG.mkdir(parents=True,exist_ok=True)
    trava=os.open(CONFIG,os.O_RDONLY|os.O_DIRECTORY)
    raiz=tk.Tk()
    try:
        fcntl.flock(trava,fcntl.LOCK_EX|fcntl.LOCK_NB)
    except BlockingIOError:
        raiz.withdraw()
        messagebox.showinfo('Grumdal','O launcher já está aberto.')
    else:
        Tela(raiz)
        raiz.mainloop()
    finally:
        os.close(trava)
        if not REGISTRO.exists():
            vazia(CONFIG)
