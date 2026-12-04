Seguí la ejecución del programa con una tabla de escritorio (una columna por variable y otra para la salida) y determiná qué imprime.

```python
valores = [5, -3, 8, -1, 0, 4]
for i in range(len(valores)):
    if valores[i] < 0:
        valores[i] = 0
print(valores)
```

Hacé la prueba de escritorio en papel. Después, en hijitus, recorré el programa con el depurador (paso a paso) y compará cada fila de tu tabla con el inspector de variables.
