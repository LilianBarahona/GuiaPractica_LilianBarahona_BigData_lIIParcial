#Ejercicio 13 – Agrupación multinivel
# Cliente y Producto, sumar Totales y mostrar primeros registros.

import pandas as pd
df = pd.read_csv("ventas.csv")
agrupado = df.groupby(["Cliente", "Producto"])["Total"].sum().reset_index()
print(agrupado.head())
print("Total registros agrupados:", len(agrupado))

