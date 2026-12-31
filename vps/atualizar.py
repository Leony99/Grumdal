#!/usr/bin/python3
"""Roda na VPS a cada minuto (grumdal.timer). Se saiu versão nova no GitHub, baixa só o que mudou, confere e troca tudo de uma vez."""
import hashlib, json, os, re, shutil, sys, urllib.request, zipfile
ORIGEM = 'https://github.com/Leony99/Grumdal/releases/latest/download/'; CASA = '/srv/grumdal'; ATUAL = os.path.join(CASA, 'atual'); GUARDA = 2
NOME = re.compile(r'Grumdal\.(?:exe|AppImage)|[A-Za-z0-9_-]{1,40}\.(pck|zip|html|webp|png)'); SHA = re.compile(r'[0-9a-f]{64}'); MAX = 1 << 30; DENTRO = re.compile(r'(servidor|regras)/[A-Za-z0-9_./-]{1,100}')

def abre(n, versao=None):
    # A lista e os anexos de latest podem ficar em caches diferentes.
    base = ORIGEM if versao is None else ORIGEM.replace('latest/download/', 'download/v' + versao + '/')
    return urllib.request.urlopen(urllib.request.Request(base + n, headers={'User-Agent': 'atualizador'}), timeout=60)

def soma(c):
    with open(c, 'rb') as f: return hashlib.file_digest(f, 'sha256').hexdigest()

def main():
    try:
        with abre('versao.json') as r: bruto = r.read(1 << 20)
    except urllib.error.HTTPError as e:
        if e.code == 404: return print('nenhuma versão publicada ainda')
        raise
    v = json.loads(bruto); velha = os.path.join(ATUAL, 'versao.json')
    if os.path.exists(velha) and open(velha, 'rb').read() == bruto: return
    if not re.fullmatch(r'\d+\.\d+\.\d+', v['versao']): sys.exit('versão estranha')
    lista = v['arquivos'] + v['site']; antes = {}
    for a in lista:
        if not NOME.fullmatch(a['nome']) or not SHA.fullmatch(a['sha256']) or not 0 < a['tam'] < MAX: sys.exit('lista estranha')
    if os.path.exists(velha):
        q = json.load(open(velha, encoding='utf8'))
        if tuple(map(int, v['versao'].split('.'))) < tuple(map(int, q['versao'].split('.'))):
            return print('O GitHub ainda anuncia uma versão anterior. Mantida a versão', q['versao'])
        antes = {a['nome']: a['sha256'] for a in q['arquivos'] + q['site']}
    novo = os.path.join(CASA, 'v' + v['versao'] + '-' + hashlib.sha256(bruto).hexdigest()[:8]); parte = novo + '.parte'; shutil.rmtree(parte, ignore_errors=True); os.makedirs(parte); baixou = 0
    for a in lista:
        para, tem = os.path.join(parte, a['nome']), os.path.join(ATUAL, a['nome'])
        if antes.get(a['nome']) == a['sha256'] and os.path.exists(tem): os.link(os.path.realpath(tem), para); continue
        with abre(a['nome'], v['versao']) as r, open(para, 'wb') as f:
            falta = a['tam'] + 1
            while falta > 0 and (b := r.read(min(1 << 20, falta))): f.write(b); falta -= len(b)
        if os.path.getsize(para) != a['tam'] or soma(para) != a['sha256']: shutil.rmtree(parte); sys.exit(a['nome'] + ' chegou com defeito; continua a versão de antes')
        baixou += a['tam']
    # o servidor de salas: só entram os arquivos esperados, sem caminho para fora da pasta
    if os.path.exists(z := os.path.join(parte, 'salas.zip')):
        with zipfile.ZipFile(z) as q:
            for i in q.infolist():
                if not DENTRO.fullmatch(i.filename) or '..' in i.filename or i.file_size > 5 << 20: shutil.rmtree(parte); sys.exit('servidor de salas estranho')
            q.extractall(os.path.join(parte, 'salas'))
    with open(os.path.join(parte, 'versao.json'), 'wb') as f: f.write(bruto)
    shutil.rmtree(novo, ignore_errors=True); os.rename(parte, novo); elo = ATUAL + '.novo'
    if os.path.lexists(elo): os.remove(elo)
    os.symlink(novo, elo); os.replace(elo, ATUAL)   # a troca é de uma vez só
    todas = sorted((d for d in os.listdir(CASA) if d.startswith('v') and os.path.isdir(os.path.join(CASA, d))), key=lambda d: os.path.getmtime(os.path.join(CASA, d)), reverse=True)
    for d in todas[GUARDA:]:
        if os.path.join(CASA, d) != novo: shutil.rmtree(os.path.join(CASA, d))
    print(f"versão {v['versao']} no ar, {baixou / 1e6:.0f} MB baixados")

main()
