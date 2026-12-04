Pedir un número y contar cuántos dígitos tiene.

**Líneas desordenadas:**

```python
while numero > 0:
numero = int(input("Número: "))
print("Tiene", contador, "dígitos")
    numero = numero // 10
contador = 0
    contador = contador + 1
```

En hijitus, las líneas llegan como borradores: en la vista de bloques son bloques sueltos que se arrastran a su lugar, y `if`, `while`, `for` y `def` vienen con el cuerpo vacío (`...`) para llenarlo. En el texto, sacá el `# [borrador] ` de cada línea, ordenalas e indentalas.
