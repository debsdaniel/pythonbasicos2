def calcular_salario(horas, tarifa, bono=0):

    if horas < 0 or tarifa < 0 or bono < 0:

        return None

    salario_base = horas * tarifa

    salario_total = salario_base + bono

    return salario_base, bono, salario_total


# PROGRAMA PRINCIPAL

horas = float(input("Horas trabajadas: "))

tarifa = float(input("Pago por hora: "))

bono = float(input("Bono: "))


resultado = calcular_salario(
    horas,
    tarifa,
    bono
)


if resultado is None:

    print("Los datos ingresados no son válidos.")

else:

    salario_base, bono, salario_total = resultado

    print("\n===== RESUMEN DE NÓMINA =====")

    print(f"Salario base: C$ {salario_base:.2f}")

    print(f"Bono: C$ {bono:.2f}")

    print(f"Salario total: C$ {salario_total:.2f}")