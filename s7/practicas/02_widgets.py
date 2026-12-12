import tkinter as tk

ventana = tk.Tk()
ventana.title("Ejemplo de Etiquetas")
ventana.geometry("400x200")

etiqueta = tk.Label(
    ventana,
    text="Bienvenido a Python con Tkinter",
    font=("Arial", 16, "bold"),
    fg="blue",
    bg="white"
)

etiqueta.pack(pady=30)

entrada = tk.Entry(
    ventana,
    width=300
)

entrada.pack()

ventana.mainloop()


#nombre = entrada.get()   Tomar lo que está escrito dentro del entry
#entrada.delete(0, tk.END)  Limpiar ese entry