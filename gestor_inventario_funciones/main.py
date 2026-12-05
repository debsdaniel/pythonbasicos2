#========== GESTOR DE INVENTARIO ==========
#
#1. Mostrar productos
#2. Buscar producto
#3. Mostrar productos con bajo stock
#4. Calcular valor del inventario
#5. Registrar entrada
#6. Salir
#
#Seleccione una opción:

from inventario import (
    listar_productos,
    buscar_producto,
    filtrar_bajo_stock,
    calcular_valor_inventario,
    registrar_entrada
)

productos = [

    {
        "codigo": "P001",
        "nombre": "Arroz",
        "precio": 42.0,
        "existencias": 15
    },

    {
        "codigo": "P002",
        "nombre": "Frijoles",
        "precio": 35.0,
        "existencias": 8
    },

    {
        "codigo": "P003",
        "nombre": "Aceite",
        "precio": 65.0,
        "existencias": 4
    },

    {
        "codigo": "P004",
        "nombre": "Leche",
        "precio": 28.0,
        "existencias": 0
    },

    {
        "codigo": "P005",
        "nombre": "Detergente",
        "precio": 95.0,
        "existencias": 3
    }

]


def main():
    """
    Controla el menú principal del gestor de inventario.
    """

    while True:

        print("\n========== GESTOR DE INVENTARIO ==========")

        print("1. Mostrar productos")
        print("2. Buscar producto")
        print("3. Mostrar productos con bajo stock")
        print("4. Calcular valor del inventario")
        print("5. Registrar entrada")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")


        if opcion == "1":
            listar_productos(productos)
        elif opcion == "2":
            codigo = input(
                "Ingrese el código del producto: "
            ).strip()

            producto = buscar_producto(productos, codigo)

            if producto is not None:

                print("\n===== PRODUCTO ENCONTRADO =====")

                for clave, valor in producto.items():

                    print(f"{clave}: {valor}")

            else:

                print("Producto no encontrado.")


        elif opcion == "3":

            resultados = filtrar_bajo_stock(productos)

            print("\n===== PRODUCTOS CON BAJO STOCK =====")

            if resultados:

                listar_productos(resultados)

            else:

                print("No se encontraron productos.")


        elif opcion == "4":

            total = calcular_valor_inventario(productos)

            print(
                f"\nValor total del inventario: C$ {total:.2f}"
            )


        elif opcion == "5":

            codigo = input(
                "Código del producto: "
            ).strip()

            cantidad = int(
                input("Cantidad recibida: ")
            )

            actualizado = registrar_entrada(
                productos,
                codigo,
                cantidad
            )

            if actualizado:

                print("Inventario actualizado correctamente.")

                producto = buscar_producto(productos, codigo)

                print(
                    f"Nuevas existencias: {producto['existencias']}"
                )

            else:

                print(
                    "No se pudo actualizar. "
                    "Revise el código y la cantidad."
                )


        elif opcion == "6":

            print("Finalizando el sistema.")

            break


        else:

            print("Opción incorrecta.")


if __name__ == "__main__":
    main()