# =============================================================================
# Ejercicio 2.2: Sistema de autocompletado con búsqueda binaria
# Descripción: Dado un prefijo, se retornan todos los nombres de una lista
# ordenada que comienzan con ese prefijo, usando bisect para ubicar
# eficientemente el punto de inicio.
# =============================================================================

import bisect

# Lista ordenada de nombres (debe estar ordenada para que bisect funcione)
nombres = sorted([
    "Carlos",
    "Camila",
    "Camilo",
    "Carolina",
    "Daniel",
    "David",
    "Diana",
    "Sofia",
    "Santiago",
    "Samuel",
    "Daniela",
    "Alejandro",
    "Andrea",
    "Antonio"
])


def autocompletar(lista, prefijo):
    """
    Retorna todos los elementos de la lista ordenada que comienzan
    con el prefijo dado.

    Usa bisect_left para encontrar la posición donde iniciaría el prefijo
    en la lista ordenada, evitando recorrer elementos anteriores.
    Complejidad: O(log n + m), donde m es la cantidad de coincidencias.
    """
    resultados = []

    # bisect_left encuentra la posición donde se insertaría el prefijo
    # manteniendo el orden. Esto nos lleva directamente al primer
    # candidato posible, sin recorrer toda la lista.
    posicion = bisect.bisect_left(lista, prefijo)

    # Desde esa posición, avanzamos mientras los nombres coincidan
    while posicion < len(lista) and lista[posicion].startswith(prefijo):
        resultados.append(lista[posicion])
        posicion += 1

    return resultados


# --- Pruebas con diferentes prefijos ---
print("Lista de nombres disponibles:")
print(nombres)

print(f"\nAutocompletar 'Ca': {autocompletar(nombres, 'Ca')}")
print(f"Autocompletar 'D':  {autocompletar(nombres, 'D')}")
print(f"Autocompletar 'Da': {autocompletar(nombres, 'Da')}")
print(f"Autocompletar 'S':  {autocompletar(nombres, 'S')}")
print(f"Autocompletar 'An': {autocompletar(nombres, 'An')}")
print(f"Autocompletar 'Z':  {autocompletar(nombres, 'Z')}")  # Sin resultados