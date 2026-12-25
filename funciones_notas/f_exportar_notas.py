from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla


# Función para mostrar las notas
def exportar_notas():
    limpiar_pantalla()

    print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

    print("""\n\t     [ + ]  E X P O R T A R  N O T A S  [ + ]""")


    conn = conectar_db()
    cursor = conn.cursor()

    # Mostrar todas las notas de la base de datos
    notas = cursor.execute("SELECT * FROM notas WHERE archivada = 0 AND papelera = 0").fetchall()
    notas_favoritas = cursor.execute("SELECT * FROM notas WHERE favorita = 1 AND papelera = 0").fetchall()
    notas_archivadas = cursor.execute("SELECT * FROM notas WHERE archivada = 1 AND papelera = 0").fetchall()


    # Escribir notas
    with open("notas.txt", "w", encoding="utf-8") as e:
        e.write("\nNOTAS:")
        if notas:
            for nota in notas:
                e.write(f"\n\nID          : {nota[0]}")
                e.write(f"\nTítulo      : {nota[1]}")
                e.write(f"\nContenido   : {nota[2]}")
                e.write(f"\nCategoría   : {nota[3]}")
                e.write(f"\nPrioridad   : {nota[4]}")
                e.write(f"\nEstado      : {nota[5]}")
                e.write(f"\nCreada      : {nota[8]}")
                e.write(f"\nActualizada : {nota[9]}")

        else:
            e.write("\n\n[ ! ] No hay notas...")


        # Mostrar notas favoritas
        e.write("\n\nNOTAS FAVORITAS:")
        if notas_favoritas:
            for nota in notas_favoritas:
                e.write(f"\n\nID          : {nota[0]}")
                e.write(f"\nTítulo      : {nota[1]}")
                e.write(f"\nContenido   : {nota[2]}")
                e.write(f"\nCategoría   : {nota[3]}")
                e.write(f"\nPrioridad   : {nota[4]}")
                e.write(f"\nEstado      : {nota[5]}")
                e.write(f"\nCreada      : {nota[8]}")
                e.write(f"\nActualizada : {nota[9]}")

        else:
            e.write("\n\n[ ! ] No hay notas favoritas...")


        # Mostrar notas archivadas
        e.write("\n\nNOTAS ARCHIVADAS:")
        if notas_archivadas:
            for nota in notas_archivadas:
                e.write(f"\n\nID          : {nota[0]}")
                e.write(f"\nTítulo      : {nota[1]}")
                e.write(f"\nContenido   : {nota[2]}")
                e.write(f"\nCategoría   : {nota[3]}")
                e.write(f"\nPrioridad   : {nota[4]}")
                e.write(f"\nEstado      : {nota[5]}")
                e.write(f"\nCreada      : {nota[8]}")
                e.write(f"\nActualizada : {nota[9]}")

        else:
            e.write("\n\n[ ! ] No hay notas archivadas...")
    

    print("\n\n[ ! ] Las notas se exportarón correctamente a 'notas.txt'")
    input("\n[ ! ] ENTER para continuar...\n")