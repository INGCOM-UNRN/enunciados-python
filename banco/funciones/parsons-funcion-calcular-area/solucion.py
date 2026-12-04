def calcular_area(base, altura):
    return base * altura

base = int(input("Base: "))
altura = int(input("Altura: "))
resultado = calcular_area(base, altura)
print("El área es:", resultado)
