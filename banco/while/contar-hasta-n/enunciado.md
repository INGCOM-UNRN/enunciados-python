*Nivel 2 de ayuda: el pseudocódigo está completo. Traducí cada línea a Python.*

Pedir un número N y mostrar todos los números del 1 al N, uno por línea.

**Pseudocódigo (completo):**

```text
INICIO ContarHastaN
    MOSTRAR "Ingrese un número:"
    LEER n

    contador = 1
    MIENTRAS contador <= n HACER
        MOSTRAR contador
        contador = contador + 1
    FIN_MIENTRAS
FIN
```

**Casos de prueba:**

- n = 5 → muestra 1, 2, 3, 4, 5
- n = 3 → muestra 1, 2, 3
