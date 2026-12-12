import tkinter as tk

v = tk.Tk()
v.title("Ejemplo de Lista")
v.geometry("350x250")

lbl = tk.Label(
    v,
    text="Produtos REgistrados:"
)

lbl.pack(pady=10)

lista = tk.Listbox(
    v,
    width=35,
    height=6
)

lista.pack(pady=5)

lista.insert(tk.END, "Arroz")
lista.insert(tk.END, "Frijoles")
lista.insert(tk.END, "Leche")
lista.insert(tk.END, "Aceite")

v.mainloop()