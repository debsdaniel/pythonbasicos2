def mostrar_cliente(nombre, identificacion):
    """
    Muestra los datos de identificación del cliente.

    Args:
        nombre: Nombre del cliente.
        identificacion: Identificación del cliente.
    """

    print(f"Cliente: {nombre}")

    print(f"Identificación: {identificacion}")


def obtener_nombre_cliente(nombre="Cliente general"):
    """
    Devuelve el nombre del cliente.

    Si no se proporciona un nombre,
    utiliza el valor predeterminado.
    """

    nombre = nombre.strip()

    if nombre == "":

        return "Cliente general"

    return nombre