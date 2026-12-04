```python
# Opción 1: Usar global (no recomendado)
def incrementar():
    global contador
    contador = contador + 1
    return contador

# Opción 2: Pasar como parámetro (mejor práctica)
def incrementar(valor):
    return valor + 1

contador = 0
contador = incrementar(contador)
print(contador)
```

**Explicación:** Para modificar una variable global, usá `global` o mejor aún, pasala como parámetro.
