# =============================================================================
# Ejercicio 1.1: Top-K elementos usando Min-Heap
# Descripción: Dada una lista de 1000 números aleatorios, se encuentran los
# 10 más grandes utilizando un montículo (heap).
# =============================================================================

import random
import heapq

# Generar una lista con 1000 números aleatorios entre 1 y 10000
numeros = [random.randint(1, 10000) for _ in range(1000)]

# Usar heapq.nlargest() para obtener los 10 números más grandes.
# Internamente, esta función mantiene un min-heap de tamaño k=10.
# Recorre la lista y solo inserta en el heap si el elemento es mayor
# que el mínimo actual del heap, manteniendo siempre los k más grandes.
top_10 = heapq.nlargest(10, numeros)

print("Los 10 números más grandes son:")
print(top_10)

# --- Justificación de eficiencia ---
# Ordenar toda la lista tiene complejidad O(n log n), donde n = 1000.
# Usar un heap de tamaño k tiene complejidad O(n log k), donde k = 10.
# Como log(10) << log(1000), el enfoque con heap es significativamente
# más rápido cuando k es mucho menor que n.
# Además, el heap usa memoria O(k) adicional, mientras que ordenar
# requiere O(n) memoria adicional.