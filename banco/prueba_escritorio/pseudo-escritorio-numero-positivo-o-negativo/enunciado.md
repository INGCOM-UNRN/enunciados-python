**Diagrama de flujo:**

```{dibu}
:caption: Diagrama de flujo
type: flowchart
steps:
  - {io: "LEER numero"}
  - if: "numero > 0"
    then: [{io: "MOSTRAR Positivo"}]
    else: [{io: "MOSTRAR Negativo"}]
```

**Casos de prueba:**
- Caso 1: numero = 15
- Caso 2: numero = -7

**Tareas:**
1. Hacer DOS pruebas de escritorio (una por cada caso)
2. Verificar que cada uno tome el camino correcto
3. ¿Qué pasa con el cero? ¿Es un problema del algoritmo?
