from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla

import os
from pathlib import Path
import shutil
from time import strftime


# Función para mostrar las notas
def crear_copia():
    limpiar_pantalla()

    print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

    print("""\n\t        [ + ]  C R E A R  C O P I A  [ + ]""")

    carpeta = "database"

    archivos_db = []

    for archivo in os.listdir(carpeta):
        if archivo.endswith(".db"):
            archivos_db.append(archivo)

    origen = os.path.join("database", archivos_db[0])
    carpeta_destino = "backups"

    # Crear carpeta 'backups' si no existe
    os.makedirs(carpeta_destino, exist_ok=True)

    # Fecha actual
    fecha_actual = strftime("%d-%m-%Y")

    # Ruta destino: backups\
    destino = os.path.join(carpeta_destino, f"backup_{fecha_actual}.db")

    shutil.copy2(origen, destino)

    print(f"\n\n[ ! ] La copia de seguridad se creó correctamente en: {destino}")
    input("\n[ ! ] ENTER para continuar...\n")