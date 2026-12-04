datos = [23, 45, 12, 67, 34]
maximo = datos[0]
for i in range(1, len(datos)):
    if datos[i] > maximo:
        maximo = datos[i]
print("Máximo:", maximo)
