# folha de poses: python folhap.py saida.jpg giro pose1,pose2 id id … (cada unidade numa linha de poses)
import sys;from fotos import *
def folhap(sai,giro,ps,ids,w=230,h=230,col=2):
    L=[f'{i}:{giro}:{p}' for i in ids for p in ps];R=tira(L,w,h);k=len(ps);o=Image.new('RGB',(w*k*col,h*-(-len(ids)//col)),'#4e7079');d=ImageDraw.Draw(o);F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',18)
    for i,n in enumerate(ids):
        for j in range(k):o.paste(R[i*k+j],((i%col*k+j)*w,i//col*h))
        d.text((i%col*k*w+6,i//col*h+4),n,font=F,fill='#ffe3b0',stroke_width=2,stroke_fill='#20160f')
    o.save(D+'/poses/'+sai,quality=88)
if __name__=='__main__':folhap(sys.argv[1],sys.argv[2],sys.argv[3].split(','),sys.argv[4:])
