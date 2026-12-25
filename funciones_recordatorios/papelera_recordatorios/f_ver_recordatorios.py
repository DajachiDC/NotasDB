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

    print("""\n\t   [ + ]  V E R  R E C O R D A T O R I O S  [ + ]""")

    
    conn = conectar_db()
    cursor = conn.cursor()

    # Mostrar todos los recordatorios eliminados
    eliminados = cursor.execute("SELECT * FROM recordatorios WHERE papelera = 1").fetchall()


    # Mostrar recordatorios
    print("\n\nRECORDATORIOS ELIMINADOS:")
    if eliminados:
        for recordatorio in eliminados:
            print(f"\nID            : {recordatorio[0]}")
            print(f"Título        : {recordatorio[1]}")
            print(f"Recordatorio  : {recordatorio[2]}")

        input("\n\n[ ! ] ENTER para continuar...\n")

    else:
        conn.close()
        
        print("\n\n[ ! ] No hay recordatorios...")
        input("\n[ ! ] ENTER para continuar...\n")