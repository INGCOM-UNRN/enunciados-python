```python
def es_par(numero):
    if numero % 2 == 0:  # ✓ Cambiar 1 por 0
        return True
    else:
        return False

# O más simple:
def es_par(numero):
    return numero % 2 == 0  # ✓ Retornar directamente

print(f"¿4 es par? {es_par(4)}")
print(f"¿7 es par? {es_par(7)}")
```

**Explicación:** Un número es par cuando `numero % 2 == 0`, no cuando es 1.
