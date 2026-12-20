
import sqlite3


def crear_tabla():
    """
    Crea la base de datos y la tabla de gastos si no existen.
    """

    conexion = sqlite3.connect("gastos.db")

    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS gastos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descripcion TEXT,
            categoria TEXT,
            monto REAL
        )
    """)

    conexion.commit()
    conexion.close()


def guardar_gasto(descripcion, categoria, monto):
    """
    Guarda un gasto en la base de datos SQLite.
    """

    conexion = sqlite3.connect("gastos.db")

    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO gastos (descripcion, categoria, monto)
        VALUES (?, ?, ?)
    """, (descripcion, categoria, monto))

    conexion.commit()

    conexion.close()


# Crear la tabla al iniciar el módulo
crear_tabla()

# DDL = Data Definition Language
#     CREATE, ALTER (MODIFY), DROP  Elementos de Base de Datos
# DML = Data Manipulation Language
#     SELECT  === Consulto Registros
#     UPDATE  === Actualizar Registro
#     DELETE  === Borrar Registros
#     INSERT  === Insertar




