#Ejercicio 8 – Filtrado múltiple
#Filtrar simultáneamente por: rango de Total, producto específico y conjunto de clientes.


import pandas as pd

df = pd.read_csv("ventas.csv")

min_total = 100
max_total = 5000
producto = "Laptop"
clientes = ["Carlos Pérez"]

mask = (
    df['Total'].between(min_total, max_total) &
    (df['Producto'] == producto) &
    df['Cliente'].isin(clientes)
)

print(df[mask])
