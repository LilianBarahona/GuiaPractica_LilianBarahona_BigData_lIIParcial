#Ejercicio 3 – Campos dependientes
#Crear columna descuento y Total_con_descuento. Mostrar primeras filas.
import pandas as pd

df = pd.read_csv("ventas.csv")

# Agregar columna de descuento del 10% sobre el total
df["descuento"] = df["Total"] * 0.1
df["Total_con_descuento"] = df["Total"] - df["descuento"]

print("Primeros registros con nuevas columnas:")
print(df.head())
