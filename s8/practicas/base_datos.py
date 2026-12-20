
import sqlite3


DB_NAME = "gastos.db"


def conectar():
    """
    Abre y retorna una conexión a la base de datos SQLite.
    """
    return sqlite3.connect(DB_NAME)


def crear_tabla():
    """
    Crea la base de datos y la tabla de gastos si no existen.
    """
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS gastos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                descripcion TEXT NOT NULL,
                categoria TEXT NOT NULL,
                monto REAL NOT NULL
            )
        """)

        conexion.commit()
    finally:
        if conexion:
            conexion.close()


def obtener_gastos():
    """
    Retorna todos los gastos almacenados en SQLite como lista de diccionarios.
    """
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT id, descripcion, categoria, monto
            FROM gastos
            ORDER BY id
        """)

        filas = cursor.fetchall()
        return [
            {
                "id": fila[0],
                "descripcion": fila[1],
                "categoria": fila[2],
                "monto": fila[3]
            }
            for fila in filas
        ]
    finally:
        if conexion:
            conexion.close()


def guardar_gasto(descripcion, categoria, monto):
    """
    Guarda un gasto en la base de datos SQLite.
    """
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO gastos (descripcion, categoria, monto)
            VALUES (?, ?, ?)
        """, (descripcion, categoria, monto))

        conexion.commit()
    finally:
        if conexion:
            conexion.close()


def actualizar_gasto(gasto_id, descripcion, categoria, monto):
    """
    Actualiza un gasto existente en la base de datos SQLite.
    """
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            UPDATE gastos
            SET descripcion = ?, categoria = ?, monto = ?
            WHERE id = ?
        """, (descripcion, categoria, monto, gasto_id))

        conexion.commit()
    finally:
        if conexion:
            conexion.close()


def eliminar_gasto_bd(gasto_id):
    """
    Elimina un gasto de la base de datos SQLite por su id.
    """
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            DELETE FROM gastos
            WHERE id = ?
        """, (gasto_id,))

        conexion.commit()
    finally:
        if conexion:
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




