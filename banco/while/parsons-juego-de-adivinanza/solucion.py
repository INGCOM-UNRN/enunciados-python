secreto = 42
print("Adivina el número (1-100)")
intento = int(input("Tu intento: "))
while intento != secreto:
    if intento < secreto:
        print("Es mayor")
    else:
        print("Es menor")
    intento = int(input("Otro intento: "))
print("¡Correcto!")
