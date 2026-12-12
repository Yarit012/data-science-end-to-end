# Semana 15, Sesión 2: Laboratorio Integrador II

> Objetivo: aplicar de forma integrada los temas de modelado, despliegue, monitoreo y comunicación del curso.

**Sin lectura nueva.**

## El caso

Dos hoteles en Portugal, uno de ciudad y uno de playa. Cada lunes, el área de ingresos decide qué habitaciones de las llegadas de esa semana vuelve a vender, apostando a que esas reservas se van a cancelar. Las dos formas de equivocarse no cuestan lo mismo:

| Error | Qué pasa | Costo |
|---|---|---|
| Se sobrevende y el huésped llega | Hay que alojarlo en otro hotel | 200 euros |
| No se sobrevende y la reserva se cancela | La habitación queda vacía | 100 euros |

Tu trabajo: un modelo que estime la probabilidad de cancelación de cada reserva, puesto a correr cada lunes, vigilado mes a mes y explicado al stakeholder del negocio.

## Los datos

[`starter/reservas_hotel.parquet`](./starter/reservas_hotel.parquet): 119 208 reservas con llegada entre el 1 de julio de 2015 y el 31 de agosto de 2017, de [Hotel booking demand](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand) (Kaggle). Las publicaron Nuno Antonio, Ana de Almeida y Luís Nunes en [*Data in Brief*, 22 (2019), 41-49](https://doi.org/10.1016/j.dib.2018.11.126), con licencia CC BY 4.0. La descripción de cada columna está en la página de Kaggle; el objetivo es `is_canceled`.

El archivo ya está limpio: la fecha de llegada viene armada en `arrival_date`, el texto `"NULL"` de `country`, `agent` y `company` es un nulo, y se quitaron 180 reservas sin huéspedes y 2 con una tarifa imposible. Las filas idénticas se conservan: el dataset no trae identificador (`id_reserva` es el número de fila del original), y los autores dicen que cada fila es una reserva.

## Cómo se trabaja

Todo corre desde la carpeta `starter/`, con MLflow en el puerto 5050:

```
cd laboratorios/semana-15-sesion-02/starter
```

Son seis etapas. En cada una completas los `TODO` del archivo que dice la tabla, corres el script y después `python comprobar.py`. Pasas a la siguiente etapa cuando la tuya dice `OK`: cada script lee lo que dejó el anterior. Los scripts corren sin resolver; la salida de la primera corrida es parte del laboratorio.

| Etapa | Integra | Archivos | `TODO` |
|---|---|---|---|
| 1. El warehouse | Semanas 5 y 11 | `cargar.py` | 1 y 2 |
| 2. Entrenar y elegir | Semanas 9 a 11 | `entrenar.py`, `hotel.py` | 3 a 5 |
| 3. Registrar | Semanas 11 y 13 | `registrar.py` | 6 y 7 |
| 4. Puntuar la semana | Semana 12 | `puntuar_semana.py`, `test_puntuar_semana.py` | 8 a 10 |
| 5. Monitorear y decidir | Semanas 13 a 15 | `monitorear.py` | 11, y dos pasos sin `TODO` |
| 6. Comunicar | Semana 14 | este README | |

`hotel.py` es lo que comparten todas las etapas: las columnas del modelo, la preparación, los costos y `leer(periodo)`, que trae un período desde DuckDB.

## Etapa 1: el warehouse

`cargar.py` crea `hotel.duckdb` con la tabla `reservas` y la vista `reservas_modelo`, que agrega el período de cada reserva: entrenamiento hasta 2016, validación de enero a abril de 2017 y producción de mayo a agosto de 2017. El período de producción hace de "el futuro": el modelo no lo ve hasta la Etapa 5.

```
python cargar.py
```

- [x] Corrí `cargar.py` sin resolver y leí el período provisional.
- [x] TODO 1: el período sale de `arrival_date`.
- [x] TODO 2: el resumen por período muestra reservas, tasa de cancelación y fechas.
- [x] `comprobar.py` dice `Etapa 1: OK`.

**Respuesta 1 (TODO 1 y 2):** con el período provisional, ¿desde qué fecha empezaba la validación? Si el modelo se usa por primera vez en enero de 2017, ¿qué sabría al entrenar que ese día todavía no existe?

La validación provisional empezaba el 1 de julio de 2015. El reparto por identificador mezclaba fechas: el entrenamiento incluía llegadas hasta el 30 de abril de 2017 y resultados que aún no existían el 1 de enero. Al separar por fecha quedaron 78.589 reservas de entrenamiento, 18.442 de validación y 22.177 de producción.

## Etapa 2: entrenar y elegir

`entrenar.py` entrena una regresión logística (la línea base) y un bosque aleatorio, elige el umbral de cada uno por costo en validación y deja las dos corridas en el experimento `cancelaciones-hotel` de MLflow.

```
python entrenar.py
```

- [x] TODO 3: `mejor_umbral` devuelve el umbral de menor costo.
- [x] TODO 4: cada corrida guarda sus métricas y el pipeline como artefacto `modelo`.
- [x] Corrí `entrenar.py` y leí el costo de los dos modelos.
- [x] TODO 5 (`hotel.py`): quité la columna que no se conoce al puntuar, y volví a correr `entrenar.py`.
- [x] `comprobar.py` dice `Etapa 2: OK`.

**Respuesta 2 (antes del TODO 5):** costo 0 y recall 1.0 en los dos modelos. ¿Qué columna lo explica? ¿Qué día se conoce su valor?

La fuga viene de `reservation_status`: informa si la reserva se canceló, terminó en salida o fue una no presentación. Se conoce cuando ocurre ese desenlace, no al hacer la predicción del lunes. Con esa columna ambos modelos tuvieron costo cero y recall 1.

**Respuesta 3 (después del TODO 5):** ¿qué modelo gana, con qué umbral y qué costo? ¿Cuánto ahorra, en euros y en porcentaje, frente a no sobrevender nunca?

Gana el bosque con umbral 0,50, costo de 421.900 €, recall 0,5806 y precisión 0,8487. La logística costó 444.100 € con umbral 0,55. Frente a no sobrevender, el ahorro en validación fue 673.600 − 421.900 = 251.700 €, un 37,37 %.

## Etapa 3: registrar

`registrar.py` toma la corrida más barata de la última ejecución de `entrenar.py`, la registra como una versión nueva de `cancelaciones-hotel` con su umbral como etiqueta y le pone el alias `produccion`.

```
python registrar.py
```

- [x] TODO 6: las corridas quedan ordenadas por `metrics.costo_validacion`.
- [x] TODO 7: la versión nueva tiene el alias `produccion`.
- [ ] Vi la versión, su etiqueta `umbral` y su corrida en la pestaña **Models** de MLflow.
- [x] `comprobar.py` dice `Etapa 3: OK`.

**Respuesta 4:** en MLflow, el experimento tiene también las corridas con costo 0. ¿Por qué `registrar.py` no eligió una de ellas? Si alguien pregunta dentro de un mes con qué columnas se entrenó el modelo de `produccion`, ¿dónde lo ves?

El registro filtra por el último valor de `params.ejecucion` antes de ordenar por costo. Las corridas con fuga quedaron en una ejecución anterior. Desde Models → cancelaciones-hotel → produccion se abre la corrida vinculada y se consulta el parámetro `columnas`. En la ejecución local se registró la versión 1, etiqueta `umbral=0.5`, corrida `9adc1dd6b09a489f9f556b2b4978ddb4`.

## Etapa 4: puntuar la semana

`puntuar_semana.py` carga la versión `produccion` y su umbral desde el registro, trae de DuckDB las llegadas de la semana y escribe `semana_<lunes>.csv`, con la versión que puntuó cada reserva.

```
python puntuar_semana.py 2017-08-07
pytest -v
```

- [x] TODO 8: la consulta trae las llegadas del lunes al domingo.
- [x] TODO 9: `puntuar` devuelve las cinco columnas del docstring.
- [x] TODO 10: `test_sobrevender_sigue_al_umbral` tiene sus `assert`, y `pytest -v` pasa.
- [x] `comprobar.py` dice `Etapa 4: OK`.

**Respuesta 5:** ¿cuántas llegadas tiene la semana del 7 de agosto y cuántas se sobrevenden? Esta decisión se toma en lote, el lunes. ¿Qué tendría que pasar en el hotel para que hiciera falta puntuar cada reserva en línea, al momento de hacerla?

Del 7 al 13 de agosto hubo 1.089 llegadas previstas y 236 propuestas de sobreventa. Haría falta puntuar en línea si el hotel decidiera aceptar o rechazar una reserva en ese instante según el riesgo de cancelación y el inventario disponible.

**Respuesta 6 (TODO 10):** antes de escribir los `assert`, ¿qué decía `pytest` de `test_sobrevender_sigue_al_umbral`? ¿Por qué eso no prueba nada?

Antes de agregar los assert, pytest informó PASSED: ejecutó las llamadas sin excepciones, pero no comparó el resultado esperado. Ahora se exige que las tres reservas se marquen con 0,3 y ninguna con 0,4.

## Etapa 5: monitorear y decidir

`monitorear.py` puntúa las reservas de mayo a agosto de 2017 con la versión `produccion` y arma, mes por mes, el recall, el costo con y sin modelo, el PSI de `lead_time` contra el entrenamiento y una decisión. Después, la tasa de reubicación de los huéspedes de Portugal y del resto. El criterio está en las constantes del principio del archivo.

```
python monitorear.py
```

- [x] TODO 11: `psi`, la misma función de la Semana 14, Sesión 1.
- [x] `con_decision`, sin `TODO`: sigue el docstring.
- [x] `reubicados_por_grupo`, sin `TODO`: sigue el docstring.
- [x] `comprobar.py` dice `Etapa 5: OK`.

**Respuesta 7:** ¿qué meses dicen `ajustar`, y por cuál de las dos condiciones cada uno? ¿Algún mes dice `retirar`? ¿Qué significa eso en euros?

El límite de recall es 0,85 × 0,5806 = 0,49351. Mayo y junio se mantienen. Julio se ajusta por ambas razones (PSI 0,308 > 0,25 y recall 0,473); agosto solo por recall (0,436; PSI 0,227). No se retira en ningún mes: el ahorro mensual simulado fue 116.900 €, 92.400 €, 30.600 € y 34.200 €, respectivamente.

**Respuesta 8:** el PSI compara cada mes contra todo el entrenamiento, que incluye eneros y febreros. ¿El PSI de julio mide deriva, o mide el verano? ¿Contra qué referencia compararías julio de 2017?

El PSI detecta una diferencia en la anticipación de las reservas, pero no separa deriva de estacionalidad. Compararía julio de 2017 con julio de 2015 y julio de 2016 por separado, usando los mismos cortes y distinguiendo los dos hoteles.

**Respuesta 9:** ¿qué meses salen para revisar? De cada 100 huéspedes de Portugal que llegaron en julio, ¿a cuántos se reubicó? ¿Y del resto? `country` es una columna del modelo: ¿la dejarías? ¿Qué necesitas saber para decidirlo, y quién decide?

Julio y agosto requieren revisión. En julio se reubicaron unas 12,6 de cada 100 reservas portuguesas que llegaron frente a 8,8 del resto (578 y 2.748 llegadas, respectivamente). En agosto fueron 9,6 frente a 6,5. No mantendría country sin probar una alternativa: compararía costos, recall y reubicaciones por grupo con y sin país, controlando por hotel y canal. Gerencia y Cumplimiento deben decidir con Operaciones si se justifica usarlo.

## Etapa 6: comunicar

Con los números de `monitoreo.csv` y `reubicados.csv`, escribe lo que le dirías el 1 de septiembre de 2017 a la gerencia del hotel, que decide si el modelo sigue.

**El título (la conclusión, en una oración):**

Mantendría el modelo con revisión humana y lo ajustaría antes de ampliar la sobreventa.

**El número que la sostiene, en euros, con su supuesto:**

Entre mayo y agosto el costo simulado bajó de 899.800 € a 625.700 €: 274.100 € de ahorro, suponiendo 200 € por reubicación y 100 € por habitación vacía y que se revende cada reserva marcada.

**La limitación que tienen que conocer:**

El ahorro no es ingreso observado. En julio y agosto detectamos menos de la mitad de las cancelaciones y las reservas de Portugal soportaron más reubicaciones. No sabemos cuánto se debe a la temporada ni cuánto cuesta perder la confianza del huésped.

**El pedido (qué decisión necesitas de ellos):**

Solicito aprobar un piloto con revisión manual de las sobreventas y una comparación con un modelo sin país. Revisaremos costos y diferencias entre grupos al cierre del mes; si el costo iguala o supera al de no sobrevender, suspenderemos la automatización.

## Checklist final

- [x] `python comprobar.py` dice `OK` en las cinco etapas.
- [x] `pytest -v` pasa.
- [x] Las nueve respuestas y la Etapa 6 están escritas, con sus números.
- [x] Hiciste commit y push de `starter/` y de este README a tu fork (`hotel.duckdb` y el registro de MLflow no se suben).

**Si terminas antes:** agrega `assigned_room_type` a `CATEGORICAS`, vuelve a correr `entrenar.py` y compara el costo. ¿Cuándo se conoce el tipo de habitación asignada? ¿La usarías para puntuar la semana?

En una corrida separada con assigned_room_type, la logística bajó a 441.200 € y el bosque a 419.200 € (2.700 € menos que el bosque elegido). La habitación asignada puede cambiar hasta el check-in. No usaría su valor final el lunes sin un historial que demuestre qué se sabía entonces.
