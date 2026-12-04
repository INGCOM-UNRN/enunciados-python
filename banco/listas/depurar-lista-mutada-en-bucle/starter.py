numeros = [1, 2, 3, 4, 5]

for num in numeros:
    if num % 2 == 0:
        numeros.remove(num)

print(f"Números impares: {numeros}")
