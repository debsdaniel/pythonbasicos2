def agregar_producto(nombre, productos=[]):
    productos.append(nombre)
    return productos

print(agregar_producto("Arroz"))
print(agregar_producto("Frijoles"))
print(agregar_producto("Queso"))

print("*************************")

def agregar_producto_validado(nombre, productos=None):
    if productos is None:
        productos = []

    productos.append(nombre)
    return productos

print(agregar_producto_validado("Arroz"))
print(agregar_producto_validado("Frijoles"))
print(agregar_producto_validado("Queso"))

def agregar_producto_lista(nombre, productos):
    productos.append(nombre)
    return productos

lista = []
print(agregar_producto_lista("Arroz", lista))
print(agregar_producto_lista("Frijoles", lista))

