#Ejercicio 12 – Unificación de DataFrames
#Leer chunks, concatenarlos, mostrar DataFrame resultante.

import pandas as pd

chunks = []

for chunk in pd.read_csv("ventas.csv", chunksize=100):
    chunks.append(chunk)

df = pd.concat(chunks, ignore_index=True)

print(df.head())
print("Total filas:", len(df))