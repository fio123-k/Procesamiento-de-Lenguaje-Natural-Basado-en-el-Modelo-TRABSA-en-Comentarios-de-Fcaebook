# SIS233 · Examen final integrador · 2026-II

**Ruth Fiorela Valdez Maquera** · Ingeniería de Sistemas, Universidad Nacional del Altiplano, Puno. Código universitario pendiente.

**Procesamiento de Lenguaje Natural Basado en el Modelo TRABSA para el Análisis de Sentimientos con Léxico Peruano en comentarios de noticias en Facebook, 2025-2026**

El objetivo es determinar si añadir marcas léxicas mejora la clasificación de polaridad. Esta carpeta reproduce los resultados agregados del piloto. La recolección propia en noticias sigue pendiente.

![Comparación principal](evidencias/B6_fig1.png)

## Cómo revisar la entrega

- Para exponer, abrir [el guion](evidencias/B9_sustentacion.md). Para seguir los cuatro objetivos, abrir [la matriz](evidencias/B7_matriz_objetivo_hallazgo.csv).
- evidencias/ contiene literatura (B1), protocolo y gestión (B2–3), ejecución y análisis (B4–5), figuras (B6), discusión (B7), manuscrito y uso de IA (B8) y autoevaluación (B9). El bloque 10 es transversal.
- datos/crudos/piloto.pdf es una copia intacta del borrador recibido. datos/procesados/ contiene frecuencias, no filas individuales. La bitácora documenta controles. Los archivos de texto usan UTF-8.
- El archivo repositorio.bundle permite recuperar el historial local con `git clone repositorio.bundle revision`. También se puede trabajar directamente en la carpeta extraída.

## Reproducir desde la raíz en Linux

Se necesitan Python 3.12 con venv, Poppler (pdftotext), Inkscape 1.4, DejaVu Sans y GNU coreutils. Ver versiones en B4_ejecucion_limpia.md. No se necesita red ni GPU para esta parte.

~~~sh
sha256sum -c MANIFEST.sha256
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
sh ejecutar.sh
~~~

En un clon sin manifiesto inicial se omite la primera línea. El script verifica el hash documental antes de procesar, extrae datos del PDF específico con su numeración impresa, controla los totales, genera figuras y termina con `python -I manifest.py evidencias` y la comprobación SHA-256. La representación gráfica puede variar con las versiones del sistema. Las capturas y textos son documentos de revisión, no salidas de entrenamiento.

## Pendientes de integridad antes de presentar

1. Recuperar la revisión original del conjunto, tomar hashes de las particiones intactas, confirmar licencia, respaldo, bitácora histórica y anotaciones. Mantener textos y claves fuera de repositorios públicos.
2. Recuperar el entorno, las particiones y los vectores de predicción de R2. Ejecutar el entrenamiento en limpio, guardar fecha y commit reales y distinguir las nuevas salidas de las históricas. Repetir la depuración a nivel de comentario. La sensibilidad incluida cambia el criterio de inclusión por coincidencia léxica.
3. Contrastar los nombres operativos de E1–E8 con el material del curso. El examen no adjunta esas definiciones ni el script oficial. El manifiesto incluido usa una implementación local alternativa y cubre evidencias/. Sustituirla por la oficial si corresponde y regenerar tras cualquier edición.
4. Revisar personalmente las fuentes, completar código y Anexo 01 y comprobar la declaración de integridad antes de firmar. El archivo no acredita autoría individual ni entrega en plazo.

## Licencia y acceso

Uso académico interno para revisión. Sin licencia abierta de redistribución otorgada para el conjunto. El PDF, el notebook y las capturas conservan los derechos de sus titulares. El corpus externo no se incluye. Corresponde a la autora definir la licencia de su código antes de publicarlo.

## Actualización con el Colab de TRABSA

Leer primero [la comparación de las tres corridas](evidencias/B4_comparacion_corridas.md). El archivo datos/crudos/TRABSA.ipynb conserva el notebook original con las salidas de R1. Se incluyen el léxico completo y las figuras recuperadas. El notebook muestra ejemplos que pueden contener nombres. Mantener el ZIP en acceso restringido.

Para una corrida nueva, abrir TRABSA_exportable.ipynb en Google Colab con GPU y ejecutar en orden. Incluye la instalación original de dependencias sobre el entorno de Colab con PyTorch. El entrenamiento requiere acceso a Hugging Face. La copia tiene las salidas vacías. Tras entrenar A y B, la nueva celda genera TRABSA_*.zip con etiquetas y predicciones por fila, número de palabras por comentario, presencia léxica, historial, léxico, versiones, hashes y sensibilidad al umbral de longitud. Descargarlo desde Archivos antes de cerrar la sesión. El identificador es la posición local en prueba. No se incluyen textos en esa exportación. Una nueva corrida no recupera las predicciones históricas.
