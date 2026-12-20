import sqlite3
import tkinter as tk

from tkinter import messagebox
from base_datos import (
    guardar_gasto,
    obtener_gastos,
    actualizar_gasto,
    eliminar_gasto_bd
)

# ==========================================
# DATOS DEL PROGRAMA
# ==========================================

# SQLite es el almacenamiento principal

estado = {
    "id_edicion": None
}

# Lista auxiliar sincronizada con el Listbox para mapear cada fila a su registro en SQLite
registros_visibles = []

# gasto = {
#     "descripcion": "Desayuno",
#     "categoria": "Comida",
#     "monto": 198
# }

# ==========================================
# FUNCIONES DE LA APLICACIÓN
# ==========================================

# def calcular_por_categoria():
#     resumen = {}

#     for gasto in gastos:
#         categoria = gasto["categoria"]
#         monto = gasto["monto"]

#         if categoria in resumen:
#             resumen[categoria] += monto
#         else:
#             resumen[categoria] = monto

#     return resumen

def actualizar_estadisticas():
    try:
        registros = obtener_gastos()
    except sqlite3.Error as error:
        messagebox.showerror("Error de base de datos", f"No se pudieron calcular las estadísticas:\n{error}")
        return

    cantidad = len(registros)
    total = sum(gasto["monto"] for gasto in registros)
    promedio = total / cantidad if cantidad > 0 else 0

    resumen = {}
    for gasto in registros:
        categoria = gasto["categoria"]
        monto = gasto["monto"]
        if categoria in resumen:
            resumen[categoria] += monto
        else:
            resumen[categoria] = monto

    etiqueta_estadisticas.config(
        text=(
            f"Gastos Registrados: {cantidad} | "
            f"Promedio C$ {promedio:.2f} | "
            f"{resumen}"
        )
    )


# def calcular_estadisticas():
#     cantidad = len(gastos)

#     total = 0
#     promedio = 0

#     for gasto in gastos:
#         total += gasto["monto"]

#     if cantidad > 0:
#         promedio = total / cantidad

#     return cantidad, total, promedio
        

def eliminar_gasto():
    """
    Elimina el gasto selecconado después de confirmar
    """

    seleccion = lista_gastos.curselection()
    print(seleccion)

    if not seleccion:
        messagebox.showwarning(
            "Selección Requerida",
            "Debe Seleccionar un gasto para eliminar"
        )
        return

    indice = seleccion[0]
    gasto = registros_visibles[indice]

    confirmar = messagebox.askyesno(
        "Confirmar eliminación",
        "¿Elimar?"
    )

    if not confirmar:
        return

    try:
        eliminar_gasto_bd(gasto["id"])
    except sqlite3.Error as error:
        messagebox.showerror("Error de base de datos", f"No se pudo eliminar el gasto:\n{error}")
        return

    actualizar_lista()
    actualizar_total()
    actualizar_estadisticas()
    limpiar_campos()

    messagebox.showinfo("Información", "El gasto fue eliminado")


def actualizar_lista():
    """
    Limpia y vuelve a cargar la lista de gastos registrados desde SQLite.
    """
    global registros_visibles

    try:
        registros_visibles = obtener_gastos()
    except sqlite3.Error as error:
        messagebox.showerror("Error de base de datos", f"No se pudieron cargar los gastos:\n{error}")
        return

    lista_gastos.delete(0, tk.END)

    for gasto in registros_visibles:
        texto = (
            f"{gasto['descripcion']} | "
            f"{gasto['categoria']} | "
            f"C$ {gasto['monto']:.2f}"
        )

        lista_gastos.insert(tk.END, texto)


def actualizar_total():
    try:
        registros = obtener_gastos()
    except sqlite3.Error as error:
        messagebox.showerror("Error de base de datos", f"No se pudo calcular el total:\n{error}")
        return

    total = sum(gasto["monto"] for gasto in registros)

    etiqueta_total.config(
        text=f"TOTAL DE GASTOS: C$ {total:.2f}"
    )


def seleccionar_gasto(event=None):
    seleccion = lista_gastos.curselection()

    if not seleccion:
        return

    indice = seleccion[0]
    gasto = registros_visibles[indice]

    entrada_descripcion.delete(0, tk.END)
    entrada_descripcion.insert(0, gasto["descripcion"])

    # variable_categoria.set(gasto["categoria"])
    entrada_categoria.delete(0, tk.END)
    entrada_categoria.insert(0, gasto["categoria"])

    entrada_monto.delete(0, tk.END)
    entrada_monto.insert(0, str(gasto["monto"]))

    estado["id_edicion"] = gasto["id"]
    boton_registrar.config(text="Actualizar Gasto")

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

    id_edicion = estado["id_edicion"]

    try:
        if id_edicion is None:
            # CREAR REGISTRO EN SQLITE
            guardar_gasto(descripcion, categoria, monto)
            mensaje = "Gasto Registrado Correctamente"
        else:
            # ACTUALIZAR REGISTRO EN SQLITE
            actualizar_gasto(id_edicion, descripcion, categoria, monto)
            mensaje = "Gasto actualizado Correctamente"
    except sqlite3.Error as error:
        messagebox.showerror("Error de base de datos", f"No se pudo guardar el gasto:\n{error}")
        return

    messagebox.showinfo("Información", mensaje)
    actualizar_lista()
    actualizar_total()
    actualizar_estadisticas()
    limpiar_campos()

    # MOSTRAR EN LISTBOX
    # lista_gastos.insert(
    #     tk.END,
    #     f"{descripcion} | {categoria} | C$ {monto:.2f}"
    # )


    # ACTUALIZAR TOTAL
    # total = sum(
    #     gasto["monto"]
    #     for gasto in gastos
    # )


    # etiqueta_total.config(
    #     text=f"TOTAL DE GASTOS: C$ {total:.2f}"
    # )


    # LIMPIAR CAMPOS

    # limpiar_campos()


def limpiar_campos():
    """
    Limpia los campos del formulario.
    """

    entrada_descripcion.delete(0, tk.END)

    entrada_categoria.delete(0, tk.END)

    entrada_monto.delete(0, tk.END)

    entrada_descripcion.focus_set()

    estado["id_edicion"] = None
    boton_registrar.config(text="Registrar gasto")


# ==========================================
# CREACIÓN DE LA VENTANA
# ==========================================

ventana = tk.Tk()

ventana.title("Registro de gastos personales")

ventana.geometry("800x800")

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

boton_eliminar = tk.Button(
    marco_botones,
    text="Eliminar",
    command=eliminar_gasto,
    width=12
)

boton_eliminar.pack(side="left", padx=5)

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

lista_gastos.bind(
    "<<ListboxSelect>>",
    seleccionar_gasto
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

etiqueta_estadisticas = tk.Label(
    ventana,
    text="GASTOS: 0 | Promedio: C$ 0.00 ",
    font=("Arial", 10)
)

etiqueta_estadisticas.pack(pady=12)



# ==========================================
# INICIAR APLICACIÓN
# ==========================================

# Cargar datos existentes desde SQLite al iniciar
actualizar_lista()
actualizar_total()
actualizar_estadisticas()

entrada_descripcion.focus_set()

ventana.mainloop()


# {
#     "Comida": 150,
#     "Movilidad": 50,
#     "Servicios": 400
# }