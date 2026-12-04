numero = int(input("Número: "))
contador = 0
while numero > 0:
    numero = numero // 10
    contador = contador + 1
print("Tiene", contador, "dígitos")
