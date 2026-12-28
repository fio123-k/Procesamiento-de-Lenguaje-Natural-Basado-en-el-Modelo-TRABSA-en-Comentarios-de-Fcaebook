from pathlib import Path
import subprocess,csv,tempfile
E=Path(__file__).resolve().parent
def read(file):
    with (E/file).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
ink='#142d47'
teal='#007d77'
def txt(x,y,label,size=20,anchor='start',color=ink,bold=400):
    doc.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-size="{size}" fill="{color}" font-weight="{bold}" text-anchor="{anchor}">{label}</text>')
def line(x,y,u,v,c='#dbe4eb',w=2):
    doc.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
def start(i,title,key):
    doc.clear()
    doc.append('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="650"><rect width="1200" height="650" fill="white"/>')
    txt(50,55,'TRABSA   /   PILOTO                                      FIGURA 0'+str(i),18,'start',teal,700)
    txt(50,114,title,34,'start',ink,700)
    txt(50,161,key,20)
def end(i,source):
    line(50,570,1150,570)
    txt(50,611,'Fuente · '+source+'   /   B6_generar_figuras.py',17)
    with tempfile.TemporaryDirectory() as temp:
        svg=Path(temp)/'fig.svg'
        svg.write_text(''.join(doc)+'</svg>',encoding='utf8')
        subprocess.run(['inkscape',str(svg),'--export-width=2100','--export-filename='+str(E/f'B6_fig{i}.png')],check=True)
def num(x):return f'{x:.2f}'.replace('.',',').replace('-','−')
doc=[]
start(1,'El intervalo de la diferencia incluye el cero','Punto = diferencia de exactitud   ·   Línea = IC del 95 %   ·   Cero = igual exactitud')
def X(t):return 695+83*t
for i in range(-4,3):
    line(X(i),200,X(i),468,ink if not i else '#dbe4eb')
    txt(X(i),499,str(i),18,'middle')
for i,r in enumerate(read('B5_resultados.csv')):
    y=243+90*i
    a,b,c=[float(r[k]) for k in ('inferior95_pp','efecto_pp','superior95_pp')]
    txt(50,y,r['grupo'],23,'start',ink,700)
    txt(50,y+26,'n = '+r['n'],17)
    line(X(a),y,X(c),y,teal,6)
    for t in (a,c):line(X(t),y-10,X(t),y+10,teal,3)
    doc.append(f'<circle cx="{X(b)}" cy="{y}" r="11" fill="{ink}"/>')
    txt(915,y+6,f'{num(b)}  [{num(a)} a {num(c)}]',18)
txt(610,546,'B con marcas − A sin marcas (puntos porcentuales)',20,'middle')
end(1,'piloto.pdf, tablas 10 y 12 → B5_resultados.csv')
start(2,'La polaridad neutral es la menos frecuente','Longitud = número de comentarios   ·   Porcentaje sobre el corpus depurado')
rows=[r for r in read('B5_datos_procesados.csv') if r['universo']=='corpus']
total=sum(int(r['frecuencia']) for r in rows)
for i in range(8):
    x=230+i*100
    line(x,200,x,468)
    txt(x,499,str(i*1000),18,'middle')
for i,r in enumerate(sorted(rows,key=lambda a:-int(a['frecuencia']))):
    y=245+90*i
    n=int(r['frecuencia'])
    txt(50,y+7,r['categoria'],22,'start',ink,700)
    line(230,y,230+n/10,y,[ink,teal,'#b85728'][i],44)
    txt(250+n/10,y+7,f'{n}   ({num(100*n/total)} %)',20)
txt(600,546,f'Comentarios por polaridad (n = {total})',20,'middle')
end(2,'piloto.pdf, sección 4.1 → B5_datos_procesados.csv')
