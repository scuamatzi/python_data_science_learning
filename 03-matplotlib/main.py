import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Meses
meses = [
    "Ene",
    "Feb",
    "Mar",
    "Abr",
    "May",
    "Jun",
    "Jul",
    "Ago",
    "Sep",
    "Oct",
    "Nov",
    "Dic",
]

categorias = ["Electronica", "Ropa", "Hogar", "Deportes"]

regiones = ["Norte", "Sur", "Este", "Oeste", "Centro"]

# dataframe
np.random.seed(42)

data = []

for mes in meses:
    for categoria in categorias:
        for region in regiones:
            # Ventas mensuales con tendencia estacional
            mes_idx = meses.index(mes)
            base_ventas = 1000 + 500 * np.sin(mes_idx / 12 * 2 * np.pi)

            # Añadir variacion por categoria
            cat_factor = (
                1.5
                if categoria == "Electronica"
                else 1.2
                if categoria == "Ropa"
                else 0.9
                if categoria == "Hogar"
                else 0.7
            )

            # Añadir variacion por region
            reg_factor = (
                1.3
                if categoria == "Norte"
                else 1.1
                if categoria == "Centro"
                else 0.9
                if categoria == "Sur"
                else 1.0
                if categoria == "Este"
                else 0.8
            )

            # Calcular ventas con algo de ruido aleatorio
            ventas = (
                base_ventas * cat_factor * reg_factor * (1 + np.random.normal(0, 0.1))
            )

            # Ventas diarias promedio
            dias_mes = 30
            ventas_diarias = ventas / dias_mes

            data.append(
                {
                    "Mes": mes,
                    "Categoria": categoria,
                    "Region": region,
                    "Ventas": ventas,
                    "Ventas_diarias": ventas_diarias,
                }
            )

    # Crear dataframe
df = pd.DataFrame(data)

### Grfico de linea
ventas_mensuales = df.groupby("Mes")["Ventas"].sum().reindex(meses)
#
# plt.figure(figsize=(12, 6))
# plt.plot(
#    ventas_mensuales.index, ventas_mensuales.values, "b-o", linewidth=2, markersize=8
# )
# plt.title("Ventas Mensuales", fontsize=16)
# plt.xlabel("Mes", fontsize=12)
# plt.ylabel("Ventas", fontsize=12)
# plt.grid(True, linestyle="--", alpha=0.7)
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.show()

# Gráfico de barra
ventas_categoria = df.groupby("Categoria")["Ventas"].sum()
#
# plt.figure(figsize=(10, 6))
# ventas_categoria.plot(kind="bar", color="green")
# plt.title("Ventas por categoria", fontsize=16)
# plt.xlabel("Categoria", fontsize=12)
# plt.ylabel("Ventas Totales", fontsize=12)
# plt.grid(True, axis="y", linestyle="--", alpha=0.7)
# plt.tight_layout()
# plt.show()

# Gráfico Circular
ventas_region = df.groupby("Region")["Ventas"].sum()
#
# plt.figure(figsize=(10, 6))
# plt.pie(
#    ventas_region,
#    labels=ventas_region.index,
#    autopct="%1.1f%%",
#    startangle=90,
#    shadow=True,
#    explode=[0.05] * len(ventas_region),
# )
# plt.title("Distribución de Ventas por Región", fontsize=16)
# plt.axis("equal")
# plt.tight_layout()
# plt.show()

# Multiples gráficos usando OOP
fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))

# 1 - Ventas por mes
ax1.plot(ventas_mensuales.index, ventas_mensuales.values, "b-o")
ax1.set_title("Ventas Mensuales")
ax1.set_xlabel("Mes")
ax1.set_ylabel("Ventas")
ax1.grid(True)
ax1.tick_params(axis="x", rotation=45)

# 2 - Vetnas por categría
ventas_categoria.plot(kind="bar", ax=ax2, color="green")
ax2.set_title("Ventas por categoría")
ax2.set_xlabel("Categoria", fontsize=10)
ax2.set_ylabel("Ventas Totales")
ax2.grid(True, axis="y")

# 3 - Distribución por región
ax3.pie(
    ventas_region,
    labels=ventas_region.index,
    autopct="%1.1f%%",
    startangle=90,
    shadow=True,
)
ax3.set_title("Distribución por Región")
ax3.axis("equal")

# 4 - Histograma de ventas diarias
ax4.hist(df["Ventas_diarias"], bins=20, color="purple", alpha=0.7)
ax4.set_title("Distribución de Ventas diarias")
ax4.set_xlabel("Ventas diarias")
ax4.set_ylabel("Frecuencia")
ax4.grid(True, axis="y")
plt.tight_layout()
plt.show()
