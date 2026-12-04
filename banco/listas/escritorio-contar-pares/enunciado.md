Seguí la ejecución y determiná el valor final de `contador`:

```python
numeros = [7, 12, 5, 8, 3]
contador = 0
for num in numeros:
    if num % 2 == 0:
        contador = contador + 1
print("Pares:", contador)
```

```{dibu}
:caption: Tabla para completar
type: trace_table
variant: program
title: Tabla para completar
blankValues: true
columns:
- num
- num % 2
- contador
stepHeader: Iteración
condition: == 0
rows:
- values:
  - —
  - —
  - '0'
  step: Inicial
- values:
  - '7'
  - '1'
  - '0'
  step: '1'
  check: false
- values:
  - '12'
  - '0'
  - '1'
  step: '2'
  check: true
- values:
  - '5'
  - '1'
  - '1'
  step: '3'
  check: false
- values:
  - '8'
  - '0'
  - '2'
  step: '4'
  check: true
- values:
  - '3'
  - '1'
  - '2'
  step: '5'
  check: false
- values:
  - —
  - —
  - '2'
  step: Final
  output: 'Pares: 2'
```

**¿Qué imprime el programa?**

Hacé la prueba de escritorio en papel. Después, en hijitus, recorré el programa con el depurador (paso a paso) y compará cada fila de tu tabla con el inspector de variables.
