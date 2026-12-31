import struct,json,zlib,numpy as np,glob,os,sys
import os;D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../jogo/')
cat=json.load(open(D+'dados/catalogo.json',encoding='utf8'))
def R(q):x,y,z,w=q;return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
for r in cat:
  print('##',r['id'])
  for g in r['grupos']:
    if g['tipo']!='unidades':continue
    for i in g['itens']:
      b=open(D+'blocos/%s.blo'%i['id'],'rb').read();n=struct.unpack('<I',b[:4])[0];j=json.loads(b[4:4+n]);V=np.frombuffer(zlib.decompress(b[4+n:4+n+j['z']]),'<f4');nv=[m[0] for m in j['malhas']];of=np.cumsum([0]+nv);V=V[:of[-1]*3].reshape(-1,3);s=[]
      for ps in j['camadas'][0]['poses']:
        m={}
        for ci,c in enumerate(j['camadas']):
          p=c['poses'][ps];W={}
          def tr(k):
            if k in W:return W[k]
            q=np.array(p['j'][k]);A,t=R(q[:4]),q[4:7];pp=c['pecas'][k]['p']
            if pp>=0:Rp,tp=tr(pp);A,t=Rp@A,Rp@t+tp
            W[k]=(A,t);return W[k]
          for k,x in enumerate(c['pecas']):
            Rl,t=tr(k)
            for me in x['m']:
              v=((V[of[me]:of[me+1]]@Rl.T+t)*p['e'])[:,1].min()+p['b'][1];m[x['n']+('~' if ci else '')]=min(v,m.get(x['n']+('~' if ci else ''),9))
        o=sorted(m,key=m.get);pe=[v for k,v in m.items() if k[:4] in('cane','pata','roda','pern')];pe=min(pe) if pe else min(v for k,v in m.items() if k[:4] not in('arma','cord','clar'));m0=m[o[0]]
        if abs(pe)>.02 or m0<-.02:s.append('%s: pe %.2f, %s %.2f'%(ps,pe,o[0],m0))
      if s:print('  %-13s'%i['id'],' | '.join(s))
