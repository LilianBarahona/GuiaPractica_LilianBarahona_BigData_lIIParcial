#Ejercicio 9 – Lectura por chunks
#Leer ventas.csv en bloques y contar total de registros procesados.

import pandas as pd

total = 0
for chunk in pd.read_csv("ventas.csv", chunksize=100):
    total += len(chunk)

print("Total procesado:", total)




