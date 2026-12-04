*Nivel 2 de ayuda: el pseudocódigo está completo. Traducí cada línea a Python.*

Pedir la edad y verificar si es mayor de edad (18 años o más).

**Pseudocódigo (completo):**

```text
INICIO VerificarMayoriaEdad
    MOSTRAR "Ingrese su edad:"
    LEER edad

    SI edad >= 18 ENTONCES
        MOSTRAR "Sos mayor de edad"
    SINO
        MOSTRAR "Sos menor de edad"
    FIN_SI
FIN
```

**Casos de prueba:**

- edad = 20 → "Sos mayor de edad"
- edad = 15 → "Sos menor de edad"
- edad = 18 → "Sos mayor de edad" (caso borde)
