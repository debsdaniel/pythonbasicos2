import tkinter as tk

v = tk.Tk()

v.geometry("400x300")

tk.Label(
    v,
    text="REGISTRO DE CLIEMTES",
    font=("Arial", 15, "bold")
).pack(pady=15)

tk.Label(
    v,
    text="Nombre:"
).pack()

entrada = tk.Entry(
    v,
    width=30
).pack(pady=5)

#entrada.pack(pady=5)

#tk.Button(v, text="Guardar").pack(pady=10)
#tk.Button(v, text="Cancelar").pack(pady=5)

marco_botones = tk.Frame(v)
marco_botones.pack()

tk.Button(
    marco_botones,
    text="Guardar"
).pack(side="left", padx=5)

tk.Button(
    marco_botones,
    text="Cancelar"
).pack(side="left", padx=5)

#entrada.pack(fill="x",fill="y",fill="both", expand = True)


v.mainloop()