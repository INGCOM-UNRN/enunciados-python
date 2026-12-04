```python
estudiante = {
    "nombre": "María",
    "edad": 20,
    "carrera": "Ingeniería"
}

print(f"Nombre: {estudiante['nombre']}")

# Opción 1: Verificar si existe
if 'promedio' in estudiante:
    print(f"Promedio: {estudiante['promedio']}")
else:
    print("Promedio: No disponible")

# Opción 2: Usar .get() con valor por defecto
print(f"Promedio: {estudiante.get('promedio', 'No disponible')}")
```

**Explicación:** Verificá que la clave existe antes de accederla.
