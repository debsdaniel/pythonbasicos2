from utilidades_ventas import (
    calcular_subtotal,
    calcular_descuento,
    calcular_total
)

#import utilidades_ventas as ventas
#from utilidades_ventas import *

precio = float(input("Precio del Producto: "))
cantidad = int(input("Cantidad: "))
porcentaje = float(input("Descuento (%): "))

##Calcular Subtotal
subtotal = calcular_subtotal(precio, cantidad)

# ramdom.py
# math.py
# json.py



if subtotal is None:
    print("Datos incorrectos")
else:
    # Calcular Descuento
    descuento = calcular_descuento(subtotal, porcentaje)

    if descuento is None:
        print("Porcentaje de Descuento INCORRECTO")
    else:

        #Calcular el Total

        total = calcular_total(subtotal, descuento)

        print("\n===== FACTURA =====")
        print(f"Subtotal: C$ {subtotal:.2f}")
        print(f"Descuento: C$ {descuento:.2f}")
        print(f"Total: C$ {total:.2f}")