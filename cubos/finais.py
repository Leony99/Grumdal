# folhas finais, uma por raça: python finais.py raça … (gera provas/raca-<raça>.jpg com o título)
import json,subprocess,sys,os,nucleo
from PIL import Image,ImageDraw,ImageFont
ANG=dict(cavaleiro=38,trabuco=42,grifo=28,lobo=38,catapulta=40,mamute=36,lancaossos=38,dracolich=30,pantera=38,cervo=38,guardabosque=30,cacadora=34,dragao=30,canhao=40,giro=34,tanque=38,cao=38,cerbero=28,javali=38,broca=40,hiena=40,serpente=30,tricorne=38,touro=38,ariete=38)
D=os.path.abspath(nucleo.AQ+'/../provas')
for r in json.load(open(nucleo.AQ+'/../jogo/dados/catalogo.json',encoding='utf8')):
    if r['id'] not in sys.argv[1:]:continue
    a=[]
    for g in r['grupos']:
        if g['tipo']=='unidades':
            for i in g['itens']:n={'arquimaga':'maga'}.get(i['id'],i['id']);a.append(f"{i['nome']}={n}@{ANG.get(n,16)}")
    s=f"raca-{r['id']}.jpg";p=subprocess.run([sys.executable,nucleo.AQ+'/folha2.py',s,'parado',*a],capture_output=True,text=True);p.stderr and print(p.stderr[-600:])
    im=Image.open(f'{D}/{s}');d=ImageDraw.Draw(im);d.text((3*620+310,2*720+330),r['nome'],font=ImageFont.truetype('C:/Windows/Fonts/palab.ttf',84),fill='#ffc85a',stroke_width=6,stroke_fill='#20160f',anchor='mm');im.save(f'{D}/{s}',quality=90);print(s,len(a),a[-3:])
