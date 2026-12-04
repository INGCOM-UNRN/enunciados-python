```
INICIO CalcularFactorial
LEER n
SI n < 0 ENTONCES
    MOSTRAR "Error: no existe factorial de negativos"
SINO
    factorial ⟸ 1
    i ⟸ 1
    MIENTRAS i <= n HACER
        factorial ⟸ factorial * i
        i ⟸ i + 1
    FIN_MIENTRAS
    MOSTRAR "El factorial es:", factorial
FIN_SI
FIN
```

**Explicación:**
- Primero validar: si n < 0, mostrar error y terminar
- Si n >= 0:
  - factorial empieza en 1 (neutro multiplicativo)
  - i va de 1 a n
  - En cada vuelta: factorial = factorial * i
  - Ejemplo: 5! = 1 × 1 × 2 × 3 × 4 × 5 = 120
- Mostrar el resultado

**Casos especiales:**
- 0! = 1 (el lazo no se ejecuta, factorial queda en 1)
- 1! = 1 (el lazo se ejecuta una vez: 1 × 1 = 1)
