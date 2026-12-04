def contar_vocales(texto):
    vocales = "aeiouáéíóú"
    contador = 0
    for letra in texto.lower():
        if letra in vocales:
            contador += 1
    return contador


frase = "Hola Mundo"
print(f"Vocales: {contar_vocales(frase)}")
