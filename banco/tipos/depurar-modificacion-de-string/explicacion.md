```python
texto = "hola mundo"
# Los strings son inmutables, creá uno nuevo
texto = "H" + texto[1:]  # ✓ Crear nuevo string
print(texto)

# O usar métodos de string
texto = "hola mundo"
texto = texto.capitalize()  # "Hola mundo"
print(texto)
```

**Explicación:** Los strings son inmutables. Creá un nuevo string en vez de modificarlo.
