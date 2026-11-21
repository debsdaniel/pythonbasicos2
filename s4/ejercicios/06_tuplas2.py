### Desempaquetar una tupla
horario = ("08:00", "17:00")
hora_apertura, hora_cierre = horario

print("Apertura:", hora_apertura)
print("Cierr:", hora_cierre)

hora_apertura = horario
print("Apertura:", hora_apertura)


print("Apertura:", hora_apertura)


horario = ("08:00", "17:00", "otro dato")
hora_apertura, hora_cierre = horario
print("Apertura:", hora_apertura)
print("Cierr:", hora_cierre)
