*Nivel 1 de ayuda: el diagrama de flujo está completo. Traducí cada caja a una línea de Python.*

Pedir un número y decir si es par o impar.

```{dibu}
:caption: Diagrama de flujo (completo)
type: flowchart
steps:
  - {io: "LEER numero"}
  - if: "numero % 2 == 0"
    then: [{io: "MOSTRAR Es par"}]
    else: [{io: "MOSTRAR Es impar"}]
```

**Casos de prueba:**

- numero = 8 → "Es par"
- numero = 13 → "Es impar"
