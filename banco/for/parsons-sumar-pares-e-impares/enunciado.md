Pedir N números y mostrar la suma de los pares y la suma de los impares por separado.

**Líneas desordenadas:**

```python
    if num % 2 == 0:
n = int(input("Cantidad de números: "))
for i in range(n):
        suma_impares = suma_impares + num
    else:
suma_pares = 0
print("Suma de pares:", suma_pares)
suma_impares = 0
        suma_pares = suma_pares + num
print("Suma de impares:", suma_impares)
    num = int(input("Número: "))
```

En hijitus, las líneas llegan como borradores: en la vista de bloques son bloques sueltos que se arrastran a su lugar, y `if`, `while`, `for` y `def` vienen con el cuerpo vacío (`...`) para llenarlo. En el texto, sacá el `# [borrador] ` de cada línea, ordenalas e indentalas.
