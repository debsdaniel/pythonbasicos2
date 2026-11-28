#Distancia: 5 km
#Entrega urgente: Sí
#Costo del envío: C$ 75.00


def calcular_costo_envio(distancia, urgente):
    if distancia <= 0:
        return None

    if distancia <= 3:
        tarifa = 30
    elif distancia <= 8:
        tarifa = 50
    else:
        tarifa = 75


    if urgente:
        tarifa += 25

    return tarifa

# PROGRAMA PRINCIPAL
distancia = float(
    input("Ingrese la distancia en kilómetros: ")
)

respuesta = input("¿El envío es urgente? (s/n)").lower()
urgente = respuesta == "s"

#if respuesta=="s":
#    urgente = True
#else:
#    urgente = False

costo = calcular_costo_envio(distancia, urgente)

if costo is None:
    print("La Distancia ingresada no es válida")
else:
    print("==========================================")
    print(f"Distancia: {distancia}")
    print(f"Envío Urgente: {'Sí' if urgente else 'No'}")
    #if urgente:
    #    print("Envío Urgente: Sí")
    #else:
    #    print("Envío Urgente: No")
    print(f"Costo del envío: C$ {costo:.2f}")