numero = int(input("Número (1-10): "))
while numero < 1 or numero > 10:
    numero = int(input("Error. Número (1-10): "))
print("Número válido:", numero)
