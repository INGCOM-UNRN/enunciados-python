Seguí la ejecución con `nota = 75`:

```python
nota = 75
if nota >= 90:
    mensaje = "Excelente"
elif nota >= 70:
    mensaje = "Aprobado"
else:
    mensaje = "Insuficiente"
print(mensaje)
```

```{dibu}
:caption: Tabla para completar
type: trace_table
variant: program
title: Tabla para completar
blankValues: true
columns:
- nota
- mensaje
stepHeader: Línea
condition: Condición
rows:
- values:
  - '75'
  - —
  step: '1'
- values:
  - '75'
  - —
  step: '2'
  check: false
- values:
  - '75'
  - —
  step: '4'
  check: false
- values:
  - '75'
  - '"Aprobado"'
  step: '5'
- values:
  - '75'
  - '"Aprobado"'
  step: '8'
  output: Aprobado
```

**¿Qué imprime el programa?**

Hacé la prueba de escritorio en papel. Después, en hijitus, recorré el programa con el depurador (paso a paso) y compará cada fila de tu tabla con el inspector de variables.
