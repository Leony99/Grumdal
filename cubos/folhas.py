# folhas para mostrar: python folhas.py raca… | sedes
import json,sys,fotos
D={r['id']:r for r in json.load(open(fotos.J+'/dados/catalogo.json',encoding='utf8'))}
for k in sys.argv[1:]:
    if k=='sedes':fotos.folha('construcoes-niveis.jpg',5,390,300,[f"{D[r]['grupos'][3]['itens'][0]['nome']} {'I II III IV V'.split()[n-1]}={r}_sede:32:{n}::24" for r in D for n in range(1,6)],24)
    else:fotos.folha(f'construcoes-{k}.jpg',4,490,440,[f"{i['nome']}={k}_{i['id']}:32:5::24" for g in D[k]['grupos'] if g['tipo']!='unidades' for i in g['itens']],28)
