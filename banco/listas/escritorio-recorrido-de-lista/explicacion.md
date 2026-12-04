**Tabla completa:**

| Línea | numeros | i | len(numeros) | Condición | numeros[i] | Salida |
|-------|---------|---|--------------|-----------|------------|--------|
| 1     | [10,20,30] | - | 3         | -         | -          | -      |
| 2     | [10,20,30] | 0 | 3         | -         | -          | -      |
| 3     | [10,20,30] | 0 | 3         | `True`    | 10         | -      |
| 4     | [10,20,30] | 0 | 3         | -         | 10         | `10`   |
| 5     | [10,20,30] | 1 | 3         | -         | -          | -      |
| 3     | [10,20,30] | 1 | 3         | `True`    | 20         | -      |
| 4     | [10,20,30] | 1 | 3         | -         | 20         | `20`   |
| 5     | [10,20,30] | 2 | 3         | -         | -          | -      |
| 3     | [10,20,30] | 2 | 3         | `True`    | 30         | -      |
| 4     | [10,20,30] | 2 | 3         | -         | 30         | `30`   |
| 5     | [10,20,30] | 3 | 3         | -         | -          | -      |
| 3     | [10,20,30] | 3 | 3         | `False`   | -          | -      |

**Respuesta:** El programa imprime (línea por línea):
```
10
20
30
```

**Explicación:**
- `len(numeros)` es 3 (la lista tiene 3 elementos)
- El lazo recorre los índices 0, 1, 2
- En cada iteración imprime el elemento en esa posición
- Cuando `i = 3`, la condición `3 < 3` es `False`, termina
