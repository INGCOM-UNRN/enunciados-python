def contar_vocales(texto):
    vocales = "aeiou"
    contador = 0
    for letra in texto:
        if letra in vocales:
            contador += 1
    return contador

frase = "Hola Mundo"
print(f"Vocales: {contar_vocales(frase)}")
