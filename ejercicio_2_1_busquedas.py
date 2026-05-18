# =============================================================================
# Ejercicio 2.1: Búsqueda secuencial vs. búsqueda binaria
# Descripción: Se genera una lista de 10000 nombres y se compara el
# rendimiento de la búsqueda secuencial contra la búsqueda binaria.
# =============================================================================

import random
import time

# Usar perf_counter para mayor precisión en la medición de tiempos
medir_tiempo = time.perf_counter

# Lista base de nombres para generar datos aleatorios
nombres_base = [
    "Carlos", "Ana", "Luis", "Pedro",
    "Sofia", "Maria", "Juan", "Camila"
]

# Generar lista de 10000 nombres seleccionados aleatoriamente
lista_nombres = [random.choice(nombres_base) for _ in range(10000)]

# -------------------------
# BÚSQUEDA SECUENCIAL
# -------------------------
# Recorre la lista elemento por elemento hasta encontrar el objetivo.
# Complejidad: O(n) en el peor caso.

def busqueda_secuencial(lista, objetivo):
    """Busca un elemento recorriendo la lista de inicio a fin."""
    for i in range(len(lista)):
        if lista[i] == objetivo:
            return i  # Retorna el índice donde se encontró
    return -1  # No se encontró

# Medir tiempo de búsqueda secuencial (peor caso: buscar un nombre que NO está)
inicio = medir_tiempo()
resultado_sec = busqueda_secuencial(lista_nombres, "Alejandro")
fin = medir_tiempo()
tiempo_sec = fin - inicio

print("Búsqueda secuencial (buscar 'Alejandro' - no existe en la lista):")
print(f"  Índice encontrado: {resultado_sec}")
print(f"  Tiempo: {tiempo_sec:.6f} segundos")

# -------------------------
# BÚSQUEDA BINARIA
# -------------------------
# Requiere que la lista esté ordenada.
# Divide el espacio de búsqueda a la mitad en cada iteración.
# Complejidad: O(log n) en el peor caso.

# Primero se ordena la lista (costo O(n log n), pero se hace una sola vez)
lista_ordenada = sorted(lista_nombres)

def busqueda_binaria(lista, objetivo):
    """Busca un elemento en una lista ordenada dividiendo el rango a la mitad."""
    izquierda = 0
    derecha = len(lista) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2

        if lista[medio] == objetivo:
            return medio  # Elemento encontrado
        elif lista[medio] < objetivo:
            izquierda = medio + 1  # Buscar en la mitad derecha
        else:
            derecha = medio - 1  # Buscar en la mitad izquierda

    return -1  # No se encontró

# Medir tiempo de búsqueda binaria (mismo elemento que no existe)
inicio = medir_tiempo()
resultado_bin = busqueda_binaria(lista_ordenada, "Alejandro")
fin = medir_tiempo()
tiempo_bin = fin - inicio

print("\nBúsqueda binaria (buscar 'Alejandro' - no existe en la lista):")
print(f"  Índice encontrado: {resultado_bin}")
print(f"  Tiempo: {tiempo_bin:.6f} segundos")

# -------------------------
# COMPARACIÓN DE RESULTADOS
# -------------------------
print("\n--- Comparación ---")
if tiempo_sec > 0 and tiempo_bin > 0:
    ratio = tiempo_sec / tiempo_bin
    print(f"  La búsqueda binaria fue {ratio:.2f}x más rápida que la secuencial.")
else:
    print("  Ambas búsquedas fueron extremadamente rápidas para medir diferencia.")
print("  Nota: La búsqueda binaria requiere ordenar la lista previamente.")