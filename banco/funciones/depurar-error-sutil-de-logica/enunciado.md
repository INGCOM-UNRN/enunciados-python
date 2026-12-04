**¿Cuenta correctamente?** ¿Qué pasa con las mayúsculas?

```python
def contar_vocales(texto):
    vocales = "aeiou"
    contador = 0
    for letra in texto:
        if letra in vocales:
            contador += 1
    return contador

frase = "Hola Mundo"
print(f"Vocales: {contar_vocales(frase)}")
```

El código inicial trae el error. Corrélo, leé el mensaje de error y usá el depurador (paso a paso y el inspector de variables) para encontrarlo antes de corregirlo.
