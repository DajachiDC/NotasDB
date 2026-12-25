import sqlite3
import os

carpeta = "database"

archivos_db = []

for archivo in os.listdir(carpeta):
    if archivo.endswith(".db"):
        archivos_db.append(archivo)


# Función para obtener la conexión
def conectar_db():
    if archivos_db:
        return sqlite3.connect(os.path.join(carpeta, archivos_db[0]))
    else:
        return sqlite3.connect(os.path.join(carpeta, "database.db"))

# Función para obtener el nombre del archivo de la base de datos
def obtener_nombre_archivo():
    if archivos_db:
        return archivos_db[0]

    else:
        return "database.db"


# Función para crear tabla Notas
def crear_tabla_notas():
    conn = conectar_db()
    cursor = conn.cursor()

    # Crear tabla notas
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS notas(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo VARCHAR(50) NOT NULL,
        contenido VARCHAR(100) NOT NULL,
        categoria TEXT,
        prioridad TEXT,
        estado TEXT DEFAULT 'Pendiente',
        favorita BOOL DEFAULT 0,
        archivada BOOL DEFAULT 0,
        creada TEXT,
        actualizada TEXT,
        papelera BOOL DEFAULT 0
    )""")


    # Crear tabla recordatorios
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS recordatorios(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        recordatorio TEXT NOT NULL,
        papelera BOOL DEFAULT 0
    )""")


    conn.commit()
    conn.close()