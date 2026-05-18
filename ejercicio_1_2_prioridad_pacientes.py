# =============================================================================
# Ejercicio 1.2: Simulando una cola de prioridad con Heap
# Descripción: Se simula una cola de pacientes en urgencias donde cada
# paciente tiene un nombre y una prioridad (1 = máxima prioridad).
# Se usa un min-heap para atenderlos en orden de prioridad.
# =============================================================================

import heapq


def atender_pacientes(lista_pacientes):
    """
    Recibe una lista de tuplas (prioridad, nombre) y atiende
    a los pacientes en orden de prioridad usando un min-heap.
    Retorna una lista con el orden de atención.
    """
    # Crear una copia para no modificar la lista original
    cola = lista_pacientes.copy()

    # Convertir la lista en un heap (reorganiza los elementos
    # para cumplir la propiedad de min-heap)
    heapq.heapify(cola)

    orden_atencion = []

    # Extraer pacientes uno a uno según prioridad
    # heappop() siempre extrae el menor elemento (menor prioridad = más urgente)
    while cola:
        prioridad, nombre = heapq.heappop(cola)
        orden_atencion.append((prioridad, nombre))
        print(f"Atendiendo a {nombre} con prioridad {prioridad}")

    return orden_atencion


# --- Ejemplo de uso ---
pacientes = [
    (5, "Juan"),
    (1, "Ana"),
    (3, "Pedro"),
    (2, "Luisa")
]

print("Orden de atención:")
atender_pacientes(pacientes)

# --- Prueba adicional con más pacientes ---
print("\n--- Segunda prueba ---")
pacientes_2 = [
    (4, "Carlos"),
    (1, "Diana"),
    (2, "Sofia"),
    (5, "Miguel"),
    (1, "Laura"),
    (3, "Andres")
]

print("Orden de atención:")
atender_pacientes(pacientes_2)