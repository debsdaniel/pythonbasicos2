def paso_dos():
    print("Segundo: Procesar la Información")

def paso_uno():
    print("Primero: Verificar los datos")

def mostrar_separador(titulo):
    print(f"=============={titulo}===================")

mostrar_separador("ORDEN DE EJECUCIÓN")
print("Inicio del Programa")
paso_uno()
paso_dos()
print("Fin del program")

mostrar_separador("SALUDAR")
def saludar(nombre):
    print(f"Bienvenido, {nombre}")


saludar("Daniel")
saludar("Carlos")
saludar("María")


mostrar_separador("REGISTRAR --- ARGUMENTOS POSICIONALES")

def registar_cliente(nombre, edad, ciudad):
    print("Nombre:", nombre)
    print("Edad:", edad)
    print("Ciudad", ciudad)


registar_cliente("Daniel", 90, "Managua")

mostrar_separador("CAMBIAR EL ORDEN DE PARAMETROS")
registar_cliente(90, "Daniel", "Managua")

mostrar_separador("ARGUMENTOS NOMBRADOS O Keyword Arguments")
registar_cliente(
    ciudad="León",
    edad=30,
    nombre="Francisco"
)

mostrar_separador("ARGUMENTOS NOMBRADOS y Keyword Arguments")
registar_cliente("Juan", ciudad="Matagalpa", edad=40)