# Discusión

El resultado más informativo del piloto aparece en los comentarios en que los modelos discrepan. De los 177 casos que solo uno resolvió, el marcado permitió acertar 79 que la base falló, pero la base acertó otros 98 que la variante marcada perdió. En conjunto, la diferencia fue de −0,88 puntos porcentuales. El intervalo del 95 % va de −2,08 a +0,33 puntos. Para esta pareja de modelos, una ganancia amplia resulta poco compatible con los datos, aunque una mejora pequeña sigue siendo posible.

Jahin et al. (2024) combinaron representaciones contextuales, recurrencia y atención para clasificar tuits. El piloto conservó esa estructura y consiguió entrenar ambas variantes. El cambio de idioma, codificador y corpus impide atribuir la diferencia frente a su estudio a una capa concreta. Pérez et al. (2022) ofrecen una explicación plausible para el escaso beneficio adicional. Un codificador entrenado en redes sociales en español podría reconocer parte de las expresiones que el diccionario intenta señalar. Para comprobarlo se necesitaría comparar también el codificador solo.

Ke et al. (2020) incorporaron información de polaridad contextual durante el preentrenamiento. En nuestro caso, la misma palabra recibe una marca fija incluso si cambia de sentido. Por ejemplo, «paja» puede expresar aprobación o designar un material. La distinción importa porque, aun al restringir el análisis a comentarios con términos reconocidos, la estimación siguió siendo desfavorable al marcado. Esta comparación no identifica qué entradas provocaron errores.

Tres limitaciones condicionan la interpretación. Primero, el corpus reúne temas diversos y carece de la información necesaria para aislar noticias de 2025 y 2026. Segundo, la revisión posterior detectó entradas ambiguas y no se contó con jueces independientes para validar sus polaridades. Tercero, las tres ejecuciones compartieron una semilla y produjeron resultados distintos. Esta variación coincide con la preocupación de Reimers y Gurevych (2017) por informar distribuciones de rendimiento. El intervalo calculado caracteriza la incertidumbre entre comentarios para una ejecución y deja pendiente estimar la variación debida al entrenamiento.

## Conclusiones

1. **OE1.** La preparación de comentarios con etiquetas heredadas resultó viable. La construcción del corpus propio de noticias sigue pendiente.
2. **OE2.** El léxico permite señalar expresiones coloquiales, aunque su polaridad requiere revisión en contexto.
3. **OE3.** La adaptación permitió entrenar ambas variantes con la misma arquitectura y detectar sobreajuste.
4. **OE4.** El marcado evaluado no mostró una mejora concluyente frente a la base. El resultado se limita al piloto.

## Trabajo futuro

1. Reunir noticias por medio, fecha y tema, con doble anotación independiente y una prueba reservada por publicación.
2. Comparar la base, el léxico original y una versión revisada con cinco semillas comunes. Evaluar por separado el efecto de conservar emojis y publicar la dispersión de las diferencias.
