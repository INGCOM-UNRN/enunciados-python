def calcular_promedio(numeros)
    total = 0
    for num in numeros
        total = total + num
    promedio = total / len(numeros)
return promedio

notas = ["7", "8", "9", "10"]
resultado = calcular_promedio(notas)
print(f"Promedio: {resultado}")
