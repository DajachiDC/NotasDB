from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla


# Función para mostrar las notas
def ver_recordatorios():
    limpiar_pantalla()

    print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

    print("""\n\t   [ + ]  V E R  R E C O R D A T O R I O  [ + ]""")


    conn = conectar_db()
    cursor = conn.cursor()


    recordatorios = cursor.execute("SELECT * FROM recordatorios WHERE papelera = 0").fetchall()

    # Verificar si hay recordatorios
    if recordatorios:
        print("\n\nRECORDATORIOS:")

        for recordatorio in recordatorios:
            print(f"\nID: {recordatorio[0]}")
            print(f"Título: {recordatorio[1]}")
            print(f"Recordatorio: {recordatorio[2]}")

        input("\n\n[ ! ] ENTER para continuar...\n")

    else:
        print("\n\n[ ! ] No hay nada que ver")
        input("\n[ ! ] ENTER para continuar...\n")