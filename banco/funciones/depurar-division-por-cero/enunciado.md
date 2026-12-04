El código causa un `ZeroDivisionError`. Modifica la función para manejar este caso.

```python
def calcular_promedio(suma, cantidad):
    return suma / cantidad

total = 100
cant = 0
promedio = calcular_promedio(total, cant)
print(f"Promedio: {promedio}")
```

El código inicial trae el error. Corrélo, leé el mensaje de error y usá el depurador (paso a paso y el inspector de variables) para encontrarlo antes de corregirlo.
