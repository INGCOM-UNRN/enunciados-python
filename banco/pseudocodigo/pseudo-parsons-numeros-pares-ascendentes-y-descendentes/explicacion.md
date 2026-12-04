```
INICIO ParesAscDesc
LEER n
# Ascendente
i ⟸ 2
MIENTRAS i <= n HACER
    MOSTRAR i
    i ⟸ i + 2
FIN_MIENTRAS
# Descendente
SI n % 2 == 0 ENTONCES
    i ⟸ n
SINO
    i ⟸ n - 1
FIN_SI
MIENTRAS i >= 2 HACER
    MOSTRAR i
    i ⟸ i - 2
FIN_MIENTRAS
FIN
```
