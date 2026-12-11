# Semana 10, Sesión 2: Entrenamiento y comparación de modelos II: ¿ensamblaje, red neuronal simple o un LLM?

> Objetivo de la sesión: comparar, sobre el problema de tu proyecto, un modelo de ensamblaje, una red neuronal simple entrenada con una librería de alto nivel y un LLM usado vía prompting, y decidir cuál conviene según desempeño, costo y explicabilidad.

**Lectura previa de esta sesión:** ["Machine Learning vs LLM: Differences, Applications & Impact"](https://www.neuralconcept.com/post/ml-vs-llm-key-differences-applications-engineering-impact), Neural Concept.

**Referencia de esta sesión:** [Neural network models, supervised (documentación oficial de scikit-learn)](https://scikit-learn.org/stable/modules/neural_networks_supervised.html).

## Requisitos antes de esta sesión

- Nada nuevo que instalar: la red neuronal es `MLPRegressor`, de scikit-learn.
- Acceso a un LLM de chat (ChatGPT, Claude, Gemini u otro; la versión gratuita alcanza), para el Ejercicio 2.
- La tabla de resultados de tu proyecto de la sesión pasada, y tu `pipeline_proyecto.py`.

Como la sesión pasada, los laboratorios son notebooks que importan la preparación de un script (`preparacion_taxis.py` en los Ejercicios 1 y 2, tu `pipeline_proyecto.py` en el 3).

## Antes de empezar

A partir de la lectura previa:

**Según el artículo, ¿para qué tipo de datos y de problema conviene el aprendizaje automático clásico, y para cuál un LLM?**

Con datos tabulares y un objetivo medible, los modelos supervisados clásicos son una primera opción. Un LLM aporta más cuando la entrada es lenguaje libre o la tarea necesita interpretar instrucciones.

**El artículo compara las dos opciones en datos, costo y explicabilidad. ¿Cuál de esas tres diferencias pesa más para tu proyecto?**

En Ecobici pesa la latencia y el costo operativo: hay que reevaluar 682 estaciones cada 15 minutos con datos ya estructurados.

## Pregunta de apertura

Para estimar la tarifa de un viaje, podrías entrenar un ensamblaje, entrenar una red neuronal o escribirle a un LLM los datos del viaje y pedirle un número. ¿Qué tendrías que medir de cada opción, además del error, para decidir cuál usar en la app de taxis?

Mediría tiempo, costo por petición, reproducibilidad y capacidad de explicar una tarifa además de su error.

## Ejercicio 1: una red neuronal frente al ensamblaje

Notebook: [`starter/ejercicio1_red_neuronal.ipynb`](./starter/ejercicio1_red_neuronal.ipynb), sobre [`starter/viajes_features.csv`](./starter/viajes_features.csv). Ya entrena el gradient boosting de la sesión pasada con la misma preparación y la misma división, importadas de [`starter/preparacion_taxis.py`](./starter/preparacion_taxis.py). Los 3 `TODO` son la red neuronal, cuántos parámetros aprendió y qué columnas usa más el ensamblaje. Córrelo completo una vez antes de tocar nada (**Run All**).

**Respuesta 1 (TODO 1):** sin resolver, la red sale peor que el ensamblaje y aparece una advertencia `ConvergenceWarning`. ¿Qué crees que significa? ¿Qué esperas al dejarla entrenar hasta 1000 iteraciones?

Que se llegó al máximo de iteraciones antes de cumplir la tolerancia. El presupuesto de 1 000 deja más tiempo para converger; la mejora de prueba se valida con datos apartados.

**Respuesta 2 (TODO 2):** una capa oculta de 64 neuronas recibe las 25 columnas preparadas y entrega una tarifa. ¿Cuántos números tiene que aprender?

1 729: 25×64 pesos de entrada, 64 sesgos ocultos, 64 pesos de salida y 1 sesgo final.

**Respuesta 3 (TODO 3):** ¿qué columna esperas que el ensamblaje use más? Si la app le muestra al conductor por qué la tarifa estimada es 70 dólares, ¿cuál de los dos modelos te permite responder?

Distancia, seguida por tarifa fija. El ensamblaje permite revisar importancia y contribuciones por viaje, pero la importancia global por sí sola no explica una predicción. La regla JFK–Manhattan sí explica directamente el monto de USD 70.

**Lo que confirmó la salida, TODO por TODO:**

Boosting: MAE train/prueba 1.0705/1.2754 y ~0.22 s; MLP: 1.0882/1.1695 y ~1.82 s en la verificación. La red tiene 1 729 parámetros. Las tres primeras son distancia, tarifa fija y hora pico.

## Durante el ConcepTest

**Tu voto, antes de discutir en pareja** (A, B, C o D):

Actividad presencial: no hay un voto registrado en esta revisión.

**Tu razonamiento:**

Si el objetivo exige una respuesta estable y auditable, compararía latencia, costo y variación antes de usar un LLM.

**Después de discutir en pareja, ¿cambiaste de voto? ¿Por qué?**

Actividad presencial: no se registró una discusión en pareja.

## Ejercicio 2: tres soluciones sobre los mismos 20 viajes

Solo o en pareja. Notebook: [`starter/ejercicio2_tres_soluciones.ipynb`](./starter/ejercicio2_tres_soluciones.ipynb), sobre el mismo `viajes_features.csv`. Los pasos 1 a 3 tienen `TODO`; los pasos 4 y 5 solo tienen la comprobación.

1. Completa los `TODO` 1 a 3 y corre las celdas hasta la que escribe `prompt_llm.txt`: 30 viajes con su tarifa como ejemplos y 20 viajes sin tarifa.
2. Copia `prompt_llm.txt` completo en un LLM de chat. Guarda los 20 números que responda, uno por línea, en `respuestas_llm.txt`, en la carpeta `starter`.
3. Completa los pasos 4 y 5 y corre sus celdas y la de la comprobación hasta que todas digan `OK`. Los modelos ya están entrenados en el kernel: no hace falta volver a correr las celdas de arriba. Para el paso 5, busca el precio por millón de tokens de entrada del modelo que usaste en la página de precios de su proveedor.

**Respuesta 1:** ¿qué LLM usaste? Completa la tabla con los números de tu corrida.

| | Error en los 20 viajes | Costo de entrenar | Costo de 10 000 viajes al mes | ¿Puedes explicar una predicción? |
|---|---|---|---|---|
| Gradient boosting | 0.8957 | ~0.22 s de CPU | Infraestructura local; sin cobro por tokens | Sí, con análisis de contribución por viaje |
| Red neuronal | 0.9637 | ~1.67 s de CPU | Infraestructura local; sin cobro por tokens | Requiere atribución; no es directamente interpretable |
| LLM | 1.0115 | Sin entrenamiento en este ejercicio | USD 0.4534 de entrada estimada (tarifa API histórica de referencia) | Una explicación generada no prueba qué determinó la cifra |

Se usó ChatGPT para generar las 20 estimaciones guardadas. El costo usa como referencia histórica [USD 1.25 por millón de tokens de entrada de GPT-5](https://developers.openai.com/api/docs/models/gpt-5); no es un cargo de la conversación ni incluye tokens de salida.

**Respuesta 2:** corre el mismo prompt otra vez, en una conversación nueva. ¿Te dio los mismos 20 números? ¿Qué problema le trae eso a una app que le cobra al pasajero?

Se guardó una generación de ChatGPT. No se verificó una segunda conversación independiente. Si dos respuestas cambian para la misma entrada, una app de cobros pierde consistencia y dificulta explicar reclamos.

**Respuesta 3:** busca en tus 20 respuestas la peor predicción del LLM. ¿Qué tiene de particular ese viaje? ¿Lo habría aprendido el ensamblaje con las 2380 filas de entrenamiento?

Fue JFK→JFK, 1.01 km: estimación USD 7.55 y tarifa real USD 11.46, error USD 3.91. No aplica la tarifa fija; el ensamblaje podría aprender parte del patrón si tiene suficientes trayectos similares, pero no necesariamente ese importe.

**Si terminas antes:** el error en los 20 viajes de muestra no es el mismo que en los 595 de prueba. ¿Por qué no se mide el LLM sobre los 595, y qué tan confiable es una comparación sobre 20?

Los 595 viajes exigirían más llamadas, tiempo y costo. Una muestra de 20 permite comparar en igualdad de condiciones, pero puede cambiar el orden entre modelos al variar la muestra.

## Ejercicio 3: ¿qué solución conviene para tu proyecto?

Usa tu pipeline y la tabla de resultados de la sesión pasada. Esta vez no hay plantilla.

### Entregable 1: `comparar_proyecto.ipynb`

Un notebook, al lado de tu `pipeline_proyecto.py`, que importe de ahí tu preparación y tu división, y entrene el mejor ensamblaje de la sesión pasada y una red neuronal simple (`MLPRegressor` o `MLPClassifier`), y registre para cada uno la métrica de prueba, los segundos de entrenamiento y, para la red, la cantidad de parámetros.

### Entregable 2: la prueba del LLM

Elige 10 filas de tu conjunto de prueba y escribe un prompt con algunas filas de entrenamiento como ejemplos, como el de `prompt_llm.txt`. Pásalo a un LLM y registra su métrica sobre esas 10 filas, junto con la de tus dos modelos sobre las mismas 10. Si tu problema no se puede plantear así (por ejemplo, porque cada predicción necesita una historia larga), explica por qué; eso también es una respuesta.

### Entregable 3: la decisión

Una tabla con las tres opciones (métrica, costo, explicabilidad) y un párrafo que diga cuál usarías en tu proyecto y por qué, con los números de tu tabla.

| Opción en Ecobici | Evidencia | Costo y explicación |
|---|---|---|
| LightGBM | MAE 1.85 en las 60 filas del ensayo de prompting | Modelo local; importancia por permutación y perfil por estación |
| MLP | MAE 1.431 en octubre, no en esas 60 filas | Modelo local; explicación individual menos directa |
| LLM | MAE 1.90 en 60 filas | 7.3 s por predicción; salida variable |

Usaría LightGBM cuantil, por menor costo 3:1 y viabilidad operativa. Las métricas de muestras distintas no forman una comparación directa. [Protocolo y resultados](https://github.com/Dmt-155lbs/PSet3-Ecobici-MLflow/blob/308f4d06aa38f3879d8053f9263743a0086314ce/docs/memo.md).

## Antes de la próxima sesión

**Lectura:** ["Version Controlling in Practice: Data, ML Model, and Code"](https://towardsdatascience.com/version-controlling-in-practice-data-ml-model-and-code-e13c518067dc/), Towards Data Science.

Dos compañeros reportan errores distintos para "el mismo" gradient boosting sobre los mismos datos de taxis. ¿Qué tendrías que saber de cada corrida para descubrir por qué no coinciden?

Huella del dataset, código y dependencias, configuración del pipeline, semilla y partición, hiperparámetros y definición exacta de la métrica.
