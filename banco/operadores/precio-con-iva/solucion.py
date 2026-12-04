# Pedir el precio
precio = float(input("Ingrese el precio del producto: "))

# Calcular IVA y precio final
iva = precio * 0.21
precio_final = precio + iva

# Mostrar el resultado
print("Precio final con IVA:", precio_final)
