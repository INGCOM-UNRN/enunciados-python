n = int(input("Ingrese la cantidad de términos: "))

anterior = 0
actual = 1
i = 0
while i < n:
    print(anterior)
    siguiente = anterior + actual
    anterior = actual
    actual = siguiente
    i = i + 1
