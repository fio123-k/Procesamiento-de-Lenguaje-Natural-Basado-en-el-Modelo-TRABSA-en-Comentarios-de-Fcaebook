# Comparación pareada del piloto

La hipótesis de investigación plantea una mejora con marcas léxicas. Para el contraste bilateral, H0 establece igual probabilidad de error y H1 establece una diferencia. Una diferencia favorable a B sería necesaria para respaldar la mejora. La unidad es un comentario de prueba y el factor es el marcado. Se observan exactitud, precisión macro, exhaustividad macro y F1 macro. McNemar solo contrasta aciertos frente a errores.

Se entrenó A sin marcas y B con [LEX_POS], [LEX_NEG] o [LEX_NEU] antes de la palabra o al inicio del comentario para frases. El cotejo ignora mayúsculas y tildes y reduce alargamientos. Se mantuvieron las particiones y el modelo de B8_metodos.md. Según la tabla 11, tres corridas con semilla 42 permiten explorar repetibilidad con la misma receta. Ese número no responde a un cálculo de potencia. La segunda se toma como principal por ser la documentada con pares, sin afirmar preselección.

| Amenaza | Evidencia y control |
|---|---|
| Interna | La pérdida de validación subió desde la tercera época. Selección por F1 de validación en época 2 para A y 3 para B. Falta auditar pesos y posibles fugas. |
| Externa | Corpus multitemático con ampliación de origen parcialmente desconocido. Limitar la inferencia al piloto y reservar noticias recientes para validación externa. |
| Constructo | Una etiqueta fija puede desambiguar mal una palabra. Revisar las 42 entradas señaladas y repetir conservando emojis. |
| Conclusión | El mismo entrenamiento varió aun con semilla fija. El IC por comentario omite esa variación y la dependencia por usuario. Planificar cinco semillas emparejadas y particiones por publicación. |
