"""Reanálisis documental. Python 3.10+ y Poppler."""
import math, re, csv, hashlib, subprocess
from pathlib import Path
E=Path(__file__).resolve().parent
R=E.parent
C=R/'datos/crudos'
P=R/'datos/procesados'
P.mkdir(exist_ok=True)
def save(name,header,rows):
    with (E/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(header.split())
        w.writerows(rows)
(E/'B3_hashes_crudos.txt').write_text(''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+str(f.relative_to(R))+'\n' for f in sorted(C.rglob('*')) if f.is_file()))
s=' '.join(subprocess.check_output(['pdftotext','-layout',str(C/'piloto.pdf'),'-']).decode().split())
def nums(pattern):
    m=re.search(pattern,s)
    if not m: raise ValueError(pattern)
    return [int(v.replace(' ','')) for v in m.groups()]
def decimals(pattern):
    return [float(v.replace(',','.')) for v in re.search(pattern,s).groups()]
log=[]
def check(label,ok):
    log.append([label,'OK' if ok else 'REVISAR'])
# Se retienen todos los estratos, aun si hay una alerta. Sin imputaciones.
total,neg,pos,neu=nums(r'quedaron ([\d ]+) 498 después de la limpieza: ([\d ]+) negativos .*? ([\d ]+) positivos .*? ([\d ]+) 499 neutrales')
check('Suma de clases del corpus',neg+pos+neu==total)
both,b,c,none=nums(r'A acierta ([\d ]+?) (\d+) A falla (\d+) (\d+)')
n=sum([both,b,c,none])
check('Total de pares igual a prueba',n==nums(r'y ([\d ]+) a la prueba')[0])
b1,c1,b2,c2=nums(r'con léxico, A acertó (\d+) que B falló y B acertó (\d+) .*?los casos fueron (\d+) y \d+ (\d+),')
check('Discordancias aditivas',b1+b2==b and c1+c2==c)
groups=[('Total',n,b,c,both,'T10')]
for k,u,v in [('Con léxico',b1,c1),('Sin léxico',b2,c2)]:
    size=nums(k+r' \(n = ([\d ]+)\) A')[0]
    a,z=decimals(k+r' \(n = [\d ]+\) A (0,\d+) .*? B (0,\d+)')
    check(k+' redondeo compatible',round(size*a)-u==round(size*z)-v and size*.0001<1)
    groups.append((k,size,u,v,round(size*a)-u,'T12 y líneas 620–622'))
check('Partición de la prueba',sum(x[1] for x in groups[1:])==n and sum(x[4] for x in groups[1:])==both)
data=[]
results=[]
for k,m,u,v,h,src in groups:
    cells=[h,u,v,m-h-u-v]
    alert=min(cells)<0 or sum(cells)!=m
    check(k+' celdas no negativas y total',not alert)
    check(k+' discordancias >=25',u+v>=25)
    for label,count in zip(['ambos','solo_A','solo_B','ninguno'],cells):
        data.append(['prueba',k,label,count,src,int(alert)])
    if alert or not u+v: continue
    d=(v-u)/m
    margin=1.96*math.sqrt(((u+v)/m-d*d)/m)
    chi=max(0,abs(u-v)-1)**2/(u+v)
    results.append([k,m,u,v]+[round(x,6) for x in [(h+u)/m,(h+v)/m,d*100,(d-margin)*100,(d+margin)*100,chi,math.erfc(math.sqrt(chi/2)),v/u]])
for k,count in zip(['Negativa','Neutral','Positiva'],[neg,neu,pos]):
    data.append(['corpus','Total',k,count,'§4.1',int(count<0 or neg+pos+neu!=total)])
name='B5_datos_procesados.csv'
save(name,'universo grupo categoria frecuencia origen alerta',data)
(P/name).write_bytes((E/name).read_bytes())
save('B5_bitacora.csv','control estado',log+[['Exclusiones de celdas','0'],['Duplicados y longitud por texto','Sin microdatos']])
if any(x[1]!='OK' for x in log): raise ValueError('Ver B5_bitacora.csv')
header='grupo n solo_A solo_B accuracy_A accuracy_B efecto_pp inferior95_pp superior95_pp chi2 p odds_B_A'
save('B5_resultados.csv',header,results)
save('B5_sensibilidad.csv','criterio '+header+' mejora_significativa',[[rule]+row+['sí' if row[6]>0 and row[10]<.05 else 'no'] for rule,row in zip(['Incluir toda la prueba','Excluir sin coincidencia','Excluir con coincidencia'],results)])
runs=[]
for i,title in enumerate(['Primera','Segunda (principal)','Tercera'],1):
    vals=decimals(re.escape(title)+r' (0,\d+) (0,\d+) (0,\d+) (0,\d+)')
    for j,key in enumerate('AB'):
        runs.append([i,key,vals[j],vals[j+2],'NA','NA','Tabla 11 · agregado publicado en borrador'])
save('B4_metricas_reportadas.csv','ejecucion modelo accuracy f1_macro fecha_original commit_original fuente',runs)
