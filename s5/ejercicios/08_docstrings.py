def calcular_subtotal(precio, cantidad):
    """
    Calcula el subtotal de una compra.

    Args:
        precio: Precio unitario del producto
        cantidad: Número de unidades compradas

    Returns:
        El subtotal de la compra
    """

    return precio * cantidad

help(calcular_subtotal)

print("**********************")

print(calcular_subtotal.__doc__)


#************************
#**** BUENAS PRÁCTICAS
# 1. Utilizar Nombres Descriptivos
def calcular_descuento():
    pass

def cd():
    pass


### 2. Una función debe tener una responsabilidad clar
def calcular_subtotal(precio, cantidad):
    return precio * cantidad

# Evitar crear una función que haga más de una tarea o responsabilidad
# Por ejemplo, que calcule el subtotal, solitar datos, modificar inventario
# impria la factura y gestion el menú

# 3. Evitar la repetención de código
# 4. Utilizar parámentros para recibir información
# 5. Utilizar return para devolver resultados
# 6. Documentar las funciones

## Ejemplo:

def calcular_descuento(subtotal, porcentaje=0):
    """
    Calcula el descuento aplicado a una compra.

    Args:
        subtotal: Importe de la compra.
        porcentaje: Porcentaje de descuento. Por defecto es 0.

    Returns:
        El importe correspondiente al descuento.
        Devuelve None si los datos son inválidos.
    """

    if subtotal < 0 or porcentaje < 0 or porcentaje > 100:

        return None

    descuento = subtotal * porcentaje / 100

    return descuento
