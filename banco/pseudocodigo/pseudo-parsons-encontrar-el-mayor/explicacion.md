```
INICIO EncontrarMayor
LEER n
mayor ⟸ -999999
i ⟸ 1
MIENTRAS i <= n HACER
    LEER numero
    SI numero > mayor ENTONCES
        mayor ⟸ numero
    FIN_SI
    i ⟸ i + 1
FIN_MIENTRAS
MOSTRAR "El mayor es:", mayor
FIN
```

**Explicación:**
- Inicializar mayor con un valor muy pequeño (para que el primer número lo supere)
- Leer n números
- Para cada número: si es mayor que el actual "mayor", actualizarlo
- Al final, mayor contiene el valor más grande
- Este es el algoritmo clásico de "búsqueda del máximo"
