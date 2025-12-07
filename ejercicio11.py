#Ejercicio 10 – Cálculo distribuido del total
#Calcular Subtotal por chunk y acumular el total global.
import pandas as pd

acumulado = pd.Series(dtype=float)

for chunk in pd.read_csv("ventas.csv", chunksize=100):
    # Asegurar Total numérico si hace falta:
    chunk['Total'] = pd.to_numeric(chunk['Total'], errors='coerce').fillna(0)
    grupo = chunk.groupby('Producto')['Total'].sum()
    acumulado = acumulado.add(grupo, fill_value=0)

# Presentación ordenada
acumulado = acumulado.sort_values(ascending=False)
print(acumulado)