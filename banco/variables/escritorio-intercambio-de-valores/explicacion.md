**Tabla completa:**

| Línea | a | b | temp | Salida |
|-------|---|---|------|--------|
| 1     | 7 | - | -    | -      |
| 2     | 7 | 3 | -    | -      |
| 3     | 7 | 3 | 7    | -      |
| 4     | 3 | 3 | 7    | -      |
| 5     | 3 | 7 | 7    | -      |
| 6     | 3 | 7 | 7    | `3 7`  |

**Respuesta:** El programa imprime `3 7`

**Explicación:**
Este es el algoritmo clásico de intercambio de valores usando una variable temporal:
1. Guardamos el valor de `a` (7) en `temp`
2. Asignamos el valor de `b` (3) a `a`
3. Asignamos el valor de `temp` (7) a `b`
4. Resultado: `a` tiene 3 y `b` tiene 7 (valores intercambiados)
