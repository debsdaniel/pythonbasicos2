import tkinter as tk
from tkinter import messagebox


def validar():
    nombre = entrada_nombre.get().strip()
    
    if not nombre:
        messagebox.showerror(
            "Nombre Requerido",
            "Debe Introducir su nombre"
        )

        return False
    return True

def saludar():
    #nombre = entrada_nombre.get().strip()

    #if not nombre:
    #    messagebox.showerror(
    #        "Nombre Requerido",
    #        "Debe Introducir su nombre"
    #    )

    #    return
    if not validar():
        return

    lbl_resultado.config(
        text=f"Hola, {nombre}"
    )

def limpiar():
    lbl_resultado.config(text="")
    entrada_nombre.delete(0, tk.END)

v = tk.Tk()
v.title("Formulario de saludo")
v.geometry("400x250")

lbl_nombre = tk.Label(
    v,
    text="Ingrese su nombre: "
)

lbl_nombre.pack(pady=10)

entrada_nombre = tk.Entry(v)
entrada_nombre.pack()

boton = tk.Button(
    v,
    text="Saludar",
    command=saludar
)

boton.pack(pady=10)

boton_limpiar = tk.Button(
    v,
    text="Limpiar",
    command=limpiar
)

boton_limpiar.pack(pady=5)

lbl_resultado = tk.Label(
    v,
    text=""
)

lbl_resultado.pack(pady=10)

v.mainloop()