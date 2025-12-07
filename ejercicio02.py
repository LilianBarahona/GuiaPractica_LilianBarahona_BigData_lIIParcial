#Ejercicio 2 – Normalización de texto
#Normalizar nombres de clientes y productos (mayúsculas, título). Mostrar valores antes y después.

import pandas as pd

df = pd.read_csv("ventas.csv")

print("Antes - Clientes únicos:")
print(df["Cliente"].unique())

print("\nAntes - Productos únicos:")
print(df["Producto"].unique())

# Normalizar: Cliente a título, Producto a mayúsculas 
df["Cliente_normalizado"] = df["Cliente"].astype(str).str.title()
df["Producto_normalizado"] = df["Producto"].astype(str).str.upper()

print("\nDespués - Clientes únicos (normalizado):")
print(df["Cliente_normalizado"].unique())

print("\nDespués - Productos únicos (normalizado):")
print(df["Producto_normalizado"].unique())

# Mostrar una muestra antes/después para comparar
print("\nMuestra antes:")
print(df[["Cliente", "Producto"]].head())

print("\nMuestra después:")
print(df[["Cliente_normalizado", "Producto_normalizado"]].head())
