import subprocess,sys,os,nucleo,glob
A=nucleo.AQ;G=glob.glob(A+'/../ferramentas/godot/*console.exe')[0]
a=sys.argv[1:]
if a[0] not in('cabecas','folha','rostos'):i={'retrato':1,'partida':2,'guerra':3}[a[0]];a[i]=os.path.abspath(A+'/../provas/'+a[i])
k=subprocess.run([G,'--headless','--path',A+'/cena','--check-only','--script','res://guerra.gd'],capture_output=True,text=True,encoding='utf8',errors='replace',timeout=20)   # script com erro deixaria o Godot parado esperando
if 'rror' in k.stdout+k.stderr:sys.exit(k.stdout+k.stderr)
r=subprocess.run([G,'--path',A+'/cena','--windowed','--position','40,40','--',*a],capture_output=True,text=True,encoding='utf8',errors='replace',timeout=50)
print(*[l for l in r.stdout.splitlines() if 'quadros' in l]);print('\n'.join([l for l in(r.stdout+r.stderr).splitlines() if 'rror' in l or 'ERROR' in l or '  at' in l][:12]) or 'foto ok')
