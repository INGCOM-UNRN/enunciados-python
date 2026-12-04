**Tabla completa:**

| Línea | nota | mensaje | Condición | Salida |
|-------|------|---------|-----------|--------|
| 1     | 75   | -       | -         | -      |
| 2     | 75   | -       | `75 >= 90` → `False` | - |
| 4     | 75   | -       | `75 >= 70` → `True` | - |
| 5     | 75   | "Aprobado" | -      | -      |
| 8     | 75   | "Aprobado" | -      | `Aprobado` |

**Respuesta:** El programa imprime `Aprobado`

**Explicación:**
- Primera condición: `75 >= 90` es `False`, se evalúa el `elif`
- Segunda condición: `75 >= 70` es `True`, se ejecuta ese bloque
- Se asigna `mensaje = "Aprobado"` y se salta el `else`
