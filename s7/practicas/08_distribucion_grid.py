import tkinter as tk

v = tk.Tk()
v.title("Formulario con Grid")
v.geometry("450x250")

tk.Label(
    v,
    text="Nombre:"
).grid(
    row=0,
    column=0,
    padx=10,
    pady=10,
    sticky="w"
)

tk.Entry(
    v
).grid(
    row=0,
    column=1,
    padx=10,
    pady=10
)

tk.Label(
    v,
    text="Correo:"
).grid(
    row=1,
    column=0,
    padx=10,
    pady=10,
    sticky="w"
    #sticky  e = derecha, w = izquierda, n : arriba, s: abajo
    #        ew: expansión horizontal
)

tk.Entry(
    v
).grid(
    row=1,
    column=1,
    padx=10,
    pady=10
)

tk.Button(
    v,
    text="Registrar"
).grid(
    row=2,
    column=0,
    columnspan=2,
    #rowspan=2
    pady=10
)

v.mainloop()