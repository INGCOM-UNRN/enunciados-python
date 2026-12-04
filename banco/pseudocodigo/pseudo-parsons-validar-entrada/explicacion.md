```
INICIO ValidarEntrada
MOSTRAR "Ingrese un número (1-10):"
LEER numero
MIENTRAS numero < 1 O numero > 10 HACER
    MOSTRAR "Error. Ingrese entre 1 y 10:"
    LEER numero
FIN_MIENTRAS
MOSTRAR "Número válido:", numero
FIN
```

**Explicación:**
- Leer una vez antes del lazo
- Si no está en el rango [1,10], entrar al lazo
- Dentro del lazo: mostrar error y leer de nuevo
- Salir del lazo cuando el número sea válido
- Este patrón se llama "validación con re-lectura"
