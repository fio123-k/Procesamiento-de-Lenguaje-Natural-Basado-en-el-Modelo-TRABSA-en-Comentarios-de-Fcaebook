# Métodos

Se realizó un piloto computacional con comentarios peruanos del conjunto social-media-peruvian-sentiment de pyupeu. Se unificaron las tres particiones, se retiraron enlaces, menciones, emojis y símbolos y se normalizaron espacios y puntuación repetida. Se conservaron las palabras de las etiquetas y los alargamientos expresivos. Se excluyeron duplicados exactos y textos de menos de tres palabras. Se estratificó por polaridad y presencia léxica para asignar 10 110 comentarios al entrenamiento, 2 166 a validación y 2 167 a prueba.

Se utilizó pysentimiento/robertuito-base-uncased con una red bidireccional de memoria larga y corta de 256 unidades por dirección, autoatención de ocho cabezas, agregación por atención enmascarada y capas densas de 512, 256 y 128 unidades antes de clasificar tres polaridades. La variante experimental añadió marcas positivas, negativas o neutrales antes de las palabras identificadas y al inicio del texto para frases. La base recibió texto sin marcas.

Se entrenaron ambas variantes durante cuatro épocas con AdamW, tasa de aprendizaje de 0,00003, decaimiento de 0,01, calentamiento del 10 %, dropout de 0,1, lotes de 32, máximo de 128 tokens, pesos balanceados y semilla 42. Se seleccionó la época de mayor F1 macro en validación.

En la segunda de tres ejecuciones se compararon las predicciones por comentario mediante McNemar bilateral con corrección de continuidad y nivel de 0,05. El reanálisis calculó la media de las diferencias individuales de acierto y su intervalo normal del 95 % a partir de las frecuencias pareadas. Se repitió el cálculo por presencia léxica.
