print("======== REGISTRO DE PEDIDOS ANUDAR ===========")
resultado = 0
precio_unitario = 25
try:
    cnt = int(input("Ingrese la cantidad de Unidades:"))

    if cnt == 0:
        print("Debes indicar un valor diferente de cero")
    else:
        resultado = precio_unitario / cnt

    #indice = int(input("Ingrese la índice del elemento:"))
    indice = 5
    productos = [
        "Arroz",
        "Frijoles",
        "Leche"
    ]
    if indice >= len(productos):
        print(f"El índice {indice} está fuera del rango de la lista ")
    else:
        print(productos[indice])
except ValueError:
    print("Error: Debes Introducir un número entero")
except ZeroDivisionError:
    print("Error: Debes Introducir un numero que no sea cero")
except NameError:
    print("Error: Sucedió un error inesperado de sintaxis")
except IndexError:
    print("Error: Intentas acceder a un elemento fuera del tamaño de la lista")
finally:
    print("Fin del proceso")