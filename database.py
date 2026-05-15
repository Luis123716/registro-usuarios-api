import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "proyecto.db")


def conectar():
    print("USANDO BASE DE DATOS:", DB_PATH)
    return sqlite3.connect(DB_PATH)


def crear_tabla():

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        edad INTEGER NOT NULL
    )
    """)

    conn.commit()
    conn.close()
