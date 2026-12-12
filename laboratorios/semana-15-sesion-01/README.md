# Semana 15, Sesión 1: Ética operativa y criterios de retirada de modelos

> Objetivo de la sesión: argumentar bajo qué criterios operativos y éticos el modelo de tu proyecto, u otro caso real discutido en clase, debería ajustarse o retirarse de producción.

**Lectura previa de esta sesión:** ["AI Model Lifecycle Management: From Development to Decommissioning"](https://blog.cognitiveview.com/ai-model-lifecycle-management-from-development-to-decommissioning/), CognitiveView.

**Referencia de esta sesión:** *Designing Machine Learning Systems*, Cap. 11: The Human Side of Machine Learning.

## Requisitos antes de esta sesión

Nada nuevo que instalar. Los dos ejercicios usan los datos de noviembre de la Semana 13: los viajes con la tarifa estimada y la cobrada, y los pagos con sus contracargos.

## Antes de empezar

A partir de la lectura previa:

**¿En qué fases divide el artículo la vida de un modelo? ¿Qué dice sobre cuándo hay que retirarlo y qué hay que hacer al retirarlo?**

CognitiveView distingue desarrollo y entrenamiento, evaluación y pruebas, despliegue y monitoreo, mantenimiento y mejora continua, y retirada. Si el modelo queda obsoleto o incumple normas, hay que documentar la causa, desconectarlo de forma controlada y conservar o eliminar los datos según las reglas aplicables, dejando evidencia para auditoría.

**El artículo dice que un modelo se retira cuando queda obsoleto o deja de cumplir una norma. ¿Alcanza eso para decidir, un lunes cualquiera, si el modelo de tu proyecto se apaga?**

No. El lunes necesito una señal medible, una referencia, un plazo, un responsable y un respaldo. Un modelo puede seguir cumpliendo la norma y aun así perjudicar a los usuarios.

## Pregunta de apertura

La sesión pasada te pregunté bajo qué condición apagarías el modelo de tu proyecto, y quién tendría que enterarse. Escribe tu respuesta de entonces, o la de hoy si cambió.

En ECOBICI activaría el perfil histórico si, incluso después de reentrenar, el costo iguala o supera al de la regla durante dos lotes seguidos. Operaciones decide e informa a despacho, ingeniería y datos.

## Ejercicio 1: el criterio de la tarifa, en código

Carpeta: [`starter/ejercicio1/`](./starter/ejercicio1/). [`tarifas_noviembre.csv`](./starter/ejercicio1/tarifas_noviembre.csv) son los mismos 1156 viajes de la sesión pasada. [`criterio_retirada.py`](./starter/ejercicio1/criterio_retirada.py) aplica, semana por semana, un criterio escrito en las constantes del principio: cuándo se reentrena el modelo, cuándo se apaga y qué zonas hay que revisar. Los 4 `TODO`: el ajuste, el retiro, las zonas y la decisión.

```
python criterio_retirada.py
```

**Respuesta 1 (TODO 1 y 2):** el 47% de los pasajeros pagó más de 20% sobre lo estimado en la semana del 16 de noviembre. ¿Apagarías el modelo esa misma semana, o esperarías a la siguiente? ¿Qué pierdes en cada caso?

El 16 ajustaría y advertiría al pasajero que la estimación puede fallar. El 47,1 % supera el umbral de daño del 25 %, pero es la primera semana. Retirar de inmediato evita otra semana de errores a costa de perder estimaciones útiles si fue algo puntual. Esperar expone a más pasajeros: el 23 todavía afecta al 46,4 %, así que retiraría la versión.

**Respuesta 2 (TODO 3):** antes del aumento del 16 de noviembre, el modelo parecía funcionar: solo 4.4% de los pasajeros pagaba más de 20% sobre lo estimado. ¿Crees que eso vale igual para todas las zonas de origen? ¿Cuál esperas que esté peor, y por qué?

No. Revisaría Harlem: 4 de 39 viajes (10,3 %) frente al 4,4 % general. Supera el doble y el mínimo de 30. La muestra pequeña aconseja comprobar rutas y horarios antes de atribuir una causa.

**Respuesta 3 (TODO 4):** la tabla final dice `ajustar` en la semana del 16 y `retirar` en la del 23. ¿Qué tiene que pasar el día que el script dice `retirar`? ¿Qué ve el pasajero en la app a partir de ese momento?

Operaciones desactiva esa versión, deja constancia del incidente y avisa a soporte y datos. La app muestra la tarifa fija cuando corresponde; en los demás casos indica que el precio depende del taxímetro y que no hay estimación disponible. Solo volvería tras validar el ajuste por zona.

## Durante el ConcepTest

**Tu voto, antes de discutir en pareja** (A, B, C o D):

_(tu voto)_

**Tu razonamiento:**

Pendiente de la votación personal en clase.

**Después de discutir en pareja, ¿cambiaste de voto? ¿Por qué?**

Pendiente de la discusión en pareja.

## Ejercicio 2: el criterio del fraude

Solo o en pareja. Carpeta: [`starter/ejercicio2/`](./starter/ejercicio2/). Los pagos de noviembre de la Semana 13, con un archivo nuevo, [`tarjetas.csv`](./starter/ejercicio2/tarjetas.csv), que dice si cada tarjeta es nacional o extranjera. Hoy es 14 de diciembre. [`criterio_fraude.py`](./starter/ejercicio2/criterio_fraude.py) tiene los mismos pasos del Ejercicio 1, con el recall en vez del MAE, el costo semanal de la Semana 14 en vez de los pasajeros que pagan de más, y el origen de la tarjeta en vez de la zona. Los pasos 1 a 3 tienen `TODO`. Los pasos 4 (la decisión) y 5 (nuevo: las semanas que todavía no se pueden juzgar) solo tienen un comentario. Resuelve y corre `python comprobar.py` hasta que los cinco pasos digan `OK`; después, `python criterio_fraude.py`.

**Respuesta 1:** ¿qué decisión te dio la semana del 23 de noviembre? ¿Por qué el script no la juzga todavía, si su recall ya está calculado?

Esperar. Al 14 de diciembre hay 66 fraudes confirmados y un recall provisional de 0,394. El domingo 29 de noviembre más 21 días da el 20 de diciembre. Hasta entonces pueden cambiar tanto el numerador como el denominador.

**Respuesta 2:** ¿qué origen de tarjeta te salió para revisar? Ponlo en la unidad de quien paga: de cada 100 compras legítimas de ese grupo, ¿a cuántas el sistema las manda a revisión? ¿Y en el total?

Tarjetas extranjeras: 9,8 de cada 100 compras legítimas, frente a 3,5 de cada 100 en total. El grupo tiene 244 pagos legítimos y supera el mínimo de 200.

**Respuesta 3:** ese grupo aparece en las semanas en que el modelo funcionaba bien: el recall era 0.77 y 0.74. ¿Ajustar, retirar o seguir igual? ¿Quién tendría que decidirlo, y qué necesita saber?

Ajustaría la revisión sin retirar todo el modelo. El recall mide fraudes detectados, no la fricción para clientes legítimos. Riesgos y Operaciones deben comparar falsas alarmas, tiempos de espera, reclamos y pérdidas por origen antes de probar un nuevo umbral.

**Si terminas antes:** cambia `HOY` a `"2026-12-21"` y corre de nuevo. ¿Qué cambia en la semana del 23, y por qué una semana de espera cambió la decisión?

Al 21 de diciembre la semana del 23 ya está madura: 82 fraudes, recall 0,402 y costo de 2.056 dólares en vez de 1.717. Junto con los 2.359 del 16, son dos semanas consecutivas con al menos 1.734 dólares de costo. La decisión cambia a retirar.

## Ejercicio 3: el criterio de retirada de tu proyecto

Usa tu proyecto en [`psets/proyecto/`](../../psets/README.md). Esta vez no hay plantilla.

### Entregable: `docs/criterio_retirada.md`

- **Qué reemplaza al modelo** si se apaga: la línea base de tu PSet 3, una regla o el proceso de antes, y qué pierde quien usa las predicciones mientras tanto.
- **Las condiciones**, cada una con su respuesta (revisar, ajustar o retirar), una métrica que tu monitoreo ya registra (la de desempeño, la de deriva o una de sistema), el umbral, cuántos períodos seguidos tiene que cumplirse y por qué ese número.
- **Al menos una condición por grupo:** el grupo de tus datos donde un error del modelo cae sobre alguien distinto (una zona, un tipo de cliente, un producto), con su métrica desagregada y el mínimo de casos para juzgarlo. Si en tu proyecto ninguno aplica, explica por qué.
- **Qué riesgo justifica cada condición:** operativo (lo que cuesta un error) o ético (a quién perjudica y si puede reclamar).
- **Quién decide y quién se entera** en cada respuesta, y qué tiene que cumplir una versión nueva para volver a producción.
- **Lo que tu criterio no ve:** una situación en que el modelo empeora sin que ninguna condición se cumpla.

**¿Qué condición de tu criterio se hubiera cumplido ya, con los datos de tu monitoreo de las Semanas 13 y 14?**

En el [monitoreo de ECOBICI](https://github.com/Dmt-155lbs/proyecto_final/blob/0e9c9362f5b6196426b3b263c4a44153dac10358/docs/monitoreo.csv), L07 y L08 superaron 2,90 con 4,55 y 4,24; L09 y L10 también, con 4,31 y 3,38. Tocaba ajustar. No correspondía retirar: el costo fue menor que el de la regla en los diez lotes. Véase el [criterio de retirada](../../psets/proyecto/docs/criterio_retirada.md).

**¿En qué grupo de tus datos el error del modelo perjudica más, y por qué ese y no otro?**

Por tamaño, las estaciones grandes (35 o más) registraron 0,854 bicis no anticipadas en promedio entre lotes, frente a 0,581 en medianas y 0,561 en pequeñas. Allí queda más demanda observada sin prever por estación y franja. No implica que cada usuario individual tenga mayor riesgo: falta medir también a quienes encontraron la estación vacía.

## Antes de la próxima sesión

**Sin lectura nueva.** La próxima sesión es el Laboratorio Integrador II: el recorrido de las Semanas 8 a 15 (warehouse en DuckDB, entrenamiento, registro, predicción por lotes, monitoreo y criterio de retirada) en un solo proyecto, sobre reservas de hotel. Llega con MLflow respondiendo en tu Codespace (`bash .devcontainer/mlflow-server.sh` desde la raíz si no responde). El PSet 4 vence ese día.
