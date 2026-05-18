# Taller Evaluativo - Montículos y Algoritmos de Búsqueda

## Estructura de Datos - Unidad 4
Manuela Barrera Caro
---

## Comandos para ejecutar cada archivo

```bash
python ejercicio_1_1_topk.py
python ejercicio_1_2_prioridad_pacientes.py
python ejercicio_2_1_busquedas.py
python ejercicio_2_2_autocompletado.py
```

> **Nota:** Ejecutar desde la carpeta `Taller_Unidad4`. Requiere Python 3.x con las librerías estándar `heapq`, `bisect`, `random` y `time`.

---

## Parte 1: Montículos en acción

### Ejercicio 1.1 - Top-K elementos

**Justificación de eficiencia:**

| Método | Complejidad temporal | Complejidad espacial |
|--------|---------------------|---------------------|
| Ordenar toda la lista | O(n log n) | O(n) |
| Heap de tamaño k | O(n log k) | O(k) |

Con n = 1000 y k = 10:
- Ordenar: O(1000 × log 1000) ≈ O(1000 × 10) = 10,000 operaciones
- Heap: O(1000 × log 10) ≈ O(1000 × 3.3) = 3,300 operaciones

El enfoque con heap es **~3x más rápido** porque solo mantiene un mini-heap de tamaño k. Cada vez que encuentra un número mayor que el mínimo del heap, lo reemplaza con un costo de O(log k). No necesita comparar ni reorganizar los n elementos completos.

Además, a medida que n crece (millones de datos), la diferencia se vuelve aún más significativa, y el heap usa memoria O(k) = O(10) constante frente a O(n) del ordenamiento.

### Ejercicio 1.2 - Cola de prioridad de pacientes

**¿Por qué un heap es adecuado para colas de prioridad?**

Un min-heap garantiza que el elemento con menor valor (mayor prioridad) siempre está en la raíz. Esto permite:
- **Inserción** de un nuevo paciente: O(log n)
- **Extracción** del paciente más urgente: O(log n)
- **Consultar** el siguiente paciente: O(1)

Comparado con una lista simple:
- Lista desordenada: inserción O(1), pero extracción O(n) (hay que buscar el mínimo).
- Lista ordenada: extracción O(1), pero inserción O(n) (hay que mantener el orden).

El heap ofrece el mejor balance para operaciones dinámicas de inserción y extracción.

---

## Parte 2: Búsqueda aplicada

### Ejercicio 2.1 - Búsqueda secuencial vs. binaria

**Análisis comparativo:**

| Algoritmo | Complejidad | Requisitos | Mejor uso |
|-----------|-------------|-----------|-----------|
| Secuencial | O(n) | Ninguno | Listas pequeñas o sin ordenar |
| Binaria | O(log n) | Lista ordenada | Listas grandes ya ordenadas |

Con n = 10,000:
- Búsqueda secuencial: hasta 10,000 comparaciones en el peor caso.
- Búsqueda binaria: máximo log₂(10,000) ≈ 14 comparaciones.

**Consideración importante:** La búsqueda binaria requiere que la lista esté ordenada. Si la lista cambia frecuentemente, el costo de ordenar O(n log n) puede no compensar. Para búsquedas repetidas sobre datos estáticos, la binaria es claramente superior.

### Ejercicio 2.2 - Autocompletado con bisect

**¿Por qué usar `bisect` para autocompletado?**

`bisect_left` localiza en O(log n) la posición donde comenzarían las palabras con el prefijo dado. Luego solo se recorren las m coincidencias consecutivas (ya que la lista está ordenada, todos los nombres con el mismo prefijo están juntos).

- **Complejidad total:** O(log n + m), donde m = coincidencias encontradas.
- **Sin bisect (fuerza bruta):** O(n), recorriendo toda la lista.

Para un diccionario grande (miles de nombres), `bisect` reduce drásticamente el tiempo al saltar directamente al rango relevante.

---

## Resumen de decisiones de diseño

1. Se usó `heapq.nlargest()` por ser la forma más idiomática y eficiente en Python para obtener los k mayores.
2. La cola de prioridad se implementó con `heapq` aprovechando que Python usa min-heaps nativamente (prioridad 1 = más urgente).
3. Se midieron tiempos con `time.perf_counter()` para demostrar la diferencia práctica entre algoritmos con mayor precisión.
4. Se usó `bisect.bisect_left()` para el autocompletado, aprovechando la propiedad de localidad en listas ordenadas.
