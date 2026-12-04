**Diagrama de flujo:**

```{dibu}
:caption: Diagrama de flujo
type: flowchart
steps:
  - "i = 1"
  - while: "i <= 5"
    do:
      - "resultado = 5 * i"
      - {io: "MOSTRAR resultado"}
      - "i = i + 1"
```

**Caso de prueba:** Ejecutar el lazo completo

**Tareas:**
1. Tabla: Iteración | i | i <= 5? | resultado | Salida
2. Ejecutar hasta que el lazo termine
3. ¿Cuántas veces se ejecuta el lazo?
4. ¿Los resultados son: 5, 10, 15, 20, 25?
