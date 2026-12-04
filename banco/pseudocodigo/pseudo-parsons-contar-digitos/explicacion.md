```
INICIO ContarDigitos
LEER numero
contador ⟸ 0
MIENTRAS numero > 0 HACER
    numero ⟸ numero / 10
    contador ⟸ contador + 1
FIN_MIENTRAS
MOSTRAR "Tiene", contador, "dígitos"
FIN
```

**Explicación:**
- Dividir número por 10 elimina el último dígito
- Ejemplo: 12345 / 10 = 1234, 1234 / 10 = 123, ...
- Contar cuántas veces se puede dividir
- Cuando numero llega a 0, terminamos
- Ejemplo: 12345 → 5 dígitos (se divide 5 veces)

**Nota:** Esta solución usa división entera (/) que en pseudocódigo asumimos que descarta decimales.
