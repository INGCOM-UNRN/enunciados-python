```python
frutas = ["manzana", "banana", "naranja"]

print(f"Primera fruta: {frutas[0]}")
print(f"Segunda fruta: {frutas[1]}")
print(f"Tercera fruta: {frutas[2]}")
# print(f"Cuarta fruta: {frutas[3]}")  # ✗ Eliminado o corregido

# Alternativa segura:
if len(frutas) > 3:
    print(f"Cuarta fruta: {frutas[3]}")
else:
    print("No hay cuarta fruta")
```

**Explicación:** Los índices válidos van de 0 a `len(lista) - 1`.
