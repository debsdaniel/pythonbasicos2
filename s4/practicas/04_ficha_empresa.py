cliente = {
    "codigo": "C001",
    "nombre": "Carlos Ruiz",
    "telefono": "88887777",
    "ciudad": "Managua",
    "estado": "Pendiente"
}

#Mostar el nombre
print("Cliente:", cliente["nombre"])

#Consultar Correo de Forma Segura
correo = cliente.get("correo","No Registrado")

print("Correo: ", correo)

#Actualizar Varios Campos
cliente.update({
    "telefono": "1213213213",
    "ciudad": "León",
    "estado": "Activo",
    "correo": "carlos@empresa.com"
})

print(cliente)

####Reto extra
puntos_actuales = cliente.get("puntos",0)
cliente["puntos"] = puntos_actuales + 50

print("******** Ficha de Cliente ******")

for c, v in cliente.items():
    print(f"{c}: {v}")

