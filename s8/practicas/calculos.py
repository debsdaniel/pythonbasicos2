gastos = []

def calcular_por_categoria():
    resumen = {}

    for gasto in gastos:
        categoria = gasto["categoria"]
        monto = gasto["monto"]

        if categoria in resumen:
            resumen[categoria] += monto
        else:
            resumen[categoria] = monto

    return resumen


def calcular_estadisticas():
    cantidad = len(gastos)

    total = 0
    promedio = 0

    for gasto in gastos:
        total += gasto["monto"]

    if cantidad > 0:
        promedio = total / cantidad

    return cantidad, total, promedio
    