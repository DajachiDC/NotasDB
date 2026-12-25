from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla


# Función para mostrar las notas
def mostrar_favoritas():
    limpiar_pantalla()

    print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

    print("""\n\t     [ + ]  N O T A S  F A V O R I T A S  [ + ]""")

    
    conn = conectar_db()
    cursor = conn.cursor()

    # Mostrar todas las notas favoritas
    notas_favoritas = cursor.execute("SELECT * FROM notas WHERE favorita = 1 AND papelera = 0").fetchall()

    # Mostrar notas
    if notas_favoritas:
        print("")
        print("\nNOTAS FAVORITAS:")
        for nota in notas_favoritas:
            print(f"\nID          : {nota[0]}")
            print(f"Título      : {nota[1]}")
            print(f"Contenido   : {nota[2]}")
            print(f"Categoría   : {nota[3]}")
            print(f"Prioridad   : {nota[4]}")
            print(f"Estado      : {nota[5]}")
            print(f"Creada      : {nota[8]}")
            print(f"Actualizada : {nota[9]}")

        conn.close()

        input("\n\n[ ! ] ENTER para continuar...\n")

        
    else:
        conn.close()

        print("\n\n[ ! ] No hay nada que mostrar")
        input("\n[ ! ] ENTER para continuar...\n")