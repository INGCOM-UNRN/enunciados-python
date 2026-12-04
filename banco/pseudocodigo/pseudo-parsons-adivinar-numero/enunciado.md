**Enunciado:** El programa tiene un número secreto (42). El usuario intenta adivinarlo. 
El programa da pistas ("mayor" o "menor") hasta que acierte.

**Líneas desordenadas:**

```
MOSTRAR "Intenta adivinar:"
INICIO AdivinaNumero
    SINO SI intento < numeroSecreto ENTONCES
FIN_MIENTRAS
    FIN_SI
        MOSTRAR "¡Correcto! Ganaste"
        MOSTRAR "El número es mayor"
LEER intento
    SI intento == numeroSecreto ENTONCES
FIN
MIENTRAS intento != numeroSecreto HACER
    SINO
numeroSecreto ⟸ 42
        MOSTRAR "El número es menor"
```
