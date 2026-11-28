def calcular_precio_final(precio, descuento=0):
    return precio - (precio * descuento) / 100

print(calcular_precio_final(500))
print(calcular_precio_final(500, 10))
print(calcular_precio_final(500,    20))

print("*********************************")

def registrar_pedido(
        producto,
        cantidad=1,
        estado="Pendiente"
):
    print("Producto:", producto)
    print("Cantidad:", cantidad)
    print("Estado:", estado)
    print("_____________________")


registrar_pedido("Teclado")
registrar_pedido("Mouse", cantidad=3)
registrar_pedido(
    "Monitor",
    estado="Despachado",
    cantidad=2
    )


print("**************************")

def generar_factura(
        subtotal,
        impuesto=0,
        descuento=0
):
    resultado = subtotal
    resultado += subtotal * impuesto / 100
    resultado -= subtotal * descuento / 100

    return resultado

print(generar_factura(1000)) 
print(generar_factura(1000, impuesto=10))
print(generar_factura(1000, descuento=15))
print(
    generar_factura(
        1000,
        impuesto=10,
        descuento=15
        )
    )
