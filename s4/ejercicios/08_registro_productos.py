productos = [
    {
        "codigo": "P001",
        "nombre": "Cuaderno",
        "categoria": "Papeleria",
        "precio": 45.0,
        "existencias": 12
    },
    {
        "codigo": "P002",
        "nombre": "Lapiz",
        "categoria": "Papeleria",
        "precio": 8.0,
        "existencias": 0
    },
    {
        "codigo": "P003",
        "nombre": "Carpeta",
        "categoria": "Papeleria",
        "precio": 32.5,
        "existencias": 5
    }
]

print(productos)
print(len(productos))
print("--------------------")
for producto in productos:
    print(f"Código: {producto["codigo"]}")
    print(f"Nombre: {producto["nombre"]}")
    print(f"Precio: {producto["precio"]}")
    print("--------------------")


print("**********BUSCAR UN PRODUCTO *****************")
busqueda = "Lapiz"
encontrado = None

for producto in productos:
    if producto["nombre"].lower() == busqueda.lower():
        encontrado = producto
        break

if encontrado is not None:
    print(f"Producto Encontrado: {encontrado}")
else:
    print("Producto no encontrado")

print("**********FILTAR PRODUCTOS *****************")

print("PRODUCTOS DISPONIBLES")
for producto in productos:
    if producto["existencias"] > 0:
        print("- " , producto["nombre"], producto["precio"], producto["existencias"] )


print("**********CALCULAR VALOR DE PRODUCTOS *****************")

for producto in productos:
    valor = producto["precio"] * producto["existencias"]
    print(f"Producto: {producto["nombre"]}")
    print(f"Valor: C$ {valor:.2f}")


print("**********AGREGAR PRODUCTOS *****************")

producto_nuevo = {
        "codigo": "P004",
        "nombre": "Folder",
        "categoria": "Papeleria",
        "precio": 5.50,
        "existencias": 10
    }

productos.append(producto_nuevo)

print(productos)