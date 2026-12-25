from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla


# Función para mostrar las notas
def mostrar_estadisticas():
    limpiar_pantalla()

    print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

    print("""\n\t      [ + ]  E S T A D Í S T I C A S  [ + ]""")

    
    conn = conectar_db()
    cursor = conn.cursor()

    # Total de notas
    total_notas = len(cursor.execute("SELECT * FROM notas WHERE archivada = 0 AND papelera = 0").fetchall())

    # Completadas
    completadas = len(cursor.execute("SELECT * FROM notas WHERE estado = 'Completada' AND papelera = 0").fetchall())

    # Pendientes
    pendientes = len(cursor.execute("SELECT * FROM notas WHERE estado = 'Pendiente' AND papelera = 0").fetchall())

    # Favoritas
    favoritas = len(cursor.execute("SELECT * FROM notas WHERE favorita = 1 AND papelera = 0").fetchall())

    # Archivadas
    archivadas = len(cursor.execute("SELECT * FROM notas WHERE archivada = 1 AND papelera = 0").fetchall())

    
    print(f"\n\nTotal de notas:     {total_notas}")
    print(f"Completadas:        {completadas}")
    print(f"Pendientes:         {pendientes}")
    print(f"Favoritas:          {favoritas}")
    print(f"Archivadas:         {archivadas}")

    print(f"\nCategorías:         5")

    conn.close()

    input("\n\n[ ! ] ENTER para continuar...\n")