*Nivel 1 de ayuda: el diagrama de flujo está completo. Traducí cada caja a una línea de Python.*

Pedir el precio de un producto y calcular el precio final agregando el 21 % de IVA.

```{dibu}
:caption: Diagrama de flujo (completo)
type: flowchart
steps:
  - {io: "LEER precio"}
  - "iva = precio * 0.21"
  - "precio_final = precio + iva"
  - {io: "MOSTRAR precio_final"}
```

**Casos de prueba:**

- precio = 100 → precio final = 121.0
- precio = 50 → precio final = 60.5
