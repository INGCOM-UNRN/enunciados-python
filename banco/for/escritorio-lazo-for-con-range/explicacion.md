**Tabla completa:**

| Iteración | n | total | Salida |
|-----------|---|-------|--------|
| Inicial   | - | 0     | -      |
| 1         | 2 | 2     | `2`    |
| 2         | 4 | 6     | `4`    |
| 3         | 6 | 12    | `6`    |
| Final     | - | 12    | `Total: 12` |

**Respuesta:** El programa imprime:
```
2
4
6
Total: 12
```

**Explicación:**
- `range(2, 7, 2)` genera los valores: 2, 4, 6
  - Comienza en 2
  - Termina antes de 7
  - Incrementa de 2 en 2
- En cada iteración se imprime `n` y se suma a `total`
- Al final: `total = 2 + 4 + 6 = 12`
