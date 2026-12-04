```
INICIO SumaParesImpares
LEER n
sumaPares ⟸ 0
sumaImpares ⟸ 0
i ⟸ 1
MIENTRAS i <= n HACER
    LEER numero
    SI numero % 2 == 0 ENTONCES
        sumaPares ⟸ sumaPares + numero
    SINO
        sumaImpares ⟸ sumaImpares + numero
    FIN_SI
    i ⟸ i + 1
FIN_MIENTRAS
MOSTRAR "Suma pares:", sumaPares
MOSTRAR "Suma impares:", sumaImpares
FIN
```

**Explicación:**
- Dos acumuladores: sumaPares y sumaImpares
- Lazo que se repite n veces
- Dentro del lazo: leer cada número
- Verificar si es par (% 2 == 0)
- Si es par, sumarlo a sumaPares
- Si es impar, sumarlo a sumaImpares
- Al final, mostrar ambas sumas
