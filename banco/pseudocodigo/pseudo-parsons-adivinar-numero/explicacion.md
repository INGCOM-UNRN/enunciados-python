```
INICIO AdivinaNumero
numeroSecreto ⟸ 42
MOSTRAR "Intenta adivinar:"
LEER intento
MIENTRAS intento != numeroSecreto HACER
    SI intento == numeroSecreto ENTONCES
        MOSTRAR "¡Correcto! Ganaste"
    SINO SI intento < numeroSecreto ENTONCES
        MOSTRAR "El número es mayor"
    SINO
        MOSTRAR "El número es menor"
    FIN_SI
    LEER intento
FIN_MIENTRAS
FIN
```

**Explicación:**
- Fijar el número secreto (42)
- Leer el primer intento
- Mientras no acierte (intento != numeroSecreto):
  - Si acertó: felicitar (aunque esto no se ejecuta en este lazo)
  - Si intento < secreto: "es mayor"
  - Si intento > secreto: "es menor"
  - Leer otro intento
- Salir del lazo cuando acierte

**Nota:** La condición del MIENTRAS hace que cuando acierte, salga del lazo directamente.
