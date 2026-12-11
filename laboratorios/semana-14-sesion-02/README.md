# Semana 14, Sesión 2: Comunicación técnica y ejecutiva de los resultados

> Objetivo de la sesión: adaptar la presentación de los resultados y limitaciones de tu proyecto a una audiencia técnica y a una audiencia ejecutiva.

**Lectura previa de esta sesión:** ["How to Effectively Communicate Results to Stakeholders As a Data Scientist"](https://medium.com/@sahin.samia/how-to-effectively-communicate-results-to-stakeholders-as-a-data-scientist-711e88dd464f), Sahin Samia.

**Referencia de esta sesión:** *Designing Machine Learning Systems*, Cap. 11: The Human Side of Machine Learning.

## Requisitos antes de esta sesión

Nada nuevo que instalar. Hoy se escribe más de lo que se programa: los dos scripts preparan los números y los gráficos, y el trabajo es decidir qué se dice a quién.

## Antes de empezar

A partir de la lectura previa:

**Según el artículo, ¿qué hay que saber de la audiencia antes de preparar la presentación? ¿Qué recomienda hacer con la jerga técnica?**

Identificar quién escucha, qué decisión debe tomar y cuánto detalle necesita. Traducir jerga a ejemplos, unidades y consecuencias del negocio.

**¿Qué lugar le da el artículo a las limitaciones y a la incertidumbre de los resultados?**

Explicarlas de forma que modifiquen la interpretación y la decisión. Distinguir evidencia de supuestos y evitar prometer efectos no medidos.

## Pregunta de apertura

¿Qué cambia entre explicarle tu proyecto a otro científico de datos y a quien paga la factura? Escribe la primera oración que le dirías a cada uno.

«Evaluamos el costo 3:1 y el recall@10 de Ecobici en diez lotes temporales de noviembre».

«Con el mismo límite de camiones, el modelo anticipa más salidas, pero todavía no elige mejor qué estaciones atender primero».

## Ejercicio 1: noviembre, para dos audiencias

Carpeta: [`starter/ejercicio1/`](./starter/ejercicio1/). [`tarifas_noviembre.csv`](./starter/ejercicio1/tarifas_noviembre.csv) tiene los 1156 viajes de noviembre del monitoreo de la Semana 13: la tarifa estimada por la versión 1, la cobrada y si el viaje tenía tarifa fija. [`graficos_tarifa.py`](./starter/ejercicio1/graficos_tarifa.py) calcula el resumen por semana y dibuja dos gráficos con los mismos datos, `grafico_tecnico.png` y `grafico_ejecutivo.png`. Los 3 `TODO`: el resumen, el gráfico técnico y el gráfico ejecutivo.

```
python graficos_tarifa.py
```

**Respuesta 1 (TODO 1):** el MAE pasó de 1.18 a 4.29. Antes de calcularlo: ¿qué número de la tabla le dirías a la gerente de operaciones, que nunca oyó hablar del MAE?

El porcentaje que pagó más del 20% extra: subió de 2.7% la semana del 2-nov a 47.1% la del 16-nov; es una consecuencia que puede interpretar directamente.

**Respuesta 2 (TODO 2 y 3):** los dos gráficos usan los mismos viajes. Haz una lista de todo lo que cambia entre uno y otro: la métrica, el título, la cantidad de series, los colores.

El técnico muestra MAE en USD, dos series (taxímetro y fija) y la referencia de prueba. El ejecutivo muestra un porcentaje, una serie, resalta las últimas dos semanas y pone el hallazgo en el título.

**Respuesta 3:** escribe las dos diapositivas. Cada una tiene un título que es una oración completa, el gráfico y como máximo cuatro líneas.

Gráficos generados: [técnico](./starter/ejercicio1/grafico_tecnico.png) y [ejecutivo](./starter/ejercicio1/grafico_ejecutivo.png).

**Diapositiva técnica** (para el equipo de datos):

**El error subió en las tarifas de taxímetro desde el 16 de noviembre**

Se unieron 1 156 predicciones a cobros y se calculó MAE semanal por tipo de tarifa. El MAE global llegó a 4.29 USD frente a 1.17 en prueba. Es un replay de un mes; los datos por sí solos no aíslan causas distintas a las del escenario.

**Diapositiva ejecutiva** (para la gerente de operaciones):

**Casi la mitad pagó más del 20% sobre lo estimado**

El 16-nov el porcentaje alcanzó 47.1%; el cobro medio superó la estimación en USD 4.23. Actualizar el estimador de taxímetro y pedir a Operaciones validar el cambio con los próximos cobros.

## Durante el ConcepTest

**Tu voto, antes de discutir en pareja** (A, B, C o D):

Actividad presencial: no hay un voto registrado en esta revisión.

**Tu razonamiento:**

Para gerencia, llevaría primero el impacto, la decisión recomendada y el límite de la evidencia.

**Después de discutir en pareja, ¿cambiaste de voto? ¿Por qué?**

Actividad presencial: no se registró una discusión en pareja.

## Ejercicio 2: el fraude, en dólares

Solo o en pareja. Carpeta: [`starter/ejercicio2/`](./starter/ejercicio2/). El reporte técnico de la Semana 13 decía que el recall de la semana del 16 cayó de 0.74 a 0.28. [`costos_fraude.py`](./starter/ejercicio2/costos_fraude.py) lo traduce a dólares con los costos de la Semana 11 (40 por fraude no detectado, 3 por revisar un pago legítimo). Los pasos 1 a 3 tienen `TODO`: los errores por semana, su costo y el costo de una semana normal. Los pasos 4 (la oración para la gerencia) y 5 (lo que cuesta un mes así) solo tienen un comentario. Resuelve y corre `python comprobar.py` hasta que los cinco pasos digan `OK`; después, `python costos_fraude.py`.

**Respuesta 1:** ¿qué oración te dio el paso 4? ¿Qué le falta para que la gerente pueda decidir algo?

«La semana del 2026-11-16, el fraude que no detectamos y las revisiones costaron 2359 dolares, 2.7 veces una semana normal». Falta una acción concreta y cómo verificarla.

**Respuesta 2:** escribe el mensaje ejecutivo completo, en cinco oraciones como máximo: qué pasó, cuánto cuesta, qué recomiendan, qué necesitan y qué riesgo queda.

Los fraudes omitidos y las revisiones costaron USD 2 359 la semana del 16, frente a USD 867 en una semana normal. Si se repite cuatro semanas, son USD 5 968 adicionales. Recomendamos revisar el umbral en una muestra etiquetada y dimensionar la cola de revisión. Pedimos aprobación para probar el cambio con control y criterios de reversión. Sin etiquetas maduras, el beneficio sigue siendo una proyección.

**Respuesta 3:** el costo de 40 dólares por fraude no detectado es una suposición de la Semana 11. ¿Dónde lo dirías, en el mensaje ejecutivo o en el técnico? ¿Qué pasa con tu recomendación si el costo real fuera la mitad?

En el técnico aparece como supuesto explícito; en el ejecutivo aclararía que es una estimación. Con USD 20 por omisión, el exceso mensual sería USD 3 008 bajo las mismas decisiones; volvería a optimizar el umbral.

## Ejercicio 3: los resultados de tu proyecto, dos veces

Usa tu proyecto en [`psets/proyecto/`](../../psets/README.md). Esta vez no hay plantilla.

### Entregable 1: `docs/resultados_tecnico.pdf`

Una diapositiva para otra persona del equipo de datos: el modelo y la línea base, la métrica de la Semana 11 con su esquema de validación, lo que mostró el monitoreo y las limitaciones, con los números.

### Entregable 2: `docs/resultados_ejecutivo.pdf`

La misma diapositiva para quien decide si se usa el modelo: un título que dice la conclusión, el resultado en la unidad de quien decide (dinero, tiempo, casos), qué recomiendan, qué necesitan y qué no hace el modelo. Sin el nombre del algoritmo ni de la métrica.

Puedes armar las dos diapositivas en lo que prefieras (Google Slides, PowerPoint, Markdown exportado) y guardarlas en PDF.

**¿Qué número de tu proyecto usaste en la versión ejecutiva que no aparece en la técnica? ¿De dónde salió?**

La [versión ejecutiva](https://github.com/Dmt-155lbs/proyecto_final/blob/0e9c9362f5b6196426b3b263c4a44153dac10358/docs/resultados_ejecutivo.pdf) presenta 44% menos salidas no anticipadas en la simulación: 1.22 M frente a 2.17 M del perfil. Son acumulados de ventanas solapadas, no bicicletas únicas.

**¿Qué limitación dejaste en las dos versiones, y cómo la dijiste en cada una?**

El ranking de 10 estaciones no mejora. En técnica, recall@10 ≈ 0.58 frente a 0.59; para Operaciones: anticipar más bicis no implica elegir mejor las primeras estaciones.

## Antes de la próxima sesión

**Lectura:** ["AI Model Lifecycle Management: From Development to Decommissioning"](https://blog.cognitiveview.com/ai-model-lifecycle-management-from-development-to-decommissioning/), CognitiveView.

Hoy escribiste "qué no hace el modelo" en una diapositiva. Ahora imagina que sí lo hace mal: ¿bajo qué condición apagarías el modelo de tu proyecto, y quién tendría que enterarse?

Si el costo iguala o supera al perfil estacional dos lotes seguidos, avisaría a Operaciones y al equipo de modelo y usaría el respaldo documentado.
