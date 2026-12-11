# Semana 10, Sesión 1: Entrenamiento y comparación de modelos I: línea base y ensamblajes

> Objetivo de la sesión: entrenar un modelo de línea base y un modelo de ensamblaje sobre los datos preparados de tu proyecto, y aplicar regularización cuando el modelo se sobreajusta, sin derivar la matemática del descenso de gradiente.

**Lectura previa de esta sesión:** ["Ensembles in Machine Learning"](https://towardsdatascience.com/ensembles-in-machine-learning-9128215629d1/), Towards Data Science.

**Referencia de esta sesión:** [Ensemble methods (documentación oficial de scikit-learn)](https://scikit-learn.org/stable/modules/ensemble.html).

## Requisitos antes de esta sesión

Nada nuevo que instalar: todo lo de hoy está en scikit-learn, que ya usaste la sesión pasada. Ten a mano el script `pipeline_proyecto.py` de tu proyecto, de la Semana 9, Sesión 2.

Los laboratorios de hoy son notebooks: entrenar y comparar modelos es experimentar, y en un notebook vuelves a correr solo el modelo que cambiaste, sin reentrenar los demás. La preparación no se copia en el notebook: se importa del script, para que todos los modelos usen exactamente la misma.

## Antes de empezar

A partir de la lectura previa:

**Según el artículo, ¿qué es un ensamblaje, y en qué se diferencian bagging y boosting en la forma de combinar sus modelos?**

Un ensamblaje combina varios modelos. Bagging aprende modelos en paralelo sobre muestras distintas y promedia; boosting agrega modelos en secuencia para corregir errores del conjunto.

**¿Por qué un promedio de muchos árboles puede equivocarse menos que el mejor de esos árboles por separado?**

Si sus errores no coinciden siempre, promediarlos puede cancelar parte de la variación. Si todos cometen el mismo error, el promedio no lo arregla.

## Pregunta de apertura

Ya tienes los datos listos para entrenar. Si entrenas dos modelos sobre el mismo conjunto y uno da un error mucho menor en entrenamiento que en prueba, ¿qué le está pasando?

Es sobreajuste: se ajustó demasiado a los ejemplos que vio y generaliza peor.

## Ejercicio 1: línea base, un árbol y un bosque

Notebook: [`starter/ejercicio1_linea_base_y_ensamblaje.ipynb`](./starter/ejercicio1_linea_base_y_ensamblaje.ipynb), sobre [`starter/viajes_features.csv`](./starter/viajes_features.csv), el mismo de la sesión pasada. La preparación de la Semana 9 está en [`starter/preparacion_taxis.py`](./starter/preparacion_taxis.py) y el notebook la importa. Ya trae una función `evaluar` que entrena cada modelo, mide el error absoluto medio en entrenamiento y en prueba, y lo registra en una tabla. Los 4 `TODO` son los modelos, cada uno en su celda. Córrelo completo una vez antes de tocar nada (**Run All**).

**Respuesta 1 (TODO 1):** la línea base predice siempre la mediana de la tarifa. ¿Cuánto esperas que se equivoque en promedio? ¿Para qué sirve un modelo que no usa ninguna columna?

Alrededor de USD 12.53 de MAE en prueba. La línea base fija el mínimo de utilidad que debería superar un modelo con variables.

**Respuesta 2 (TODO 2):** un árbol sin límite puede seguir partiendo los datos hasta dejar un viaje por hoja. ¿Qué error esperas en entrenamiento, y qué esperas en prueba?

Error cercano a cero en entrenamiento; mayor en prueba si el árbol memoriza casos individuales.

**Respuesta 3 (TODO 3 y 4):** ¿qué esperas que pase con la brecha entre entrenamiento y prueba al limitar la profundidad? ¿Y con 200 árboles promediados?

Limitar profundidad reduce la capacidad de memorizar. Promediar muchos árboles reduce la varianza, aunque el resultado no tiene por qué superar al mejor árbol regularizado.

**Lo que confirmó la tabla, TODO por TODO:**

| Modelo | MAE train | MAE prueba | Brecha |
|---|---:|---:|---:|
| Mediana | 13.1998 | 12.5308 | −0.6690 |
| Árbol sin límite | 0.0029 | 1.7017 | 1.6988 |
| Árbol profundidad 8 | 1.0098 | 1.2728 | 0.2630 |
| Bosque | 0.4739 | 1.3016 | 0.8277 |

## Durante el ConcepTest

**Tu voto, antes de discutir en pareja** (A, B, C o D):

Actividad presencial: no hay un voto registrado en esta revisión.

**Tu razonamiento:**

Compararía el error de prueba y la brecha. El error de entrenamiento por sí solo favorecería a un árbol que memoriza.

**Después de discutir en pareja, ¿cambiaste de voto? ¿Por qué?**

Actividad presencial: no se registró una discusión en pareja.

## Ejercicio 2: regularizar una regresión que se sobreajusta

Solo o en pareja. Notebook: [`starter/ejercicio2_regularizacion.ipynb`](./starter/ejercicio2_regularizacion.ipynb), sobre el mismo `viajes_features.csv` y con la misma preparación importada. Mismo esqueleto del Ejercicio 1; `evaluar` acepta además `grado_interacciones=3`, que agrega como columnas todos los productos entre columnas hasta grado 3. Los pasos 1 a 3 tienen `TODO`; los pasos 4 y 5 solo tienen la comprobación. Complétalos hasta que todas digan `OK`.

**Respuesta 1:** ¿cuántas columnas recibe la regresión con interacciones de grado 3, y cuántas filas de entrenamiento hay? ¿Qué tiene que ver esa comparación con el error en prueba que obtuviste?

3 275 columnas para 2 380 filas. Hay términos redundantes y mal condicionamiento: mínimos cuadrados puede producir coeficientes enormes y extrapolar mal.

**Respuesta 2:** ¿qué cambió entre `lineal grado 3` y `ridge grado 3` en el error de entrenamiento, y qué cambió en el de prueba? ¿Por qué Ridge empeora un poco en entrenamiento?

Ridge subió el MAE de ajuste de 0.9073 a 1.0272, pero bajó el de prueba de un valor del orden de miles de millones a 1.3209. La penalización restringe coeficientes grandes.

**Respuesta 3:** ¿qué modelo quedó mejor en prueba? ¿Cuánto mejor que la línea base?

En el ejercicio 2 ganó gradient boosting con 1.2754, frente a 12.5308 de la mediana: mejora de USD 11.2554 de MAE (89.8%).

**Si terminas antes:** la brecha de la línea base es negativa (se equivoca menos en prueba que en entrenamiento). ¿Cómo puede pasar eso con un modelo que no aprende nada?

La mediana se aprende en entrenamiento, pero el conjunto de prueba puede contener tarifas más cercanas a ella. La brecha de una muestra no es necesariamente positiva.

## Ejercicio 3: los primeros modelos de tu proyecto

Usa tu pipeline de la Semana 9, Sesión 2, con la misma división de entrenamiento y prueba. Esta vez no hay plantilla: escribe el notebook tú.

### Entregable 1: `modelos_proyecto.ipynb`

Un notebook, en la misma carpeta que tu `pipeline_proyecto.py` (`psets/proyecto/modelado/`), que importe de ahí la preparación y la división (`from pipeline_proyecto import cargar_y_dividir, construir_preparacion`) en vez de copiarlas, y que entrene:

- Una línea base. Elige la que corresponde a tu problema y justifícala abajo: `DummyRegressor` o `DummyClassifier`, o una regla del dominio (por ejemplo, "mañana igual que hoy" si predices una serie en el tiempo).
- Un modelo lineal (`Ridge` si es regresión, `LogisticRegression` si es clasificación), con la regularización que haga falta.
- Un ensamblaje (`RandomForestRegressor`, `GradientBoostingRegressor` o sus versiones `Classifier`).

### Entregable 2: `resultados_proyecto.csv`

Una fila por modelo, con la métrica de tu proyecto en entrenamiento y en prueba, la brecha y los segundos de entrenamiento, escrita por el notebook. Antes de hacer commit, reinicia el kernel y corre todo: la tabla tiene que salir de una corrida completa, no de celdas corridas en momentos distintos.

### Entregable 3: respuestas

**¿Cuál es tu línea base, y por qué esa y no otra?**

Perfil histórico por estación y hora: representa lo que puede hacer un operador sin un modelo nuevo.

**¿Alguno de tus modelos se sobreajusta? Muestra la evidencia con números de tu tabla.**

Sí. El bosque original del PSet tiene MAE 0.515 en entrenamiento y 1.510 en validación temporal; brecha cercana a 1.0.

**¿Qué regularización aplicaste (o por qué no hizo falta), y qué cambió en la tabla?**

Ridge penaliza coeficientes con L2; además se ajustó capacidad y pérdida en el árbol de boosting. El costo CV de LightGBM bajó de 2.850 a 2.509 con pérdida cuantil.

**¿Cuánto mejora tu mejor modelo a la línea base?**

En octubre, costo 3:1 de 2.450 frente a 3.154 del perfil: 22.3% menos. Véase el [memo del equipo](https://github.com/Dmt-155lbs/PSet3-Ecobici-MLflow/blob/308f4d06aa38f3879d8053f9263743a0086314ce/docs/memo.md).

## Antes de la próxima sesión

**Lectura:** ["Machine Learning vs LLM: Differences, Applications & Impact"](https://www.neuralconcept.com/post/ml-vs-llm-key-differences-applications-engineering-impact), Neural Concept.

Para estimar la tarifa de un viaje, podrías entrenar un ensamblaje, entrenar una red neuronal o escribirle a un LLM los datos del viaje y pedirle un número. ¿Qué tendrías que medir de cada opción, además del error, para decidir cuál usar en la app de taxis?

Latencia, costo de entrenamiento e inferencia, estabilidad de la respuesta, mantenibilidad y capacidad de explicar o auditar casos individuales.
