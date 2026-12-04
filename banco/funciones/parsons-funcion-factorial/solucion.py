def factorial(n):
    resultado = 1
    for i in range(1, n + 1):
        resultado = resultado * i
    return resultado

n = int(input("Número: "))
if n < 0:
    print("Error: no existe factorial de negativos")
else:
    print("El factorial es:", factorial(n))
