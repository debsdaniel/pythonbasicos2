import tkinter as tk

from tkinter import messagebox


# ==========================================
# DATOS DEL PROGRAMA
# ==========================================

gastos = []


# ==========================================
# FUNCIONES DE LA APLICACIÓN
# ==========================================

def registrar_gasto():
    """
    Captura los datos del formulario,
    valida la información y registra un gasto.
    """

    descripcion = entrada_descripcion.get().strip()

    categoria = entrada_categoria.get().strip()

    monto_texto = entrada_monto.get().strip()


    # VALIDAR CAMPOS VACÍOS

    if not descripcion or not categoria or not monto_texto:

        messagebox.showwarning(
            "Datos incompletos",
            "Debe completar todos los campos."
        )

        return


    # VALIDAR MONTO

    try:

        monto = float(monto_texto)

    except ValueError:

        messagebox.showerror(
            "Monto inválido",
            "El monto debe ser un número válido."
        )

        return


    if monto <= 0:

        messagebox.showwarning(
            "Monto inválido",
            "El monto debe ser mayor que cero."
        )

        return


    # CREAR REGISTRO

    gasto = {

        "descripcion": descripcion,

        "categoria": categoria,

        "monto": monto

    }


    # AGREGAR A LA LISTA

    gastos.append(gasto)


    # MOSTRAR EN LISTBOX

    lista_gastos.insert(
        tk.END,
        f"{descripcion} | {categoria} | C$ {monto:.2f}"
    )


    # ACTUALIZAR TOTAL

    total = sum(
        gasto["monto"]
        for gasto in gastos
    )


    etiqueta_total.config(
        text=f"TOTAL DE GASTOS: C$ {total:.2f}"
    )


    # LIMPIAR CAMPOS

    limpiar_campos()


def limpiar_campos():
    """
    Limpia los campos del formulario.
    """

    entrada_descripcion.delete(0, tk.END)

    entrada_categoria.delete(0, tk.END)

    entrada_monto.delete(0, tk.END)

    entrada_descripcion.focus_set()


# ==========================================
# CREACIÓN DE LA VENTANA
# ==========================================

ventana = tk.Tk()

ventana.title("Registro de gastos personales")

ventana.geometry("650x520")

ventana.minsize(550, 450)


# ==========================================
# TÍTULO
# ==========================================

etiqueta_titulo = tk.Label(
    ventana,
    text="REGISTRO DE GASTOS PERSONALES",
    font=("Arial", 16, "bold")
)

etiqueta_titulo.pack(pady=15)


# ==========================================
# FORMULARIO
# ==========================================

marco_formulario = tk.Frame(
    ventana,
    padx=20,
    pady=10
)

marco_formulario.pack(fill="x")


# DESCRIPCIÓN

tk.Label(
    marco_formulario,
    text="Descripción:"
).grid(
    row=0,
    column=0,
    sticky="w",
    padx=5,
    pady=7
)


entrada_descripcion = tk.Entry(
    marco_formulario,
    width=40
)

entrada_descripcion.grid(
    row=0,
    column=1,
    sticky="ew",
    padx=5,
    pady=7
)


# CATEGORÍA

tk.Label(
    marco_formulario,
    text="Categoría:"
).grid(
    row=1,
    column=0,
    sticky="w",
    padx=5,
    pady=7
)


entrada_categoria = tk.Entry(
    marco_formulario,
    width=40
)

entrada_categoria.grid(
    row=1,
    column=1,
    sticky="ew",
    padx=5,
    pady=7
)


# MONTO

tk.Label(
    marco_formulario,
    text="Monto:"
).grid(
    row=2,
    column=0,
    padx=5,
    pady=7,
    sticky="w"
)


entrada_monto = tk.Entry(
    marco_formulario,
    width=40
)

entrada_monto.grid(
    row=2,
    column=1,
    padx=5,
    pady=7,
    sticky="ew"
)


marco_formulario.columnconfigure(
    1,
    weight=1
)


# ==========================================
# BOTONES
# ==========================================

marco_botones = tk.Frame(
    ventana
)

marco_botones.pack(pady=10)


boton_registrar = tk.Button(
    marco_botones,
    text="Registrar gasto",
    command=registrar_gasto,
    width=18
)

boton_registrar.pack(side="left", padx=5)


boton_limpiar = tk.Button(
    marco_botones,
    text="Limpiar",
    command=limpiar_campos,
    width=12
)

boton_limpiar.pack(side="left", padx=5)


# ==========================================
# LISTA DE GASTOS
# ==========================================

tk.Label(
    ventana,
    text="GASTOS REGISTRADOS",
    font=("Arial", 12, "bold")
).pack(pady=5)


lista_gastos = tk.Listbox(
    ventana,
    width=75,
    height=10
)

lista_gastos.pack(
    padx=20,
    pady=5,
    fill="both",
    expand=True
)


# ==========================================
# TOTAL ACUMULADO
# ==========================================

etiqueta_total = tk.Label(
    ventana,
    text="TOTAL DE GASTOS: C$ 0.00",
    font=("Arial", 13, "bold")
)

etiqueta_total.pack(pady=12)


# ==========================================
# INICIAR APLICACIÓN
# ==========================================

entrada_descripcion.focus_set()

ventana.mainloop()