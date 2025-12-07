#Ejercicio 15 – Resúmenes y exportación segmentada
#Crear resumen por producto y cliente, exportarlos, y además exportar archivos por partición de producto (nombres válidos para Windows).

import pandas as pd

df = pd.read_csv("ventas.csv")

# Asegurar columna Total
if "Total" not in df.columns:
    df["Total"] = df["Cantidad"] * df["PrecioUnitario"]

# Resumen por producto
resumen = df.groupby("Producto")["Total"].sum().reset_index()
resumen.columns = ["Producto", "TotalVentas"]
resumen.to_csv("resumen_ventas_por_producto.csv", index=False)

print("\nResumen por producto")
print(resumen)

# Resumen por cliente
resumen_cliente = df.groupby("Cliente")["Total"].sum().reset_index()
resumen_cliente.columns = ["Cliente", "TotalCompras"]
resumen_cliente.to_csv("resumen_compras_por_cliente.csv", index=False)

print("\nResumen por cliente")
print(resumen_cliente)


# Exportar archivos segmentados por producto 

for producto in df["Producto"].unique():

    
    nombre = str(producto).replace("/", "_").replace("\\", "_").replace('"', "")

    # Filtrar ese producto
    df_producto = df[df["Producto"] == producto]

    # Exportar
    df_producto.to_csv(f"producto_{nombre}.csv", index=False)

print("\nArchivos por producto generados exitosamente.")
