datos = [23, 45, 12, 67, 34]
maximo = datos[0]
for i in range(1, len(datos)):
    if datos[i] > maximo:
        maximo = datos[i]
print("Máximo:", maximo)

# Tabla de traza (completá los valores):
# | Iteración | i   | datos[i] | maximo (antes) | maximo (después) | Salida |
# |-----------|-----|----------|----------------|------------------|--------|
# | Inicial   |     |          |                |                  |        |
# | 1         |     |          |                |                  |        |
# | 2         |     |          |                |                  |        |
# | 3         |     |          |                |                  |        |
# | 4         |     |          |                |                  |        |
# | Final     |     |          |                |                  |        |
