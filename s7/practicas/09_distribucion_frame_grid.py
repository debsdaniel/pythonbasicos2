import tkinter as tk

v = tk.Tk()
v.title("Formulario con Frame")
v.geometry("450x250")

#CONTENEDOR DE FORMULARIO

marco_formulario = tk.Frame(
    v,
    padx=15,
    pady=15
)

marco_formulario.pack(
    fill="both",
    expand=True
)

# DISTRIBUCIÓN CON GRID DENTRO DEL FRAME
tk.Label(
    marco_formulario,
    text="Nombre:"
).grid(
    row=0,
    column=0,
    padx=5,
    pady=5
)

tk.Entry(
    marco_formulario
).grid(
    row=0,
    column=1,
    padx=5,
    pady=5
)

tk.Button(
    marco_formulario,
    text="Guardar"
).grid(
    row=1,
    column=0,
    columnspan=2,
    pady=10
)

v.mainloop()