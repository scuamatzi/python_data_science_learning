# caso práctico
import pandas as pd
import numpy as np

# randomlist1 = np.random.rand(8) * 1000
randomlist1 = np.random.randint(20, 101, 8) * 10
# randomlist2 = np.random.rand(8) * 1000
randomlist2 = np.random.randint(10, 102, 8) * 10
datos_ventas = {
    "Region": ["Norte", "Norte", "Sur", "Sur", "Este", "Este", "Oeste", "Oeste"],
    "Producto": ["A", "B", "A", "B", "A", "B", "A", "B"],
    # "Ventas": [100, 150, 200, 250, 300, 350, 400, 450],
    "Ventas": randomlist1.tolist(),
    # "Gastos": [50, 100, 150, 200, 250, 300, 350, 400],
    "Gastos": randomlist2.tolist(),
}
# print(randomlist1)

df_ventas = pd.DataFrame(datos_ventas)
print(df_ventas)


df_ventas["Beneficio"] = df_ventas["Ventas"] - df_ventas["Gastos"]
print("\nDataframe de ventas con columna de Beneficios\n")

print(df_ventas)

print("\nAnálisis por Región\n")
ventas_por_region = df_ventas.groupby("Region")[["Ventas", "Gastos", "Beneficio"]].sum()
print(ventas_por_region)

print("\nAnálisis por Producto\n")
ventas_por_producto = df_ventas.groupby("Producto")[
    ["Ventas", "Gastos", "Beneficio"]
].sum()
print(ventas_por_producto)

print("\nRegión con mayor beneficio\n")
region_max_beneficio = ventas_por_region["Beneficio"].idxmax()
print(f"La región con mayor beneficio es: {region_max_beneficio}")


print("\nProducto con mayor beneficio\n")
producto_max_beneficio = ventas_por_producto["Beneficio"].idxmax()
print(f"El producto con mayor beneficio es: {producto_max_beneficio}")
