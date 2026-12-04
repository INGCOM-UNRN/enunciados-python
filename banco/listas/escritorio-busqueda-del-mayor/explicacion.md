**Tabla completa:**

| Iteración | i | datos[i] | maximo (antes) | Condición | maximo (después) | Salida |
|-----------|---|----------|----------------|-----------|------------------|--------|
| Inicial   | - | 23       | 23             | -         | 23               | -      |
| 1         | 1 | 45       | 23             | `45 > 23` → `True` | 45    | -      |
| 2         | 2 | 12       | 45             | `12 > 45` → `False` | 45   | -      |
| 3         | 3 | 67       | 45             | `67 > 45` → `True` | 67    | -      |
| 4         | 4 | 34       | 67             | `34 > 67` → `False` | 67   | -      |
| Final     | - | -        | 67             | -         | 67               | `Máximo: 67` |

**Respuesta:** El programa imprime `Máximo: 67`

**Explicación:**
Este es el algoritmo de búsqueda del máximo:
1. Inicializamos `maximo` con el primer elemento: 23
2. Recorremos el resto de la lista (desde índice 1):
   - Comparamos 45 con 23: 45 es mayor, actualizamos `maximo = 45`
   - Comparamos 12 con 45: 12 no es mayor, mantenemos `maximo = 45`
   - Comparamos 67 con 45: 67 es mayor, actualizamos `maximo = 67`
   - Comparamos 34 con 67: 34 no es mayor, mantenemos `maximo = 67`
3. El valor máximo encontrado es 67

:::{tip}
Este patrón es fundamental: siempre comenzamos con el primer elemento como "candidato" y luego lo comparamos con los demás.
:::
