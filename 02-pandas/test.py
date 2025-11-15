import pandas as pd
import numpy as np

lista = [
    10,
    20,
    30,
    40,
    50,
]
serie = pd.Series(lista)

print(serie)

dictionary = {"a": 110, "b": 120, "c": 130, "d": 140, "e": 150}
serie2 = pd.Series(dictionary)
print(serie2)

print("\n Resumen estadístico:")

print(serie2.describe())

# Dataframe from an array

np.random.seed(42)
array = np.random.rand(4, 3)
array2 = array * 10
df = pd.DataFrame(array2, columns=["A", "B", "C"])

print("Dataframe from a numpy random array")
print(df)
