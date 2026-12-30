from config.database import conectar
import sqlite3
def registrar_empleado(nombre, sueldo):  
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO empleados (nombre, sueldo) VALUES (?, ?)",
        (nombre,sueldo)
        )
    conexion.commit()
    conexion.close()
def listar_empleado():
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            """SELECT nombre, sueldo  FROM empleados ORDER By id ASC"""
            )
        return cursor.fetchall()
    finally:
        conexion.close()
def actualizar_empleado(id, nombre, sueldo):
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "UPDATE empleados SET nombre = ?, sueldo = ? WHERE id = ?",
            (nombre, sueldo, id),
        )
        conexion.commit()
    except sqlite3.Error as e:
        conexion.rollback()
        print("ERROR sqlite")
        print(e)
    finally:
        conexion.close()
def eliminar_empleado(id, nombre):
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "DELETE FROM empleados WHERE id = ? and nombre = ? "
            (id, nombre),
        )
        conexion.commit()
    except sqlite3.Error as e:
        conexion.rollback()