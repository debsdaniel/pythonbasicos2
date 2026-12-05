precio_unitario = 45

print("======== REGISTRO DE PEDIDOS ===========")

try:
    cantidad = int(input("Ingrese la cantidad de Unidades:"))
except ValueError:
    print("Error: Debes Introducir un número entero")
else:
    if cantidad <= 0:
        print("La cantidad debe ser mayor que cero.")
    else:
        total = precio_unitario * cantidad
        print(f"Cantidad: {cantidad}")
        print(f"Precio unitario: C$ {precio_unitario:.2f}")
        print(f"Total del pedido: C$ {total:.2f}")
finally:
    print("Fin del proceso")


print("======== REGISTRO DE PEDIDOS mas corto ===========")

try:
    cantidad = int(input("Ingrese la cantidad de Unidades:"))
except:
    print("Error: Debes Introducir un número entero")
else:
    if cantidad <= 0:
        print("La cantidad debe ser mayor que cero.")
    else:
        total = precio_unitario * cantidad
        print(f"Cantidad: {cantidad}")
        print(f"Precio unitario: C$ {precio_unitario:.2f}")
        print(f"Total del pedido: C$ {total:.2f}")
finally:
    print("Fin del proceso")


print("======== REGISTRO DE PEDIDOS ANUDAR ===========")
resultado = 0
try:
    cnt = int(input("Ingrese la cantidad de Unidades:"))
    resultado = precio_unitario / cnt
except ValueError:
    print("Error: Debes Introducir un número entero")

finally:
    print("Fin del proceso")