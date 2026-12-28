"""Recupera resultados guardados sin ejecutar celdas del notebook."""
import ast,base64,csv,json,math,re
from pathlib import Path
E=Path(__file__).resolve().parent
cells=json.loads((E.parent/'datos/crudos/TRABSA.ipynb').read_text())['cells']
def out(i):
    return ''.join(''.join(o.get('text',o.get('data',{}).get('text/plain',[]))) for o in cells[i]['outputs'])
def write(file,cols,rows):
    with (E/file).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(cols.split())
        w.writerows(rows)
lex=ast.literal_eval(ast.parse(''.join(cells[7]['source'])).body[0].value)
assert len(lex)==242 and sum(' ' in k for k in lex)==31
write('lexico_peruano_sentimientos.csv','termino polaridad tipo',[(k,v,'frase' if ' ' in k else 'palabra') for k,v in sorted(lex.items())])
for i,name in [(14,'curvas'),(16,'confusion'),(18,'subgrupos')]:
    data=next(o['data']['image/png'] for o in cells[i]['outputs'] if 'image/png' in o.get('data',{}))
    (E/f'B4_{name}_R1.png').write_bytes(base64.b64decode(''.join(data)))
for i in [13,16,17]:
    (E/f'B4_salida_{i}_R1.txt').write_text(re.sub(r'\x1b\[[0-9;?]*[a-zA-Z]','',out(i)))
epochs=re.findall(r'Época (\d)/4 \| Train Loss: ([\d.]+) \| Val Loss: ([\d.]+) \| Val Acc: ([\d.]+) \| Val F1-Macro: ([\d.]+)',out(13))
assert len(epochs)==8
write('B4_epocas_R1.csv','modelo epoca perdida_train perdida_val accuracy_val f1_macro_val',[[('A' if j<4 else 'B'),*row] for j,row in enumerate(epochs)])
metrics=re.findall(r'Test Acc: ([\d.]+) \| Test F1-Macro: ([\d.]+)',out(13))
times=re.findall(r'Tiempo entrenamiento: ([\d.]+)s \| Tiempo inferencia test: ([\d.]+)s',out(13))
macro=re.findall(r'macro avg\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+2167',out(16))
with (E/'B4_metricas_reportadas.csv').open(encoding='utf-8-sig') as f: runs=list(csv.DictReader(f))
rows=[]
for j,key in enumerate('AB'):
    acc,f1=metrics[j]
    assert float(acc)==float(runs[j]['accuracy']) and float(f1)==float(runs[j]['f1_macro'])==float(macro[j][2])
    rows.append([1,key,2167,acc,*macro[j],*times[j],42,'NA','NA','TRABSA.ipynb #13 y #16'])
write('B4_resultados_brutos.csv','corrida modelo n accuracy precision_macro recall_macro f1_macro segundos_train segundos_test semilla fecha_original commit_original fuente',rows)
h,b,c,z=map(int,re.search(r'Ambos aciertan=(\d+) .*?Solo A acierta=(\d+) .*?Solo B acierta=(\d+) .*?Ambos fallan=(\d+)',out(17)).groups())
n=h+b+c+z
assert n==2167 and [round((h+x)/n,4) for x in (b,c)]==[float(m[0]) for m in metrics]
d=(c-b)/n
half=1.96*math.sqrt(((b+c)/n-d*d)/n)
chi=(abs(b-c)-1)**2/(b+c)
p=math.erfc(math.sqrt(chi/2))
assert round(chi,4)==float(re.search(r'Estadístico McNemar: ([\d.]+)',out(17))[1])
write('B5_contraste_R1.csv','ambos solo_A solo_B ninguno n efecto_pp inferior95_pp superior95_pp chi2 p',[[h,b,c,z,n,100*d,100*(d-half),100*(d+half),chi,p]])
