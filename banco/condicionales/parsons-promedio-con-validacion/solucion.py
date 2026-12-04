nota1 = int(input("Nota 1: "))
nota2 = int(input("Nota 2: "))
nota3 = int(input("Nota 3: "))
promedio = (nota1 + nota2 + nota3) / 3
if promedio >= 6:
    print("Aprobado con promedio:", promedio)
else:
    print("Desaprobado con promedio:", promedio)
