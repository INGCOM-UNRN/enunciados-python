```
INICIO DescuentoCompra
LEER monto
SI monto > 1000 ENTONCES
    descuento ⟸ monto * 0.10
    total ⟸ monto - descuento
SINO
    total ⟸ monto
FIN_SI
MOSTRAR "Total a pagar:", total
FIN
```

**Explicación:**
- Si monto > 1000: calcular descuento y restar
- Si no: el total es el monto sin cambios
- En ambos casos, al final tenemos la variable total
- Mostramos total después del FIN_SI
