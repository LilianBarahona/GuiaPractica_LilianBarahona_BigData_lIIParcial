#Ejercicio 4 – Validación y corrección de tipos
#Verificar que Cantidad, Precio_Unitario y Total sean numéricos. Convertir valores inválidos. Reemplazar no-numéricos por promedios.

import pandas as pd

df = pd.read_csv("ventas.csv")

for col in ["Cantidad", "PrecioUnitario", "Total"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    df[col] = df[col].fillna(df[col].mean())

print(df.head())
