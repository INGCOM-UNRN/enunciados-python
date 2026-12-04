```python
def sumar_lista(numeros):
    total = 0
    for num in numeros:
        total += num
    return total  # ✓ Fuera del bucle

resultado = sumar_lista([1, 2, 3, 4, 5])
print(f"Suma: {resultado}")
```

**Explicación:** El `return` debe estar fuera del bucle para que sume todos los números.
