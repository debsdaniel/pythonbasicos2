import tkinter as tk

# Crear la ventana principal
ventana = tk.Tk()

#Establecer el título
ventana.title("Mi Primera Aplicación")

#Establecer las dimensiones
ventana.geometry("600x400")

# Permitir redimensionar
ventana.resizable(True, True)

ventana.minsize(400, 300)

#Iniciar el ciclo de eventos
ventana.mainloop()






"""
ventana ={
    entero alto = 40   ===: Propiedades
    enter ancho = 10

    función abrir(){   ===: Métodos = Es una función dentro de un objeto

    }
    funcion cerrar(){

    }

    funcion click(){   ===:Eventos  === Un tipo Especial de Método

    }
}

perro = {
    patas = 4
    cola = si o no

    ladrar()
    caminar()
    comer()

}
"""