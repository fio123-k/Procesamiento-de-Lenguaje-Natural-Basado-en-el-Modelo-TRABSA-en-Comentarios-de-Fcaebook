# Qué resultado corresponde a cada ejecución

| Fuente | Exactitud A | Exactitud B | F1 macro A / B | Diferencia de exactitud B − A (IC 95 %, puntos) | McNemar |
|---|---:|---:|---:|---|---|
| R1 · Colab y tabla 11 | 74,99 % | 71,20 % | 0,7253 / 0,6955 | −3,78 [−5,21 a −2,36] | p < 0,001 |
| R2 · Principal, tablas 7 y 10 | 75,08 % | 74,20 % | 0,7258 / 0,7147 | −0,88 [−2,08 a +0,33] | p = 0,176 |
| R3 · Tabla 11 | 75,03 % | 72,17 % | 0,7249 / 0,7079 | ≈ −2,86 a partir de valores redondeados | Sin pares disponibles |

**Interpretación para la defensa.** En las tres ejecuciones A obtuvo mayor exactitud. En la primera, la desventaja de B fue estadísticamente significativa. En la segunda, la diferencia se redujo y el intervalo incluyó cero. No se demostró un beneficio del marcado. Tampoco se puede inferir una pérdida generalizable a partir de una sola corrida. Los mismos comentarios se reutilizaron, por lo que no se deben sumar las tres muestras.

**Origen.** Los índices de celda comienzan en cero e incluyen Markdown. El notebook original muestra Tesla T4 (2), preparación y léxico (4–8), ocho registros de épocas (13), métricas (16), discordancias (17) y subgrupos (18). El código fija semilla 42 al iniciar cada ajuste. La variante B amplía el vocabulario con tres tokens. El modelo base conserva la estructura. El cambio también implica inicializar nuevas representaciones. La descarga del corpus no fija una revisión.

**Comprobación.** La coincidencia de las cuatro métricas con la primera fila de la tabla 11 permite identificar R1 por resultados, sin establecer una fecha o un commit históricos. La celda 17 registra 1 458 aciertos conjuntos, 167 exclusivos de A, 85 de B y 457 fallos conjuntos. El valor impreso 0,000000 se debe al redondeo. El recálculo da p ≈ 3,35 × 10⁻⁷. Los intervalos aquí usan diferencias pareadas como B5_protocolo.md. Los intervalos bootstrap del Colab corresponden a cada modelo por separado.

**Trazabilidad adicional.** B4_curvas_R1.png, B4_confusion_R1.png y B4_subgrupos_R1.png se extraen de las celdas 14, 16 y 18 con B4_extraer_colab.py. La mejor época de R1 fue la segunda en A y la primera en B. En R2 fueron la segunda y tercera. B6 y el manuscrito conservan R2 como en la tesis. No se mezclan las figuras de R1 con el contraste de R2.
