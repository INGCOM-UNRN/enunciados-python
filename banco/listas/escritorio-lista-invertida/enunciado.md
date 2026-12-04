Seguí la ejecución del programa con una tabla de escritorio (una columna por variable y otra para la salida) y determiná qué imprime.

```python
original = [10, 20, 30, 40]
invertida = []
for i in range(len(original) - 1, -1, -1):
    invertida.append(original[i])
print(invertida)
```

Hacé la prueba de escritorio en papel. Después, en hijitus, recorré el programa con el depurador (paso a paso) y compará cada fila de tu tabla con el inspector de variables.
