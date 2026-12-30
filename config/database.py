import sqlite3

def conectar():
    conexion = sqlite3.connect(
        "database/empresa.db"
    )
    return conexion