# Castle Wars e Pimp My Peon. O trecho é de 3 m. Elfos usam te_muro.
from obra import Obra, PEDRA, CLARA, VIGA, ACO, METAL, OURO, LUZ
import p_humano as h, p_orc as orc, p_morto as morto, p_anao as anao
import p_demonio as demo, p_goblin as gob, p_troll as troll, p_mino as mino

def base(o, par, borda):
    o.n(1).b(0,0,48,15,0,5,borda).b(0,0,48,12,5,18,par).b(0,0,48,15,23,4,borda)

def brasao(o):
    for lado in ('f','t'):
        o.ban(lado,0,10,6 if lado=='f' else -6,13,13)

def humano(o):
    base(o,CLARA,PEDRA)
    for x in (-20,-10,0,10,20):
        o.b(x,0,6,14,27,6,CLARA)
    for x in (-18,18):
        o.n(2).b(x,0,9,18,0,29,PEDRA)
        o.n(3).b(x,0,10,18,29,9,CLARA)
        o.n(4).pir(x,0,13,21,38,10,h.TELHA)
        o.n(5).c(x,0,2,47,6,OURO,METAL,r2=.5)
    o.n(3); brasao(o)
    o.n(5).b(0,0,26,17,25,2,OURO,METAL)

def horda(o):
    for i,x in enumerate(range(-21,22,6)):
        o.c(x,0,3.7,0,26+4*(i%2),orc.TRO)
        o.c(x,0,3.5,26+4*(i%2),8,orc.OS,r2=.6)
    o.b(0,0,48,10,9,4,orc.TROH)
    o.n(2).b(0,0,48,11,20,4,orc.FER,METAL)
    for x in (-16,16):
        o.n(3).b(x,0,10,14,0,25,orc.COU)
        o.n(4).b(x,0,12,16,24,6,orc.FER,METAL)
        demo.espinho(o.n(5),x,0,18,5,5,30,orc.OS)
    o.n(3); brasao(o)

def necropole(o):
    base(o,morto.NE,morto.NEC)
    for x in (-20,-10,0,10,20):
        o.c(x,0,3,27,9,morto.NEC,r2=.5)
    o.n(2); brasao(o)
    for x in (-16,16):
        morto.agulha(o.n(3),x,0,10,5,29,13,az=0)
        o.n(4).b(x,0,4,17,7,14,'#76eafa',LUZ)
    o.n(5).cris(0,0,30,19,morto.FRI,n=3,r=4)

def montanha(o):
    base(o,anao.GR,anao.GRC)
    for x in (-18,0,18):
        o.n(1).b(x,0,10,15,27,5,anao.GR)
        o.n(2).b(x,0,11,18,3,25,anao.GRC)
        o.n(3).b(x,0,8,19,9,13,'#302935')
        o.n(4).runa('f',x,12,10,'T','#ffac33',e=1.5)
        o.n(5).b(x,0,12,18,32,4,anao.DO,METAL)
    anao.friso(o.n(3),0,0,48,19,23)
    anao.friso(o.n(5),0,0,48,18,4)

def abismo(o):
    base(o,demo.OB,demo.OBC)
    for x in (-18,-6,6,18):
        demo.espinho(o,x,0,12,4,3,27)
    o.n(2).b(0,0,48,16,22,3,'#ff5315',LUZ)
    for x in (-16,16):
        o.n(3).b(x,0,9,17,0,30,demo.OB)
        demo.espinho(o.n(4),x,0,22,6,7,29)
        o.n(5).b(x,0,3,18,4,22,'#ff771a',LUZ)
    o.n(3); brasao(o)
    demo.corr(o.n(5),(-17,32,7),(17,32,7),7,8)

def sucata(o):
    base(o,gob.suc(),ACO)
    for x in (-18,-6,6,18):
        o.n(1).b(x,0,8,13,27,6 if x<0 else 4,gob.suc(s=2))
        o.n(2).b(x,0,3,16,17,3,OURO,METAL)
    gob.cano(o.n(3),[(-23,7,7),(-11,7,7),(-11,13,7),(20,13,7)],1.7)
    for x in (-16,16):
        o.n(4).c(x,0,5,28,12,ACO,METAL)
        o.n(5).c(x,0,4,40,6,'#adff32',LUZ,r2=2)

def selva(o):
    base(o,troll.TN,troll.MT)
    for x in (-18,18):
        o.n(1).c(x,0,5,0,34,troll.MT)
        o.n(2).c(x,0,5.8,24,4,'#de5326')
        o.n(3).c(x,0,5.8,30,4,'#36b5a4')
    troll.mascara(o.n(3),0,6,7,.95,0)
    troll.telha_palha(o.n(4),0,0,27,20,27,13)
    for x in (-18,18):
        o.n(5).c(x,0,4,34,12,orc.OS,r2=.5)

def labirinto(o):
    base(o,mino.MA,mino.MAC)
    for x in (-17,17):
        mino.coluna(o.n(2),x,5,0,29,3.6)
        demo.espinho(o.n(5),x,0,15,4,6,29,mino.LOU)
    mino.meandro(o.n(3),'f',0,14,6,22)
    o.n(4).pir(0,0,28,18,27,9,mino.BA)
    o.n(5).b(0,0,48,16,24,2,OURO,METAL)

modelos = dict(humano=humano,orc=horda,morto=necropole,anao=montanha,demonio=abismo,
               goblin=sucata,troll=selva,mino=labirinto)
if __name__ == '__main__':
    for r, construir in modelos.items():
        o=Obra(W=80,Hh=84,D=52,raca=r)
        construir(o)
        print(r,o.salva(r+'_muralha'))
