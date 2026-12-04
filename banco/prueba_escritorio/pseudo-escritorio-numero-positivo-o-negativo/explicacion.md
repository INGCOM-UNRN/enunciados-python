**Caso 1: numero = 15**

| Paso | numero | numero > 0? | Salida |
|:-----|:-------|:------------|:-------|
| 1 | 15 | - | - |
| 2 | 15 | Sí | - |
| 3 | 15 | Sí | "Positivo" |

**Caso 2: numero = -7**

| Paso | numero | numero > 0? | Salida |
|:-----|:-------|:------------|:-------|
| 1 | -7 | - | - |
| 2 | -7 | No | - |
| 3 | -7 | No | "Negativo" |

**Problema identificado:** ⚠️ ¿Qué pasa si numero = 0?
- El algoritmo diría "Negativo", pero 0 no es negativo
- **Solución:** Agregar un caso especial para el cero
