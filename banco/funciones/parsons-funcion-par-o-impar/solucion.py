def es_par(numero):
    if numero % 2 == 0:
        return True
    else:
        return False

numero = int(input("Número: "))
if es_par(numero):
    print("Es par")
else:
    print("Es impar")
