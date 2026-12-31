# fotos pelo projeto do jogo: python fotos.py saida.jpg colunas larg alt "Nome=id:giro:pose:vermelho:altura" … | módulo: tira(lista,larg,alt)->{id:imagem}
import subprocess,sys,os,glob,tempfile,nucleo
from PIL import Image,ImageDraw,ImageFont
J=os.path.abspath(nucleo.AQ+'/../jogo');G=glob.glob(nucleo.AQ+'/../ferramentas/godot/*console.exe')[0];D=os.path.abspath(nucleo.AQ+'/../provas')
def godot(*a,t=55):
    r=subprocess.run([G,'--path',J,*a],capture_output=True,text=True,encoding='utf8',errors='replace',timeout=t);return r.stdout+r.stderr
def tira(L,w,h,mini=0):
    d=tempfile.mkdtemp();s=godot('res://telas/fotos.tscn','--windowed','--resolution','320x200','--position','20,20','--','--mini' if mini else '--folha',d,str(w),str(h),*L)
    if 'fotos ok' not in s or 'rror' in s or 'FALTA' in s:print('\n'.join([l for l in s.splitlines() if 'rror' in l or 'ERROR' in l or '  at' in l or 'FALTA' in l][:14]))
    R=[]
    for q in L:p=d+'/'+q.replace('/','_').replace(':','_')+'.png';R.append(Image.open(p).convert('RGBA' if mini else 'RGB') if os.path.exists(p) else Image.new('RGB',(w,h)))
    return R
def folha(sai,c,w,h,I,tam=30):
    I=[q.split('=',1) for q in I];R=tira([q[1] for q in I],w,h);o=Image.new('RGB',(w*c,h*-(-len(I)//c)),'#4e7079');d=ImageDraw.Draw(o);F=ImageFont.truetype('C:/Windows/Fonts/palab.ttf',tam)
    for i,(q,im) in enumerate(zip(I,R)):o.paste(im,(i%c*w,i//c*h));d.text((i%c*w+w/2,i//c*h+h-10),q[0],font=F,fill='#ffe3b0',stroke_width=3,stroke_fill='#20160f',anchor='ms')
    o.save(D+'/'+sai,quality=92)
if __name__=='__main__':folha(sys.argv[1],*map(int,sys.argv[2:5]),sys.argv[5:])
