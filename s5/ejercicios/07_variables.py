#Ámbito = Scope
#Locales o externas (Globales)

### Variables Locales

def calcular_subtotal(precio, cantidad):
    subtotal = precio * cantidad
    return subtotal

resultado = calcular_subtotal(100, 3)
print(resultado)

#print(subtotal) ### Da un NameError
print("*********************************")
tasa_servicio = 10

def calcular_servicio(monto):
    return monto * tasa_servicio / 100

resultado = calcular_servicio(500)
print(resultado)

print("*********************************")

total_ventas = 0
def registrar_venta(monto):
    global total_ventas
    total_ventas += monto


registrar_venta(100)
registrar_venta(200)
registrar_venta(100)
print(total_ventas)

print("*********************************")

def registrar_ventas_2(total_actual, monto):
    nuevo_total = total_actual + monto
    return nuevo_total

total_ventas = 0
total_ventas = registrar_ventas_2(total_ventas, 100)
total_ventas = registrar_ventas_2(total_ventas, 200)
print(total_ventas)

global MONEDA
global TASA_SERVICIO

MONEDA = "C$"
TASA_SERVICIO = 0.10