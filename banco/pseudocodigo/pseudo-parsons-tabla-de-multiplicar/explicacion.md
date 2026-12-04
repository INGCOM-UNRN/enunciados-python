```
INICIO TablaMultiplicar
LEER numero
i ⟸ 1
MIENTRAS i <= 10 HACER
    resultado ⟸ numero * i
    MOSTRAR numero, "x", i, "=", resultado
    i ⟸ i + 1
FIN_MIENTRAS
FIN
```

**Explicación:**
- Leer el número del cual queremos la tabla
- i va de 1 a 10
- En cada vuelta: calcular resultado, mostrarlo, incrementar i
- Ejemplo: si numero=7, muestra 7x1=7, 7x2=14, ..., 7x10=70
