`UnboundLocalError`. ¿Qué está pasando?

```python
def incrementar():
    contador = contador + 1
    return contador

contador = 0
print(incrementar())
```

El código inicial trae el error. Correlo, leé el mensaje de error y usá el depurador (paso a paso y el inspector de variables) para encontrarlo antes de corregirlo.
