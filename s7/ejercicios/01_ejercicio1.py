import tkinter as tk
from tkinter import messagebox


def saludar():
    nombre = entry_nombre.get().strip()

    if not nombre:
        messagebox.showwarning("Campo vacío", "Por favor, introduce un nombre.")
        label_resultado.config(text="")
        entry_nombre.focus()
        return

    label_resultado.config(text=f"¡Bienvenido/a, {nombre}!")


def limpiar_campo():
    entry_nombre.delete(0, tk.END)
    label_resultado.config(text="")
    entry_nombre.focus()


ventana = tk.Tk()
ventana.title("Formulario de saludo")
ventana.geometry("400x250")
ventana.resizable(False, False)

label_solicitud = tk.Label(
    ventana, text="Introduce tu nombre:", font=("Arial", 11)
)
label_solicitud.pack(pady=(25, 5))

entry_nombre = tk.Entry(ventana, font=("Arial", 11), width=30)
entry_nombre.pack(pady=5)
entry_nombre.focus()
entry_nombre.bind(
    "<Return>",
    lambda evento: saludar()
)


frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=15)

boton_saludar = tk.Button(
    frame_botones, text="Saludar", font=("Arial", 10), width=10, command=saludar
)
boton_saludar.pack(side=tk.LEFT, padx=5)

boton_limpiar = tk.Button(
    frame_botones,
    text="Limpiar",
    font=("Arial", 10),
    width=10,
    command=limpiar_campo,
)
boton_limpiar.pack(side=tk.LEFT, padx=5)

label_resultado = tk.Label(
    ventana, text="", font=("Arial", 12, "bold"), fg="#1f5aa6"
)
label_resultado.pack(pady=10)

ventana.mainloop()