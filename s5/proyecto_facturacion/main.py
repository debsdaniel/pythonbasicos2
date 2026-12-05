from ventas import (
    calcular_subtotal,
    calcular_descuento,
    calcular_impuesto,
    calcular_total
)

from clientes import (
    mostrar_cliente,
    obtener_nombre_cliente
)


def solicitar_datos_producto(numero):
    """
    Solicita el precio y la cantidad de un producto.

    Returns:
        Tupla con precio y cantidad.
    """

    print(f"\nPRODUCTO {numero}")

    precio = float(input("Precio: "))

    cantidad = int(input("Cantidad: "))

    return precio, cantidad


def main():
    """
    Controla el proceso de facturación de la tienda.
    """

    print("===== SISTEMA DE FACTURACIÓN =====")

    nombre_ingresado = input("Nombre del cliente: ")

    identificacion = input("Identificación: ")

    nombre = obtener_nombre_cliente(nombre_ingresado)

    mostrar_cliente(
        nombre=nombre,
        identificacion=identificacion
    )

    subtotal_general = 0.0

    # REGISTRAR TRES PRODUCTOS

    for numero in range(1, 4):

        precio, cantidad = solicitar_datos_producto(numero)

        subtotal = calcular_subtotal(
            precio=precio,
            cantidad=cantidad
        )

        if subtotal is None:

            print("Los datos del producto son inválidos.")

            return

        subtotal_general += subtotal


    # SOLICITAR DESCUENTO E IMPUESTO

    porcentaje_descuento = float(
        input("\nDescuento (%): ")
    )

    porcentaje_impuesto = float(
        input("Impuesto (%): ")
    )


    # CALCULAR DESCUENTO

    descuento = calcular_descuento(
        subtotal=subtotal_general,
        porcentaje=porcentaje_descuento
    )

    if descuento is None:

        print("Porcentaje de descuento inválido.")

        return


    # CALCULAR IMPUESTO

    impuesto = calcular_impuesto(
        subtotal=subtotal_general - descuento,
        porcentaje=porcentaje_impuesto
    )

    if impuesto is None:

        print("Porcentaje de impuesto inválido.")

        return


    # CALCULAR TOTAL

    total = calcular_total(
        subtotal=subtotal_general,
        descuento=descuento,
        impuesto=impuesto
    )

    if total is None:

        print("No fue posible calcular la factura.")

        return


    # MOSTRAR FACTURA

    print("\n========== FACTURA ==========")

    print(f"Cliente: {nombre}")

    print(f"Identificación: {identificacion}")

    print(f"\nSubtotal: C$ {subtotal_general:.2f}")

    print(f"Descuento: C$ {descuento:.2f}")

    print(f"Impuesto: C$ {impuesto:.2f}")

    print(f"\nTOTAL: C$ {total:.2f}")


if __name__ == "__main__":

    main()

    