# Semana 11, Sesión 2: Esquemas de validación y evaluación de modelos

> Objetivo de la sesión: seleccionar un esquema de validación adecuado al contexto de los datos de tu proyecto (aleatorio, temporal, por grupo) y elegir la métrica de evaluación correcta según el costo relativo de cada tipo de error.

**Lectura previa de esta sesión:** ["How Metrics (and LLMs) Can Trick You: A Field Guide to Paradoxes"](https://towardsdatascience.com/how-metrics-and-llms-can-trick-you-a-field-guide-to-paradoxes/), Towards Data Science.

**Referencia de esta sesión:** *Designing Machine Learning Systems*, Chip Huyen, capítulo 6 (desarrollo y evaluación de modelos offline).

## Requisitos antes de esta sesión

Nada nuevo que instalar: todo lo de hoy está en scikit-learn. Ten a mano tu `pipeline_proyecto.py` y el modelo final que elegiste la sesión pasada. Los laboratorios de hoy son notebooks, como los de la Semana 10 y la sesión pasada.

## Antes de empezar

A partir de la lectura previa:

**Según el artículo, ¿qué es la paradoja de la exactitud (accuracy paradox)? ¿Qué métricas recomienda en su lugar?**

Con una clase minoritaria, acertar casi todos los negativos da accuracy alta sin detectar casos positivos. Revisaría recall, precision, F1 o PR-AUC y una métrica según el costo.

**El artículo cita la ley de Goodhart: "cuando una medida se convierte en objetivo, deja de ser una buena medida". ¿Qué ejemplo da, y qué tiene que ver con elegir un modelo por una sola métrica?**

Al optimizar una medida proxy se puede mejorar el número mientras empeora el resultado que importa; premiar accuracy en fraude empuja a declarar todos los pagos legítimos.

## Pregunta de apertura

La sesión pasada elegiste el modelo con menor error sobre los 595 viajes de prueba. ¿Cuánto cambiaría ese error si la división hubiera sido otra? ¿Lo viste en algún lado del registro?

La sesión anterior mostró 1.2754 y 1.1867 para boosting en dos cortes; un único número no mide estabilidad.

## Ejercicio 1: tres formas de validar el mismo modelo

Notebook: [`starter/ejercicio1_validacion.ipynb`](./starter/ejercicio1_validacion.ipynb), sobre [`starter/viajes_features.csv`](./starter/viajes_features.csv), con la preparación de [`starter/preparacion_taxis.py`](./starter/preparacion_taxis.py). Ya trae una función `evaluar` que corre una validación cruzada con el esquema que le pases y guarda el error de cada pliegue. Los 4 `TODO` son tres esquemas de validación y dos métricas. Córrelo completo una vez antes de tocar nada (**Run All**).

**Respuesta 1 (TODO 1):** con una sola división, el gradient boosting dio 1.2754 y el bosque 1.3016. Con 5 pliegues al azar, ¿esperas que los cinco errores del gradient boosting sean parecidos entre sí? ¿Cuánto esperas que varíen?

Los cinco errores al azar son relativamente cercanos: 1.16 a 1.28, con desviación de 0.0361.

**Respuesta 2 (TODO 2):** en la validación temporal, cada pliegue entrena con los viajes anteriores y valida con los siguientes. ¿Esperas un error mayor o menor que con pliegues al azar? ¿Por qué?

Esperaría mayor error porque entrena solo con pasado y dispone de menos datos en los primeros cortes. Aquí fue 1.3099 frente a 1.2288.

**Respuesta 3 (TODO 3):** en la validación por zona, ninguna zona de origen aparece a la vez en entrenamiento y en validación. ¿Qué pliegue crees que va a tener el peor error?

El último fue el peor, MAE 6.43. Separar zonas expone rutas y niveles de tarifa que el entrenamiento no vio.

**Respuesta 4 (TODO 4):** la app muestra una tarifa estimada antes del viaje, y el pasajero reclama si la real sale más de 20% por encima. ¿Qué métrica dice mejor cuántos reclamos va a haber: el MAE, el RMSE, o el porcentaje de viajes subestimados en más de 20%?

El porcentaje de viajes cuyo cobro supera la estimación en más de 20%, porque traduce directamente la regla de reclamo.

**Lo que confirmó la tabla, esquema por esquema:**

| Esquema/modelo | Promedio | Desviación | Peor pliegue |
|---|---:|---:|---:|
| Azar/boosting | 1.2288 | 0.0361 | 1.28 |
| Azar/bosque | 1.2880 | 0.0291 | 1.34 |
| Temporal/boosting | 1.3099 | 0.0693 | 1.40 |
| Zona/boosting | 2.2996 | 2.0648 | 6.43 |

## Durante los ConcepTests

**ConcepTest 1. Tu voto, antes de discutir en pareja** (A, B, C o D):

Actividad presencial: no hay un voto registrado en esta revisión.

**Tu razonamiento:**

Elegir cortes que reproduzcan el tipo de dato nuevo que recibirá el modelo.

**Después de discutir en pareja, ¿cambiaste de voto? ¿Por qué?**

Actividad presencial: no se registró una discusión en pareja.

**ConcepTest 2. Tu voto, antes de discutir en pareja** (A, B, C o D):

Actividad presencial: no hay un voto registrado en esta revisión.

**Tu razonamiento:**

La exactitud no refleja el costo de omitir fraudes; mediría la matriz de confusión y el costo al umbral elegido.

## Ejercicio 2: el 95% que no detecta nada

Solo o en pareja. Notebook: [`starter/ejercicio2_fraude_y_umbral.ipynb`](./starter/ejercicio2_fraude_y_umbral.ipynb), sobre [`starter/pagos_taxi.csv`](./starter/pagos_taxi.csv): 6000 pagos de la app de taxis, de los que unos 300 resultaron fraudulentos. Mismo esqueleto del Ejercicio 1, con un problema de clasificación. Los pasos 1 a 3 tienen `TODO`; los pasos 4 y 5 solo tienen la comprobación. Complétalos hasta que todas digan `OK`.

**Respuesta 1:** ¿qué accuracy tiene la línea base que nunca predice fraude? ¿Y qué recall?

95.08% de accuracy y 0% de recall.

**Respuesta 2:** ¿cuánto mejora la accuracy del gradient boosting sobre la línea base, y cuánto mejora el recall? ¿Cuál de los dos números describe mejor lo que gana la empresa?

Accuracy sube 2.04 puntos, de 95.08% a 97.12%; recall sube 46.10 puntos. El recall informa cuántos fraudes se recuperan.

**Respuesta 3:** con el umbral 0.5, ¿cuántos fraudes deja pasar el gradient boosting? ¿Qué umbral eligió el paso 5, y cuántos fraudes y falsas alarmas tiene con ese umbral?

A 0.50 deja pasar 159. El mínimo de costo se obtuvo a 0.10: 122 fraudes no detectados y 222 falsas alarmas; costo USD 5 546.

**Si terminas antes:** si la revisión manual de una falsa alarma costara 20 dólares en vez de 3, ¿el umbral elegido sube o baja? Cambia la constante y comprueba.

Sube a 0.50 entre los umbrales ensayados: USD 6 640. La alarma falsa más cara favorece enviar menos pagos a revisión.

## Ejercicio 3: la validación y la métrica de tu proyecto

Usa tu `pipeline_proyecto.py` y el modelo final de la sesión pasada. Esta vez no hay plantilla.

### Entregable 1: `validacion_proyecto.ipynb`

Un notebook, al lado de tu `pipeline_proyecto.py`, que evalúe tu modelo final (y el segundo mejor) con validación cruzada, con dos esquemas: el que corresponde a tus datos (temporal si predices el futuro, por grupo si la misma entidad aparece muchas veces, estratificado si clasificas una clase poco frecuente) y uno al azar, para comparar. El notebook guarda una tabla con el promedio, la desviación y cada pliegue.

### Entregable 2: la métrica del negocio

Escribe qué error es más caro en tu proyecto (sobreestimar o subestimar, un falso positivo o un falso negativo) y cuánto, aunque sea aproximado. Calcula en el mismo notebook una métrica que refleje ese costo, además de la métrica que venías usando.

### Entregable 3: respuestas

**¿Qué esquema de validación corresponde a tu proyecto, y por qué?**

Validación por fecha con tres pliegues de días y hueco de un día. Predice el futuro y no debe compartir franjas ni horizontes de etiqueta entre particiones.

**¿Cambió la conclusión entre el esquema al azar y el tuyo? Muestra los números.**

El PSet usa cortes temporales. No reporta un resultado aleatorio equivalente; la evidencia de fuga es que calcular el perfil con todo el dataset vuelve la CV entre 10% y 20% más optimista por pliegue.

**¿La diferencia entre tu modelo final y el segundo es mayor que la variación entre pliegues? ¿Sigues eligiendo el mismo?**

Sí: costo 2.509 frente a 2.805, brecha de 0.296, mayor que la mayor desviación de 0.132. Se conservó LightGBM.

**¿Qué métrica del negocio elegiste, y qué dice que no decía la anterior?**

Costo 3:1: penaliza más las bicicletas no anticipadas que las alertas de más. MAE trata ambos errores igual; recall@10 comprueba además la prioridad con cupo operativo.

## Antes de la próxima sesión

**Lectura:** ["MLOps: Batch vs Online ML Systems"](https://medium.com/mlops-republic/mlops-batch-vs-online-ml-system-cbacee834837), MLOps Republic.

La app de taxis usa dos modelos: uno estima la tarifa antes de pedir el viaje, otro decide si un pago es fraude. ¿Alguno de los dos se podría calcular una vez por noche para todos los casos posibles? ¿Cuál tiene que responder en el momento, y en cuánto tiempo?

Las tarifas de viajes ya reservados se pueden precalcular. Para nuevas cotizaciones o autorizar un pago se necesita respuesta en línea, dentro del presupuesto de latencia de la pantalla de pago.
