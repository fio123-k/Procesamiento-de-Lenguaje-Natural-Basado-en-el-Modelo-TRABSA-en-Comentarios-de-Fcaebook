# Sustentación de cinco minutos · Guion para ensayo

## 0:00–0:45 · Problema

¿Qué sentimiento expresa la palabra «paja»? Si alguien comenta «qué paja ese gol», probablemente está celebrando. Si habla de un techo de paja, la misma palabra describe un material. Estos ejemplos ilustran el problema de asignar una polaridad fija. Mi pregunta fue si un modelo que ya procesa español informal puede mejorar cuando le señalamos expresiones peruanas. El proyecto se dirige a comentarios de noticias en Facebook de 2025 y 2026. Hoy presento la prueba piloto que permite revisar el método antes de esa etapa.

## 0:45–1:40 · Datos y diseño

[Mostrar figura 2.] Partí de un conjunto público de comentarios peruanos. Después de la limpieza quedaron 14 443. La barra más corta corresponde a la clase neutral. Por eso, además de medir qué proporción total acertó el modelo, examiné el F1 macro, que da el mismo peso a cada clase.

El léxico tiene 211 palabras y 31 frases. Probé dos versiones de TRABSA con RoBERTuito. La primera recibió el comentario limpio. La segunda recibió también marcas que señalan la polaridad asignada a cada coincidencia. Conservé la arquitectura y la partición para comparar las dos versiones sobre los mismos textos.

## 1:40–2:35 · Resultado central

[Mostrar figura 1 y señalar el cero.] Cada punto representa la exactitud con marcas menos la exactitud sin marcas. Un punto a la derecha de cero favorecería al léxico. En la fila superior, la exactitud pasó de 75,08 % a 74,20 %. La diferencia fue de menos 0,88 puntos porcentuales.

El resultado se entiende mejor al contar los desacuerdos. En 79 comentarios, solo la versión marcada acertó. En 98 ocurrió lo contrario. La diferencia neta fue de 19 aciertos a favor de la base. Ambos modelos acertaron juntos en 1 529 casos y fallaron juntos en 461.

## 2:35–3:30 · Incertidumbre

La prueba de McNemar utiliza esos desacuerdos porque cada comentario tiene dos predicciones relacionadas. El valor p fue 0,176. La línea que cruza el cero abarca desde una pérdida de 2,08 puntos hasta una mejora de 0,33. Por tanto, esta ejecución no demuestra que las marcas mejoren la exactitud. Tampoco demuestra igualdad.

¿Y si consideramos solamente los textos donde el léxico encontró alguna expresión? En esos 652 casos la diferencia fue de menos 1,84 puntos. El intervalo también cruza cero. Esta revisión permite explorar el efecto de la cobertura sin atribuir un error concreto a una palabra.

## 3:30–4:20 · Limitaciones

El límite principal es la procedencia de los datos. El corpus reúne temas diversos y no permite identificar por separado las noticias del periodo que me interesa. Tampoco se validó cada entrada con jueces independientes. La revisión posterior señaló 42 entradas ambiguas o generales.

Además, las tres corridas con la misma semilla dieron resultados diferentes. En la primera corrida, la diferencia de menos 3,78 puntos sí fue significativa a favor de A. El intervalo mostrado describe la comparación de dos modelos concretos. Para estimar la estabilidad del procedimiento necesito repetir el entrenamiento con distintas semillas.

## 4:20–5:00 · Siguiente paso

Voy a reunir comentarios de noticias identificados por tema y fecha, separar publicaciones entre particiones y revisar las expresiones con anotadores peruanos. Después compararé tres versiones con cinco semillas comunes. Una sin marcas, otra con el léxico actual y una tercera con el léxico revisado. El piloto ya permitió tomar una decisión concreta. Antes de ampliar el diccionario, conviene comprobar cuándo el contexto cambia el sentido de una expresión.

## Preguntas difíciles

**¿Por qué no comparaste directamente con el 94 % del TRABSA original?** Cambian idioma, datos y codificador. Para aislar la contribución del marcado necesito mantener esos componentes constantes.

**¿Por qué McNemar si hay tres clases?** Cada predicción se transforma en acierto o error sobre el mismo ejemplo. La prueba compara proporciones de error. Para estudiar qué clases se confunden uso matrices de confusión y F1 por clase.

**¿Elegiste la segunda corrida porque era la más favorable para B?** Es la que el borrador identifica como principal y documenta con la tabla pareada. También es la de menor desventaja para B. No consta selección previa. Por transparencia presento las tres y propongo fijar de antemano las semillas y el resumen conjunto.
