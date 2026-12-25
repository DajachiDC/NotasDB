from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla


# Función para mostrar las notas
def mostrar_notas():
    limpiar_pantalla()

    print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

    print("""\n\t          [ + ]  V E R  N O T A S  [ + ]""")

    
    conn = conectar_db()
    cursor = conn.cursor()

    # Mostrar todas las notas de la base de datos
    notas = cursor.execute("SELECT * FROM notas WHERE archivada = 0 AND papelera = 0").fetchall()
    notas_favoritas = cursor.execute("SELECT * FROM notas WHERE favorita = 1 AND papelera = 0").fetchall()
    notas_archivadas = cursor.execute("SELECT * FROM notas WHERE archivada = 1 AND papelera = 0").fetchall()


    # Mostrar notas
    print("\n\nNOTAS:")
    if notas:
        for nota in notas:
            print(f"\nID          : {nota[0]}")
            print(f"Título      : {nota[1]}")
            print(f"Contenido   : {nota[2]}")
            print(f"Categoría   : {nota[3]}")
            print(f"Prioridad   : {nota[4]}")
            print(f"Estado      : {nota[5]}")
            print(f"Creada      : {nota[8]}")
            print(f"Actualizada : {nota[9]}")

    else:
        conn.close()

        print("\n[ ! ] No hay notas...")


    # Mostrar notas favoritas
    print("\n\nNOTAS FAVORITAS:")
    if notas_favoritas:
        for nota in notas_favoritas:
            print(f"\nID          : {nota[0]}")
            print(f"Título      : {nota[1]}")
            print(f"Contenido   : {nota[2]}")
            print(f"Categoría   : {nota[3]}")
            print(f"Prioridad   : {nota[4]}")
            print(f"Estado      : {nota[5]}")
            print(f"Creada      : {nota[8]}")
            print(f"Actualizada : {nota[9]}")

    else:
        print("\n[ ! ] No hay notas favoritas...")


    # Mostrar notas archivadas
    print("\n\nNOTAS ARCHIVADAS:")
    if notas_archivadas:
        for nota in notas_archivadas:
            print(f"\nID          : {nota[0]}")
            print(f"Título      : {nota[1]}")
            print(f"Contenido   : {nota[2]}")
            print(f"Categoría   : {nota[3]}")
            print(f"Prioridad   : {nota[4]}")
            print(f"Estado      : {nota[5]}")
            print(f"Creada      : {nota[8]}")
            print(f"Actualizada : {nota[9]}")

    else:
        print("\n[ ! ] No hay notas archivadas...")

    input("\n\n[ ! ] ENTER para continuar...\n")
    
    conn.close()