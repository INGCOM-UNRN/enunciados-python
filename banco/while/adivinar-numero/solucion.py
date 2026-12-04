numero_secreto = 42
intentos = 0
adivinado = False

print("Adivina el número entre 1 y 100")

while not adivinado:
    intento = int(input("Tu intento: "))
    intentos = intentos + 1

    if intento == numero_secreto:
        adivinado = True
        print(f"¡Ganaste! Te tomó {intentos} intentos")
    elif intento < numero_secreto:
        print("El número es MAYOR")
    else:
        print("El número es MENOR")
