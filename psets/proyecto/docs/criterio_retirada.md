# ECOBICI: cuándo dejar de usar la predicción

El despachador decide a qué estaciones enviar los diez camiones y puede corregir la lista si conoce cierres o eventos. Retirar la versión significa activar el respaldo (`MODO_RESPALDO=1`): la API indica `respaldo: true` y usa el perfil histórico por estación, día y franja. Se conserva una lista de prioridades, pero se pierde sensibilidad a cambios recientes. En los diez lotes simulados, la regla dejó más salidas sin anticipar que el modelo.

## Decisiones por lote de monitoreo de tres días

| Señal y duración | Acción, responsable y aviso | Motivo |
|---|---|---|
| Más de 5 % de faltantes en una variable de flujo o más de 5 % de filas sin predicción en un lote | Ingeniería de datos pausa la lista automática, avisa al despachador y corrige la ingesta. Usar respaldo hasta validar el lote. | Una sola interrupción puede dejar estaciones fuera del reparto; esperar otro lote prolonga el daño. |
| Costo 3:1 del modelo superior a 2,90 en dos lotes consecutivos | Ciencia de datos inicia el ajuste y presenta la comparación a Operaciones. Avisar a despacho. | El costo penaliza más subestimar la demanda. El umbral procede de la media más dos desviaciones de octubre; dos lotes reducen falsas alarmas por eventos aislados. |
| Costo del modelo igual o superior al de la regla durante dos lotes consecutivos aun después del reentrenamiento | Operaciones ordena retirar; ingeniería activa el respaldo y avisa a despacho y al equipo de datos. | Si el deterioro persiste después del ajuste, se consume capacidad sin ventaja frente a la regla. Dos lotes evitan decidir por un solo feriado. |
| Dentro de zona o tamaño, la media de bicis no anticipadas del peor grupo supera el doble de la del mejor durante tres lotes seguidos | Operaciones y datos revisan cobertura y errores, informan a despacho y atención al usuario y ajustan el reparto si persiste. | El promedio puede ocultar que las mismas personas no encuentran bicicleta. Tres lotes permiten distinguir persistencia de picos locales. |

Para la comparación de grupos propongo exigir al menos 1.000 observaciones estación-franja por grupo en cada lote (unas 3,5 estaciones con cobertura completa en tres días). Es un mínimo operativo, no una garantía estadística. Separar estaciones sin clasificación y revisar la cobertura si faltan casos. Atención al usuario debe registrar reclamos por estación y hora.

## Regreso a producción y límite

Operaciones aprueba el regreso tras dos lotes en paralelo con costos menores que la regla y no superiores a 2,90, datos válidos y sin brechas de grupo pendientes. Ingeniería verifica la API y el respaldo, registra la versión y avisa al despachador.

Una estación vacía puede registrar cero salidas aunque haya demanda. El modelo podría acertar las salidas observadas mientras los usuarios se van sin bicicleta. Contrastaría minutos sin inventario y reclamos con las predicciones.

Base: [criterio del equipo](https://github.com/Dmt-155lbs/proyecto_final/blob/0e9c9362f5b6196426b3b263c4a44153dac10358/docs/criterio_retirada.md) y [monitoreo](https://github.com/Dmt-155lbs/proyecto_final/blob/0e9c9362f5b6196426b3b263c4a44153dac10358/docs/monitoreo.csv). El mínimo de casos y las condiciones de regreso son propuestas para este ejercicio.
