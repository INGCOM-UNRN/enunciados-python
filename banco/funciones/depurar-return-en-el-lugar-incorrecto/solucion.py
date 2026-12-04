def sumar_lista(numeros):
    total = 0
    for num in numeros:
        total += num
    return total

resultado = sumar_lista([1, 2, 3, 4, 5])
print(f"Suma: {resultado}")
