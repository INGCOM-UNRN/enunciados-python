numero = int(input("Ingrese un número: "))

# Convertir a positivo si es negativo
if numero < 0:
    numero = -numero

# Caso especial: el 0
if numero == 0:
    digitos = 1
else:
    digitos = 0
    while numero > 0:
        numero = numero // 10  # División entera
        digitos = digitos + 1

print("Cantidad de dígitos:", digitos)
