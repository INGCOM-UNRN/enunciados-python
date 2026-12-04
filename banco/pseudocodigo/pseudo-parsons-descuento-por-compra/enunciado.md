**Enunciado:** Si la compra es mayor a $1000, aplicar 10% de descuento. Mostrar el total final.

**Líneas desordenadas:**

```
LEER monto
    descuento ⟸ monto * 0.10
FIN_SI
SI monto > 1000 ENTONCES
INICIO DescuentoCompra
    total ⟸ monto - descuento
MOSTRAR "Total a pagar:", total
FIN
SINO
    total ⟸ monto
```
