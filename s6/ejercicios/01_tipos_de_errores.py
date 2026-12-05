### Tipos de Errores en Python
### A. Identificar errores y leer el TRACEBACK
# 1. Error de Sintaxis

edad = 30

if edad >= 18:
    print("Mayor de Edad")

print("Hola")


# 2. Errores durante la ejecución (Excepciones)

numerador = 100
demonimador = 1
resultado = numerador / demonimador
print(resultado)

edad = int(input("Digite Valor: "))
print(edad)


# 3. Errores de lógica
precio = 100
cantidad = 3
subtotal = precio + cantidad
print(subtotal)

print("***************************")


def calcular_total(precio, cantidad):
    return precio * cantidad


def generar_factura():
    precio = 100
    cantidad = int("3")
    total = calcular_total(precio, cantidad)
    print(total)
    return total


total = 0
total = generar_factura()

print(total)


productos = [
    "Arroz",
    "Frijoles",
    "Leche"
]

#print(productos[5])

edad = 25

mensaje = "Edad: " + edad

print(mensaje)