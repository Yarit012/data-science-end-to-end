"""Ejercicio 1: los resultados de noviembre, para dos audiencias.

tarifas_noviembre.csv tiene los 1156 viajes de noviembre del monitoreo de
la Semana 13: la tarifa que estimo la version 1 del modelo, la que se
cobro, y si el viaje tenia tarifa fija. Este script calcula el resumen por
semana y dibuja dos graficos con los mismos datos: uno para el equipo de
datos (grafico_tecnico.png) y otro para la gerencia (grafico_ejecutivo.png).

    python graficos_tarifa.py
"""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

MAE_PRUEBA = 1.17

viajes = pd.read_csv("tarifas_noviembre.csv")
viajes["semana"] = pd.to_datetime(viajes["fecha_hora_inicio"]).dt.to_period("W").dt.start_time
viajes["error"] = (viajes["tarifa_cobrada"] - viajes["tarifa_estimada"]).abs()
viajes["diferencia"] = viajes["tarifa_cobrada"] - viajes["tarifa_estimada"]

# TODO 1: el resumen por semana: "viajes" (cuantos), "mae" (promedio de
# error), "pagan_20_mas" (fraccion de viajes en que la tarifa cobrada
# supera en mas de 20% a la estimada) y "diferencia" (promedio de
# diferencia, en dolares). Redondea a 3 decimales.
viajes["pagan_20_mas"] = viajes["tarifa_cobrada"] > 1.20 * viajes["tarifa_estimada"]
resumen = viajes.groupby("semana").agg(
    viajes=("error", "size"),
    mae=("error", "mean"),
    pagan_20_mas=("pagan_20_mas", "mean"),
    diferencia=("diferencia", "mean"),
).round(3)
print(resumen.rename(index=lambda fecha: fecha.strftime("%d/%m")).to_string())

# El grafico tecnico: el MAE por semana, separado por tipo de tarifa, con
# el MAE de prueba como referencia.
por_tipo = viajes.groupby(["semana", "es_tarifa_fija"])["error"].mean().unstack()
por_tipo = por_tipo.reindex(resumen.index).rename(columns={0: "Taxímetro", 1: "Tarifa fija"})
figura, eje = plt.subplots(figsize=(7, 4))
# TODO 2: barras agrupadas con por_tipo.plot(kind="bar", ax=eje), una linea
# horizontal en MAE_PRUEBA (eje.axhline, punteada, con label), la
# leyenda, y titulo y ejes que digan que se mide y en que unidad.
por_tipo.rename(index=lambda fecha: fecha.strftime("%d/%m")).plot(kind="bar", ax=eje, rot=0)
eje.axhline(MAE_PRUEBA, color="black", linestyle="--", label=f"Prueba: USD {MAE_PRUEBA:.2f}")
eje.set(title="Error de la tarifa estimada por semana y tipo de tarifa", xlabel="Semana desde el", ylabel="MAE (USD)")
eje.legend()
figura.tight_layout()
figura.savefig("grafico_tecnico.png", dpi=150)

# El grafico ejecutivo: una sola serie, con el mensaje en el titulo.
figura, eje = plt.subplots(figsize=(7, 4))
# TODO 3: una barra por semana con el porcentaje de pasajeros que pagaron mas
# de 20% sobre lo estimado (resumen["pagan_20_mas"] * 100), las dos
# ultimas semanas de otro color, el valor encima de cada barra, y un
# titulo que diga la conclusion, no la metrica.
porcentajes = resumen["pagan_20_mas"] * 100
colores = ["#43799a"] * max(0, len(resumen) - 2) + ["#a6432d"] * min(2, len(resumen))
barras = eje.bar(resumen.index.strftime("%d/%m"), porcentajes, color=colores)
eje.bar_label(barras, labels=[f"{valor:.1f}%" for valor in porcentajes], padding=3)
eje.margins(y=0.22)
eje.set(title="Casi la mitad pagó más del 20% sobre lo estimado",
        xlabel="Semana desde el", ylabel="Pasajeros que pagaron más del 20% extra")
figura.tight_layout()
figura.savefig("grafico_ejecutivo.png", dpi=150)
print("Graficos guardados: grafico_tecnico.png y grafico_ejecutivo.png")
