El código no elimina todos los pares. ¿Por qué?

```python
numeros = [1, 2, 3, 4, 5]

for num in numeros:
    if num % 2 == 0:
        numeros.remove(num)

print(f"Números impares: {numeros}")
```

El código inicial trae el error. Correlo, leé el mensaje de error y usá el depurador (paso a paso y el inspector de variables) para encontrarlo antes de corregirlo.
