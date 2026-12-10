El código solo suma el primer número. ¿Por qué?

```python
def sumar_lista(numeros):
    total = 0
    for num in numeros:
        total += num
        return total  # ¿Está bien ubicado?

resultado = sumar_lista([1, 2, 3, 4, 5])
print(f"Suma: {resultado}")
```

El código inicial trae el error. Correlo, leé el mensaje de error y usá el depurador (paso a paso y el inspector de variables) para encontrarlo antes de corregirlo.
