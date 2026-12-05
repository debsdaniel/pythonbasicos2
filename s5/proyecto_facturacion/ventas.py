def calcular_subtotal(precio, cantidad):
    """
    Calcula el subtotal de un producto.

    Args:
        precio: Precio unitario.
        cantidad: Unidades adquiridas.

    Returns:
        Subtotal o None si los valores son inválidos.
    """

    if precio < 0 or cantidad <= 0:

        return None

    return precio * cantidad


def calcular_descuento(subtotal, porcentaje=0):
    """
    Calcula el importe del descuento.

    Args:
        subtotal: Importe antes del descuento.
        porcentaje: Porcentaje de descuento.

    Returns:
        Importe del descuento o None si es inválido.
    """

    if subtotal < 0 or porcentaje < 0 or porcentaje > 100:

        return None

    return subtotal * porcentaje / 100


def calcular_impuesto(subtotal, porcentaje=0):
    """
    Calcula el importe del impuesto.

    Args:
        subtotal: Base sobre la cual se calcula.
        porcentaje: Porcentaje del impuesto.

    Returns:
        Importe del impuesto o None si es inválido.
    """

    if subtotal < 0 or porcentaje < 0:

        return None

    return subtotal * porcentaje / 100


def calcular_total(subtotal, descuento, impuesto):
    """
    Calcula el total de una factura.

    Args:
        subtotal: Importe original.
        descuento: Importe descontado.
        impuesto: Importe del impuesto.

    Returns:
        Total de la factura o None si los valores son inválidos.
    """

    if subtotal < 0 or descuento < 0 or impuesto < 0:

        return None

    if descuento > subtotal:

        return None

    return subtotal - descuento + impuesto