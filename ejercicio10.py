#Ejercicio 10 – Cálculo distribuido del total
#Calcular Subtotal por chunk y acumular el total global.

import pandas as pd
total_global = 0
for chunk in pd.read_csv("ventas.csv", chunksize=100):

    subtotal = chunk["Total"].sum()
    total_global += subtotal
print("Total global acumulado:", total_global)
