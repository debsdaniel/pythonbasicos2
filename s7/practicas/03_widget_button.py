import tkinter as tk

def mostrar_mensaje():
    #print("Botón Presionado")
    etiqueta.config(
        text="Se presionó el botón!!!!"
    )


ventana = tk.Tk()
ventana.title("Ejemplo de Botones")
ventana.geometry("400x200")

etiqueta = tk.Label(
    ventana,
    text="Presione el botón",
    font=("Arial", 16, "bold"),
    fg="blue",
    bg="white"
)

etiqueta.pack(pady=10)

boton = tk.Button(
    ventana,
    text="Presionar",
    command=mostrar_mensaje
)

boton.pack()

ventana.mainloop()