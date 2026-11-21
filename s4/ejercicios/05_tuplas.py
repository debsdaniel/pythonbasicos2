dias_atencion = (
    "Lunes",
    "Martes",
    "Miercoles",
    "Jueves",
    "Viernes"
)

print(dias_atencion)

print(dias_atencion[0])
print(dias_atencion[2])
print(dias_atencion[-1])

print(dias_atencion[:3])

###Las listas son inmutables
coordenadas = (23434.33,23.87)
#coordenadas[0]=13.000000

print(len(dias_atencion))
print(len(coordenadas))

### in
print("Lunes" in dias_atencion)
print("Sabado" in dias_atencion)

## Recorrer
for dia in dias_atencion:
    print(dia)

for i in range(0,len(dias_atencion)):
    print(i, dias_atencion[i])


