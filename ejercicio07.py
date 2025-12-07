#Ejercicio 7 – Búsqueda dinámica por nombre
#Solicitar texto al usuario y buscar coincidencias en la columna Cliente (insensible a may/min).



import pandas as pd

df = pd.read_csv("ventas.csv")

texto = input("Buscar cliente: ")

mask = df['Cliente'].astype(str).str.contains(texto, case=False, na=False)

print(df[mask])
