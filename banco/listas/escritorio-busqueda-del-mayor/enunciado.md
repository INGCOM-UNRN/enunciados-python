Seguí la ejecución y determiná el valor final de `maximo`:

```python
datos = [23, 45, 12, 67, 34]
maximo = datos[0]
for i in range(1, len(datos)):
    if datos[i] > maximo:
        maximo = datos[i]
print("Máximo:", maximo)
```

```{dibu}
:caption: Tabla para completar
type: trace_table
variant: program
title: Tabla para completar
blankValues: true
columns:
- i
- datos[i]
- maximo (antes)
- maximo (después)
stepHeader: Iteración
condition: Condición
rows:
- values:
  - —
  - '23'
  - '23'
  - '23'
  step: Inicial
- values:
  - '1'
  - '45'
  - '23'
  - '45'
  step: '1'
  check: false
- values:
  - '2'
  - '12'
  - '45'
  - '45'
  step: '2'
  check: false
- values:
  - '3'
  - '67'
  - '45'
  - '67'
  step: '3'
  check: false
- values:
  - '4'
  - '34'
  - '67'
  - '67'
  step: '4'
  check: false
- values:
  - —
  - —
  - '67'
  - '67'
  step: Final
  output: 'Máximo: 67'
```

**¿Qué imprime el programa?**

Hacé la prueba de escritorio en papel. Después, en hijitus, recorré el programa con el depurador (paso a paso) y compará cada fila de tu tabla con el inspector de variables.
