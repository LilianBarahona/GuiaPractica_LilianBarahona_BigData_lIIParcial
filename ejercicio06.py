#Ejercicio 6 – Filtrado y ordenamiento
#Filtrar registros por Total y ordenarlos de mayor a menor.


import pandas as pd

df = pd.read_csv("ventas.csv")

filtrado = df[df["Total"] > 10]
ordenado = filtrado.sort_values("Total", ascending=False)

print(ordenado.head())
