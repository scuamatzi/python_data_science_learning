import numpy as np

temperaturas = np.array(
    [
        [10, 12, 15, 18, 20, 23, 25, 24, 22, 18, 14, 11],
        [9, 11, 14, 17, 21, 24, 26, 25, 21, 17, 13, 10],
        [10, 13, 15, 19, 22, 25, 27, 26, 23, 19, 15, 12],
    ]
)

meses = [
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
]
anios = [2020, 2021, 2022]

print(f"Temperatura media global: {np.mean(temperaturas):.1f}°C")
print(f"Temperatura máxima registrada: {np.max(temperaturas)}°C")
print(f"Temperatura mínima registrada: {np.min(temperaturas)}°C")

temp_media_mensual = np.mean(temperaturas, axis=0)
for i, temp in enumerate(temp_media_mensual):
    print(f"{meses[i]}: {temp:.2f}°C")

mes_mas_caluroso = np.argmax(temp_media_mensual)
print(
    f"Mes más caluroso: {meses[mes_mas_caluroso]} ({temp_media_mensual[mes_mas_caluroso]:2f}°C)"
)

mes_mas_frio = np.argmin(temp_media_mensual)
print(f"Mes más frío: {meses[mes_mas_frio]} ({temp_media_mensual[mes_mas_frio]:.2f}°C)")

print("Temperatura media por año.")
temp_media_anual = np.mean(temperaturas, axis=1)

for i, temp in enumerate(temp_media_anual):
    print(f"{anios[i]} {temp:.1f}°C")


anio_mas_caluroso = anios[np.argmax(temp_media_anual)]
print(f"\nAño más caluroso: {anio_mas_caluroso} ({np.max(temp_media_anual):.2f}°C)")

print("\nDiferencia de temperaturas entre 2020 y 2022 por mes:")
diff = temperaturas[2] - temperaturas[0]

for i, temp in enumerate(diff):
    print(f"{meses[i]}: {temp:+.3f}°C")

# def main():
#    print("Hello from 01-numpy!")
#
#
# if __name__ == "__main__":
#    main()
