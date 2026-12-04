n = int(input("Cantidad de números: "))
suma_pares = 0
suma_impares = 0
for i in range(n):
    num = int(input("Número: "))
    if num % 2 == 0:
        suma_pares = suma_pares + num
    else:
        suma_impares = suma_impares + num
print("Suma de pares:", suma_pares)
print("Suma de impares:", suma_impares)
