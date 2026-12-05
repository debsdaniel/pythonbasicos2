def listar_productos(productos):
    """
    Muestra todos los productos registrados.

    Args:
        productos: Lista de diccionarios de productos.
    """

    print("\n===== INVENTARIO =====")

    for producto in productos:

        print("----------------------")

        print(f"Código: {producto.get('codigo', 'N/A')}")
        print(f"Nombre: {producto.get('nombre', 'N/A')}")
        print(f"Precio: C$ {producto.get('precio', 0):.2f}")
        print(f"Existencias: {producto.get('existencias', 0)}")


def buscar_producto(productos, codigo):
    """
    Busca un producto mediante su código.

    Args:
        productos: Lista de productos.
        codigo: Código que se desea buscar.

    Returns:
        Diccionario encontrado o None si no existe.
    """

    for producto in productos:

        if producto.get("codigo", "").upper() == codigo.upper():

            return producto

    return None


def filtrar_bajo_stock(productos, limite=5):
    """
    Devuelve productos con existencias menores o iguales
    al límite indicado.

    Args:
        productos: Lista de productos.
        limite: Cantidad máxima de existencias.

    Returns:
        Lista de productos filtrados.
    """

    resultado = []

    for producto in productos:

        existencias = producto.get("existencias", 0)

        if existencias <= limite:

            resultado.append(producto)

    return resultado


def calcular_valor_inventario(productos):
    """
    Calcula el valor total del inventario.

    Args:
        productos: Lista de productos.

    Returns:
        Valor monetario del inventario.
    """

    total = 0.0

    for producto in productos:

        precio = producto.get("precio", 0)

        existencias = producto.get("existencias", 0)

        total += precio * existencias

    return total


def registrar_entrada(productos, codigo, cantidad):
    """
    Registra nuevas unidades de un producto.

    Args:
        productos: Lista de productos.
        codigo: Código del producto.
        cantidad: Unidades recibidas.

    Returns:
        True si actualiza el inventario.
        False si los datos son inválidos o el producto no existe.
    """

    if cantidad <= 0:

        return False

    producto = buscar_producto(productos, codigo)

    if producto is None:

        return False

    if "existencias" not in producto:

        return False

    producto["existencias"] += cantidad

    return True