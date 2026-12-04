```python
edad = int(input("¿Cuántos años tenés? "))  # ✓ Convertir a int

if edad >= 18:
    print("Podés votar")
else:
    print("No podés votar todavía")
```

**Explicación:** `input()` devuelve un string. Usá `int()` para convertirlo a número.
