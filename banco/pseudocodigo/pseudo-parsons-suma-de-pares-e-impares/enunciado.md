**Enunciado:** Pedir N números y mostrar la suma de los pares y la suma de los impares por separado.

**Líneas desordenadas:**

```
    SI numero % 2 == 0 ENTONCES
sumaPares ⟸ 0
FIN_MIENTRAS
FIN
MIENTRAS i <= n HACER
i ⟸ 1
        sumaImpares ⟸ sumaImpares + numero
    LEER numero
INICIO SumaParesImpares
FIN_SI
MOSTRAR "Suma pares:", sumaPares
LEER n
MOSTRAR "Suma impares:", sumaImpares
        sumaPares ⟸ sumaPares + numero
    SINO
    i ⟸ i + 1
sumaImpares ⟸ 0
```
