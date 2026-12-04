**Diagrama de flujo:**

```{dibu}
:caption: Diagrama de flujo
type: flowchart
steps:
  - {io: "LEER precio"}
  - "descuento = precio * 0.10"
  - "precioFinal = precio - descuento"
  - {io: "MOSTRAR precioFinal"}
```

**Caso de prueba:** precio = 250

**Tareas:**
1. Crear tabla: Paso | Línea | precio | descuento | precioFinal | Salida
2. Ejecutar paso a paso
3. ¿El precio final es 225? (250 - 25 = 225)
