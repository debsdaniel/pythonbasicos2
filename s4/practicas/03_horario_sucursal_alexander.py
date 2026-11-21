# 1.  dias de atención
dias = ("Lunes", "Martes", "Miercoles", "Jueves", "Viernes")
 
# 2. apertura y cierre
horario = ("8:00 AM", "5:00 PM")
 
# 3. Mostrar el primer y ultimo dia
print("Primer dia:", dias[0])
print("Ultimo dia:", dias[-1])
 
# 4. Mostrar horario utilizando desempaquetado
apertura, cierre = horario
 
print("Hora de apertura:", apertura)
print("Hora de cierre:", cierre)
 
# 5. Comprobar si Sabado esta incluido
if "Sabado" in dias:
    print("La sucursal atiende los sabados")
else:
    print("La sucursal NO atiende los sabados")
 
# 6. Recorrer los dias individualmente
print("\nDias de atencion:")
 
for dia in dias:
    print(dia)
 
# Mostrar cuantos dias atiende
print("\nTotal de dias de atencion:", len(dias))