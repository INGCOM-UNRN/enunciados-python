Seguí la ejecución del programa con una tabla de escritorio (una columna por variable y otra para la salida) y determiná qué imprime.

```python
numeros = [5, 8, 3, 12, 7, 6]
suma = 0
for i in range(0, len(numeros), 2):
    suma = suma + numeros[i]
print("Suma:", suma)
```

Hacé la prueba de escritorio en papel. Después, en hijitus, recorré el programa con el depurador (paso a paso) y compará cada fila de tu tabla con el inspector de variables.
