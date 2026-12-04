Pedir un número entre 1 y 10. Si no es válido, seguir pidiendo hasta que lo sea.

**Líneas desordenadas:**

```python
while numero < 1 or numero > 10:
numero = int(input("Número (1-10): "))
    numero = int(input("Error. Número (1-10): "))
print("Número válido:", numero)
```

En hijitus, las líneas llegan como borradores: en la vista de bloques son bloques sueltos que se arrastran a su lugar, y `if`, `while`, `for` y `def` vienen con el cuerpo vacío (`...`) para llenarlo. En el texto, sacá el `# [borrador] ` de cada línea, ordenalas e indentalas.
