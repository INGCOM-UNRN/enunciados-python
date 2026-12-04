n = int(input("Cantidad de números: "))
mayor = -999999
for i in range(n):
    num = int(input("Número: "))
    if num > mayor:
        mayor = num
print("El mayor es:", mayor)
