def calcular_salario(horas, tarifa, bono=0):
    if horas < 0 or tarifa < 0 or bono < 0:
        return None

    salario_base = horas * tarifa
    salario_total = salario_base + bono
    return salario_base, bono, salario_total


def registrar_empleados(cantidad):
    nomina = []

    for i in range(1, cantidad + 1):
        print(f"\n--- Empleado #{i} ---")
        nombre = input("Nombre: ")
        horas = float(input("Horas trabajadas: "))
        tarifa = float(input("Pago por hora: "))
        bono = float(input("Bono: "))

        resultado = calcular_salario(horas, tarifa, bono)

        if resultado is None:
            print("Datos no válidos. Registro omitido.")
        else:
            salario_base, bono_val, salario_total = resultado
            empleado = {
                "nombre": nombre,
                "horas": horas,
                "tarifa": tarifa,
                "salario_base": salario_base,
                "bono": bono_val,
                "salario_total": salario_total,
            }
            nomina.append(empleado)

    return nomina


def mostrar_nomina(nomina):
    print("\n===== RESUMEN DE NÓMINA =====")
    total_general = 0

    for empleado in nomina:
        print(
            f"Empleado: {empleado['nombre']} | "
            f"Base: C$ {empleado['salario_base']:.2f} | "
            f"Bono: C$ {empleado['bono']:.2f} | "
            f"Total: C$ {empleado['salario_total']:.2f}"
        )
        total_general += empleado["salario_total"]

    print("----------------------------------------")
    print(f"Total general: C$ {total_general:.2f}")


# PROGRAMA PRINCIPAL
cantidad = int(input("¿Cuántos empleados deseas ingresar? "))
lista_nomina = registrar_empleados(cantidad)
mostrar_nomina(lista_nomina)