dias_atencion = (
    "Lunes",
    "Martes",
    "Miercoles",
    "Jueves",
    "Viernes"
)

horario = ("08:00", "17:00")

horario = ("08:00", "17:00")

print("Primer día:", dias_atencion[0])

print("Último día:", dias_atencion[-1])

# Desempaquetar el horario.
hora_apertura, hora_cierre = horario

print("Hora de apertura:", hora_apertura)

print("Hora de cierre:", hora_cierre)

# Comprobar si se atiende el sábado.
if "Sabado" in dias_atencion:
    print("La sucursal atiende los sábados.")
else:
    print("La sucursal no atiende los sábados.")

print("\n===== DÍAS DE ATENCIÓN =====")

for dia in dias_atencion:
    print(dia)

# RETO EXTRA: contar los días de atención.
print("Cantidad de días:", len(dias_atencion))