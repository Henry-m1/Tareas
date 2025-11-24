import importlib, time, json, sys
from pathlib import Path

SCRIPTS = ["codigo_original", "codigo_optimizado", "codigo_numpy_sieve"]
REPS = 3      # Cambia a 5 si tu PC lo aguanta
LIMIT = 20000 # Para pruebas rápidas; puedes subirlo a 100000

results = {}

for module in SCRIPTS:
    tiempos = []
    for i in range(REPS):
        start = time.perf_counter()
        m = importlib.import_module(module)
        importlib.reload(m)
        m.main(LIMIT)
        elapsed = time.perf_counter() - start
        tiempos.append(elapsed)
    results[module] = tiempos

with open("times_all.json", "w") as f:
    json.dump(results, f, indent=2)

print("Listo. Se guardó times_all.json con los tiempos.")
