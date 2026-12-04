n = int(input("Ingrese un número: "))

if n < 0:
    print("Error: no existe factorial de números negativos")
elif n == 0:
    print("El factorial es: 1")
else:
    factorial = 1
    i = 1
    while i <= n:
        factorial = factorial * i
        i = i + 1
    print("El factorial es:", factorial)
