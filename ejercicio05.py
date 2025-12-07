#Ejercicio 5 – Cálculo de nuevas columnas avanzadas
#Crear Impuesto, Total_Final y clasificar los totales en rangos (Bajo, Medio, Alto).


import pandas as pd

df = pd.read_csv("ventas.csv")

df["Impuesto"] = df["Total"] * 0.12
df["Total_Final"] = df["Total"] + df["Impuesto"]

def clasificar(x):
    if x < 20:
        return "Bajo"
    elif x < 100:
        return "Medio"
    return "Alto"

df["Rango_Total"] = df["Total_Final"].apply(clasificar)

print(df[["Total", "Impuesto", "Total_Final", "Rango_Total"]].head())
