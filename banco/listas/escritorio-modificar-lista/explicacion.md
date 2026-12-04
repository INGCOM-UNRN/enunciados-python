**Tabla completa:**

| Iteración | i | valores (estado actual) | valores[i] antes | valores[i] después | Salida |
|-----------|---|-------------------------|------------------|-------------------|--------|
| Inicial   | - | [5, 10, 15]             | -                | -                 | -      |
| 1         | 0 | [5, 10, 15]             | 5                | 10                | -      |
| 1         | 0 | [10, 10, 15]            | -                | -                 | -      |
| 2         | 1 | [10, 10, 15]            | 10               | 20                | -      |
| 2         | 1 | [10, 20, 15]            | -                | -                 | -      |
| 3         | 2 | [10, 20, 15]            | 15               | 30                | -      |
| 3         | 2 | [10, 20, 30]            | -                | -                 | -      |
| Final     | - | [10, 20, 30]            | -                | -                 | `[10, 20, 30]` |

**Respuesta:** El programa imprime `[10, 20, 30]`

**Explicación:**
El lazo recorre cada posición de la lista y duplica su valor:
- Iteración 1 (`i=0`): `valores[0] = 5 * 2 = 10` → lista: `[10, 10, 15]`
- Iteración 2 (`i=1`): `valores[1] = 10 * 2 = 20` → lista: `[10, 20, 15]`
- Iteración 3 (`i=2`): `valores[2] = 15 * 2 = 30` → lista: `[10, 20, 30]`

:::{warning}
Es crucial entender que la lista se modifica **durante** el recorrido. Cada cambio es permanente.
:::
