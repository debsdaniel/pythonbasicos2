def calcular_subtotal(precio, cantidad):
    """
    Calcula el subtotal de una venta

    Args:
        precio: Precio Unitario
        cantidad: Cantidad de Unidades
    
    Returns:
        Subtotal de la venta
    """
    if precio < 0 or cantidad < 0:
        return None

    return precio * cantidad

def calcular_descuento(subtotal, porcentaje=0):
    """
    Calcula el descuento de una venta.

    Args:
        subtotal: Importe de la venta.
        porcentaje: Porcentaje de descuento.

    Returns:
        Importe del descuento o None si es inválido.
    """

    if subtotal < 0 or porcentaje < 0 or porcentaje > 100:

        return None

    return subtotal * porcentaje / 100


def calcular_total(subtotal, descuento):
    """
    Calcula el total después de descontar una cantidad.

    Args:
        subtotal: Importe antes del descuento.
        descuento: Importe que debe descontarse.

    Returns:
        Total de la venta o None si los datos son inválidos.
    """

    if subtotal < 0 or descuento < 0 or descuento > subtotal:

        return None

    return subtotal - descuento