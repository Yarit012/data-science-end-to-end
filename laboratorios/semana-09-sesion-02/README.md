# Semana 9, Sesión 2: Pipeline reproducible de features

> Objetivo de la sesión: construir un pipeline de transformación reproducible con scikit-learn (imputación, codificación, escalado) para el dataset de tu proyecto, que evite la fuga de información entre entrenamiento y validación.

**Lectura previa de esta sesión:** ["The Dreaded Antagonist: Data Leakage in Machine Learning"](https://towardsdatascience.com/the-dreaded-antagonist-data-leakage-in-machine-learning-5f08679852cc/), Towards Data Science.

**Referencia de esta sesión:** [Pipelines and composite estimators (documentación oficial de scikit-learn)](https://scikit-learn.org/stable/modules/compose.html).

## Requisitos antes de esta sesión

scikit-learn ya viene en el Codespace. En tu laptop, instálalo con `pip install -r requirements.txt` desde la raíz del repositorio. Verifica con:

```
python3 -c "import sklearn; print(sklearn.__version__)"
```

Este laboratorio usa `sparse_output=False` en `OneHotEncoder`, disponible desde scikit-learn 1.2. El `requirements.txt` del repositorio ya fija una versión posterior.

Ten a mano tu notebook de features de la sesión pasada. Los tres ejercicios de hoy son scripts, no notebooks: un pipeline de preparación es código de producción, que tiene que correr igual cada vez y que otros archivos importan. En el Ejercicio 3, la preparación de tu proyecto pasa del notebook donde la probaste a ese script.

## Antes de empezar

A partir de la lectura previa:

**Según el artículo, ¿qué es la fuga de información, y por qué un modelo con fuga puede verse excelente en la evaluación y fallar en producción?**

Es usar al entrenar información que no debería conocerse hasta la evaluación o la predicción. El modelo aprovecha una señal que desaparece cuando tiene que operar sobre datos nuevos.

**El artículo describe varias formas en que se produce una fuga. ¿Cuál de ellas viste la sesión pasada con la duración del viaje?**

Fuga por disponibilidad temporal: la duración real se conoce al finalizar el viaje.

## Pregunta de apertura

Para escalar la distancia, le restas la media y la divides por la desviación estándar. ¿Con qué viajes calculas esa media: con todos, o solo con los de entrenamiento? ¿Cambia algo?

Con entrenamiento. Estimar la media con prueba incorpora información del conjunto reservado, incluso si la métrica apenas cambia.

## Ejercicio 1: encontrar y corregir la fuga

Archivo: [`starter/ejercicio1_fuga.py`](./starter/ejercicio1_fuga.py), sobre [`starter/viajes_features.csv`](./starter/viajes_features.csv): los viajes de taxi con las features de la sesión pasada, sin los errores confirmados, y con la distancia 0 y los 0 pasajeros marcados como faltantes. La primera parte del script es el código de un compañero: imputa y escala la distancia y los pasajeros con todo el dataset, después divide en entrenamiento y prueba, y entrena una regresión lineal. La segunda parte es la versión correcta, con 3 `TODO`. Córrelo una vez antes de tocar nada:

```
cd laboratorios/semana-09-sesion-02/starter
python3 ejercicio1_fuga.py
```

**Respuesta 1, antes de ver la solución:** en la versión del compañero, ¿en qué línea entra el conjunto de prueba al entrenamiento? ¿Qué número de la salida lo delata?

En `escalador.fit_transform(imputador.fit_transform(X))`, antes de dividir. El escalador declara 2 975 filas vistas.

**Respuesta 2 (TODO 1 y 3):** sin resolver, la versión correcta dice que tiene 2975 filas de prueba. ¿Qué está midiendo ese error, si prueba y entrenamiento son las mismas filas?

Error de ajuste sobre las mismas filas, no una estimación del error para viajes nuevos.

**Respuesta 3:** ¿cuánto esperas que cambie el error absoluto medio en prueba al corregir la fuga? Si casi no cambia, ¿significa que no había fuga?

Esperaría un cambio pequeño. La fuga se determina por cómo entraron los datos, no por la magnitud del cambio de MAE.

**Lo que confirmó la salida, TODO por TODO:**

Con fuga: 2 975 filas y MAE 2.5375. Sin fuga: 2 380 filas de ajuste, 595 de prueba y MAE 2.5373.

## Durante el ConcepTest

**Tu voto, antes de discutir en pareja** (A, B, C o D):

Actividad presencial: no hay un voto registrado en esta revisión.

**Tu razonamiento:**

Toda transformación que aprenda parámetros debe ajustarse dentro del pipeline, con entrenamiento en cada partición.

**Después de discutir en pareja, ¿cambiaste de voto? ¿Por qué?**

Actividad presencial: no se registró una discusión en pareja.

## Ejercicio 2: el pipeline completo

Solo o en pareja. Archivo: [`starter/ejercicio2_pipeline.py`](./starter/ejercicio2_pipeline.py), sobre el mismo `viajes_features.csv`. Completa los 5 `TODO`: división, `ColumnTransformer` con tres grupos de columnas, `fit` solo con entrenamiento, verificación de las medianas, y un viaje desde una zona que el entrenamiento nunca vio. Al final, el script imprime una comprobación por TODO: complétalos hasta que todas digan `OK`.

```
python3 ejercicio2_pipeline.py
```

**Respuesta 1:** ¿cuántas columnas quedan después de preparar los datos? Explica de dónde sale ese número a partir de los tres grupos de columnas.

25: 2 numéricas, 5 derivadas ya listas y 18 columnas de one-hot (8 de origen, 8 de destino y 2 de pago).

**Respuesta 2:** ¿las medianas que aprendió el imputador coinciden con las de entrenamiento o con las de todo el dataset? ¿Qué demuestra eso?

Coinciden con entrenamiento: 6.94 km y 1 pasajero. Con todas las filas la mediana de distancia sería 6.93 km.

**Respuesta 3:** ¿qué le pasa al viaje desde el Bronx? ¿Qué habría pasado con `pd.get_dummies` aplicado por separado a ese viaje?

El bloque de origen queda en cero porque el encoder ignora categorías desconocidas. Aplicar `get_dummies` por separado crearía un conjunto distinto de columnas y no respetaría el esquema aprendido.

## Ejercicio 3: el pipeline de tu proyecto, como script

Copia la plantilla [`plantilla-pipeline/pipeline_proyecto.py`](./plantilla-pipeline/pipeline_proyecto.py) a `psets/proyecto/modelado/`, al lado de tu notebook de features. Desde la próxima sesión, tus notebooks de modelos importan este archivo en vez de copiar su código:

```python
from pipeline_proyecto import cargar_y_dividir, construir_preparacion
```

### Paso 1: pasa tus features a `agregar_features` (5 minutos)

Copia de tu notebook de la sesión pasada solo las líneas que construyen tus 2 features, dentro de la función `agregar_features`. Sin gráficos, sin `print` y sin las celdas que usaste para probar ideas: esas se quedan en el notebook, como evidencia de por qué elegiste cada feature.

### Paso 2: clasifica tus columnas (5 minutos)

Escribe qué columnas son numéricas, cuáles categóricas y cuáles ya están listas, y cuál es el objetivo. Deja fuera toda columna que no exista al momento de predecir.

Ecobici: numéricas de ubicación, capacidad, calendario y flujo; categóricas `periodo_del_dia` y `tamano`; indicadores binarios y derivadas de tiempo y flujo. Objetivo: `y_salidas_prox_60m`. El detalle y la exclusión de columnas futuras están en [`src/pipeline.py`](https://github.com/Dmt-155lbs/PSet3-Ecobici-MLflow/blob/308f4d06aa38f3879d8053f9263743a0086314ce/src/pipeline.py).

### Paso 3: decide cómo dividir (5 minutos)

¿Tu modelo predice el futuro a partir de filas con fecha? Si sí, divide por fecha dentro de `cargar_y_dividir`; si no, al azar. Justifica.

Partición cronológica: al cerrar la franja se predicen las cuatro siguientes; se deja un hueco de un día para que los objetivos de entrenamiento no crucen el corte.

### Paso 4: corre el script (10 minutos)

Desde una terminal, en `psets/proyecto/modelado/`:

```
python3 pipeline_proyecto.py
```

Si corre de principio a fin en una terminal nueva, sin el notebook abierto, otro código ya lo puede importar. Anota la forma de los conjuntos de entrenamiento y prueba ya preparados, y la lista de columnas que produce.

El [memo](https://github.com/Dmt-155lbs/PSet3-Ecobici-MLflow/blob/308f4d06aa38f3879d8053f9263743a0086314ce/docs/memo.md) documenta 25 entradas, 25.8 M filas históricas de entrenamiento antes del muestreo y 2.03 M de prueba en octubre. No se generaron matrices nuevas con Snowflake en esta revisión.

## Antes de la próxima sesión

**Lectura:** ["Ensembles in Machine Learning"](https://towardsdatascience.com/ensembles-in-machine-learning-9128215629d1/), Towards Data Science.

Ya tienes los datos listos para entrenar. Si entrenas dos modelos sobre el mismo conjunto y uno da un error mucho menor en entrenamiento que en prueba, ¿qué le está pasando?

Se sobreajusta: captura ruido o detalles del entrenamiento que no generalizan al conjunto de prueba.
