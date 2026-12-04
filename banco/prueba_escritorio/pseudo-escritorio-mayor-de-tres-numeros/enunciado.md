**Diagrama de flujo:**

```{dibu}
:caption: Diagrama de flujo
type: flowchart
steps:
  - {io: "LEER a"}
  - {io: "LEER b"}
  - {io: "LEER c"}
  - if: "a > b"
    then:
      - if: "a > c"
        then: [{io: "MOSTRAR a es mayor"}]
        else: [{io: "MOSTRAR c es mayor"}]
    else:
      - if: "b > c"
        then: [{io: "MOSTRAR b es mayor"}]
        else: [{io: "MOSTRAR c es mayor"}]
```

**Caso de prueba:** a = 12, b = 8, c = 15

**Tareas:**
1. Seguir el diagrama con estos valores
2. ¿Qué decisiones se toman? (¿Sí o No en cada rombo?)
3. ¿El resultado es correcto? (c debería ser el mayor)
