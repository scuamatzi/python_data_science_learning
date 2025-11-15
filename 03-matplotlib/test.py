import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Config

plt.rcParams["figure.figsize"] = (10, 6)
plt.rcParams["figure.dpi"] = 100

x = np.linspace(0, 10, 100)
y = np.sin(x)

plt.figure(figsize=(8, 4))
plt.plot(x, y)
plt.title("Función Seno")
plt.xlabel("x")
plt.ylabel("sen(x)")
plt.grid(True)
plt.show()
