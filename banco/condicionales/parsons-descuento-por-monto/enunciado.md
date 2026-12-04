Si la compra es mayor a 1000, aplicar 10% de descuento. Mostrar el total final.

**Líneas desordenadas:**

```python
monto = int(input("Monto de compra: "))
    total = monto - descuento
if monto > 1000:
print("Total a pagar:", total)
else:
    descuento = monto * 0.10
    total = monto
```

En hijitus, las líneas llegan como borradores: en la vista de bloques son bloques sueltos que se arrastran a su lugar, y `if`, `while`, `for` y `def` vienen con el cuerpo vacío (`...`) para llenarlo. En el texto, sacá el `# [borrador] ` de cada línea, ordenalas e indentalas.
