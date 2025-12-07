#Ejercicio 14 – Benchmark
#Comparar tiempo de procesamiento: método normal vs lectura por chunks.

import pandas as pd
import time

start = time.time()
df = pd.read_csv("ventas.csv")
suma_normal = df["Total"].sum()
t1 = time.time() - start

start = time.time()
suma_chunks = 0
for chunk in pd.read_csv("ventas.csv", chunksize=1000):
    suma_chunks += chunk["Total"].sum()
t2 = time.time() - start

print(f"Suma normal = {suma_normal} en {t1:.4f} seg")
print(f"Suma por chunks = {suma_chunks} en {t2:.4f} seg")
