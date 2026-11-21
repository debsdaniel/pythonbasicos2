# dict = {key: value,...}

cliente = {
    "nombre": "Ana",
    "edad": 25,
    "telefono": "12345678",
    "ciudad": "Managua"
}

print(cliente)
print(cliente["nombre"])
print(cliente["edad"])

### Agregar nuevas claves
cliente["correo"] = "ana@gmail.com"
print(cliente)
cliente["nombre"] = "Daniel"
print(cliente)

#####Consultar llave que pueda que no exista
#print(cliente["cedula"])

print("Cédula:", cliente.get("cedula"))
print("Cédula:", cliente.get("cedula", "No Registrada"))

if "cedula" in cliente:
    print("Cédula: ", cliente["cedula"])
else:
    print("Cliente no tiene registrada la cédula")


if "correo" in cliente:
    print("EMail: ", cliente["correo"])
else:
    print("Cliente no tiene registrado una dirección de email")


#### Consultar las llaves keys()
print(cliente.keys())

#### Consultar los valores
print(cliente.values())

### Recorrer diccionario con items

for clave, valor in cliente.items():
    print(f"{clave}: {valor}")


# Actualiar varios campos con Update
cliente.update({
    "telefono": "09876543",
    "correo": "daniel@gmail.com"
})

print(cliente)

# Agregar varios campos con Update
cliente.update({
    "cedula": "41-562536-0007U",
    "estado": "activo"
})


print(cliente)

# Actualización segura utilizando get()
cliente = {
    "nombre": "Ana",
    "edad": 25
}


cedula = cliente.get("cedula","n/a")
puntos_actuales = cliente.get("puntos", 0)
cliente["puntos"] = puntos_actuales + 10
print(cliente)

puntos_actuales = cliente.get("puntos", 0)
cliente["puntos"] = puntos_actuales + 10
#print(cedula)
print(cliente)


p = cliente.get("púntos","n/a")
print(p)
#p1 = cliente["púntos"]   ###Dará error
#print(p1)

### Eliminar una clave con pop()
cliente = {
    "nombre": "Ana",
    "edad": 25,
    "ciudad": "Managua"
}

ciudad_eliminada = cliente.pop("ciudad", None)
print(cliente)
print("Llave Eliminada: ", ciudad_eliminada)

ciudad_eliminada = cliente.pop("ciudad", None)
print("Llave Eliminada: ", ciudad_eliminada)