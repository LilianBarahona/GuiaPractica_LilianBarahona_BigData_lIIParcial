#Ejercicio 1 – Limpieza básica de datos
#Cargar ventas.csv, detectar valores nulos, eliminar nulos, eliminar duplicados y mostrar el total final de registros.

import pandas as pd

df = pd.read_csv("ventas.csv")


print("Registros iniciales:", len(df))
print("\nNulos por columna:")
print(df.isnull().sum())

df = df.dropna()
df = df.drop_duplicates()

print("\nRegistros finales:", len(df))




