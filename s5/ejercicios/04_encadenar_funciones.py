def mostrar_separador(titulo):
    print(f"=============={titulo}===================")


def calcular_subtotal(precio, cantidad):
    return precio * cantidad


def calcular_descuento(subtotal, porcentaje):
    descuento = subtotal * porcentaje / 100
    return descuento


def calcular_total(subtotal, descuento):
    return subtotal - descuento


subtotal = calcular_subtotal(200, 3) 
descuento = calcular_descuento(subtotal, 10)
total = calcular_total(subtotal, descuento)

print("Subtotal", subtotal)
print("Descuento", descuento)
print("Total A Pagar", total)



def calcular_datos_venta(precio, cantidad):
    subtotal = calcular_subtotal(precio, cantidad) 
    descuento = calcular_descuento(subtotal, 10)
    total = calcular_total(subtotal, descuento)

    return subtotal, descuento, total


st, ds, t = calcular_datos_venta(200, 3)
print("Subtotal", st)
print("Descuento", ds)
print("Total A Pagar", t)

print(calcular_datos_venta(200, 3))

salida = calcular_datos_venta(200, 3)
print(salida)
print(salida[0])


mostrar_separador("FUNCION TERMINAR ANTES")
def calcular_descuento_validado(monto):

    if monto <= 0:
        return 0

    if monto >= 1000:
        return monto * 0.15

    return monto * 0.05

print(calcular_descuento_validado(1500))
print(calcular_descuento_validado(500))
print(calcular_descuento_validado(0))
print(calcular_descuento_validado(-1500))

def mostrar_mensaje():
    print("Operación finalizada")

resultado = mostrar_mensaje()
print(resultado)
