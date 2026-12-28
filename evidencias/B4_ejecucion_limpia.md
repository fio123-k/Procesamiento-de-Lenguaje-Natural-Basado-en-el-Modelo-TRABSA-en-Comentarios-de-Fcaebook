# Registro del 28/12/2026

**Alcance.** Repositorio local de reanálisis, revisión 8e65858. No corresponde al repositorio original del entrenamiento. Se creó un entorno virtual vacío con Python 3.12.16, se clonó el repositorio en una carpeta distinta y se ejecutó sh ejecutar.sh con el entorno activo. Poppler 25.03.0 e Inkscape 1.4 instalados en el sistema. No hay componentes aleatorios en el reanálisis.

**Incidencias.** No había rueda local de matplotlib para instalación sin conexión. Se optó por SVG e Inkscape. La extracción inicial añadió los números de línea 498 y 499 a dos recuentos. El control de suma detuvo el análisis. Se delimitaron esos números en el patrón de lectura y se repitió la comprobación. Inkscape emitió advertencias de interfaz sin impedir la exportación. Se revisaron las figuras.

**Resultado.** El clon regeneró las tablas y ambas figuras sin cambios en los archivos versionados. La verificación del manifiesto local pasó. El contraste principal produjo 1,830508 y p = 0,176067. La semilla 42 corresponde al entrenamiento descrito en la tabla 5 del borrador.

**Actualización con Colab.** Se agregó B4_extraer_colab.py al proceso local y se recuperaron los resultados agregados originales de R1 y el léxico completo. B4_resultados_brutos.csv usa las salidas de entrenamiento y evaluación de R1. Las salidas textuales se conservan aparte sin secuencias de color. B4_metricas_reportadas.csv registra las tres corridas de la tabla 11. Ver B4_comparacion_corridas.md.

**Límite.** No hay instantánea completa del corpus, pesos de los modelos, fecha y commit originales ni vectores completos de predicción persistidos en el notebook. No se volvió a entrenar TRABSA. El entorno local no dispone de los pesos en caché ni del acceso necesario al repositorio de Hugging Face. La copia exportable es para futuras corridas y no constituye evidencia de una nueva ejecución.

**Prueba de exportación.** La nueva celda se probó aisladamente con tres filas ficticias de control fuera del repositorio y produjo un ZIP con predicciones y umbrales de tres y cinco palabras. La prueba local utiliza SciPy para el contraste de sensibilidad porque statsmodels no está instalado en el entorno de comprobación. El Colab conserva su instalación y análisis originales. Las filas de control no forman parte de los resultados.
