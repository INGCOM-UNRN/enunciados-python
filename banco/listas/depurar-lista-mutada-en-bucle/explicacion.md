```python
numeros = [1, 2, 3, 4, 5]

# Opción 1: Crear una nueva lista
impares = [num for num in numeros if num % 2 != 0]

# Opción 2: Iterar sobre una copia
for num in numeros[:]:  # [:] crea una copia
    if num % 2 == 0:
        numeros.remove(num)

print(f"Números impares: {impares}")
```

**Explicación:** No modifiques una lista mientras la iterás. Usá una copia o crea una nueva lista.
