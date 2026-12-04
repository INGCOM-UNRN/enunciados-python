**Enunciado:** Pedir un número y contar cuántos dígitos tiene.

**Líneas desordenadas:**

```
FIN
LEER numero
    contador ⟸ contador + 1
FIN_MIENTRAS
INICIO ContarDigitos
MIENTRAS numero > 0 HACER
MOSTRAR "Tiene", contador, "dígitos"
    numero ⟸ numero / 10
contador ⟸ 0
```
