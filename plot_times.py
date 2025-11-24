import json
import matplotlib.pyplot as plt
import numpy as np

with open("times_all.json") as f:
    times = json.load(f)

scripts = list(times.keys())
means = [np.mean(times[s]) for s in scripts]
data = [times[s] for s in scripts]

plt.bar(scripts, means)
plt.ylabel("Tiempo (s)")
plt.title("Comparativa de tiempos")
plt.savefig("comparativa_tiempos.png")
plt.close()

plt.boxplot(data, labels=scripts)
plt.ylabel("Tiempo (s)")
plt.title("Distribución")
plt.savefig("distribucion_tiempos.png")
plt.close()
