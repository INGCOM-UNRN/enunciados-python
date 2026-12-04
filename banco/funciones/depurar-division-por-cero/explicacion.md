```python
def calcular_promedio(suma, cantidad):
    if cantidad == 0:
        return 0  # O podríamos retornar None o lanzar una excepción
    return suma / cantidad

total = 100
cant = 0
promedio = calcular_promedio(total, cant)
print(f"Promedio: {promedio}")
```

**Explicación:** Siempre validá divisiones por cero antes de ejecutarlas.
