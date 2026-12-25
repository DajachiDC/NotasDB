from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla


# Función para mostrar las notas
def restaurar_recordatorio():
    limpiar_pantalla()

    print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

    print("""\n      [ + ]  R E S T A U R A R  R E C O R D A T O R I O  [ + ]""")

    
    conn = conectar_db()
    cursor = conn.cursor()

    # Mostrar todas las notas de la base de datos
    eliminados = cursor.execute("SELECT * FROM recordatorios WHERE papelera = 1").fetchall()


    # Mostrar notas
    print("\n\nRECORDATORIOS ELIMINADOS:")
    if eliminados:
        for recordatorio in eliminados:
            print(f"\nID            : {recordatorio[0]}")
            print(f"Título        : {recordatorio[1]}")
            print(f"Recordatorio  : {recordatorio[2]}")

        try:
            id = int(input("\n\n[ + ] Seleccione el ID: "))

            recordatorio = cursor.execute("SELECT * FROM recordatorios WHERE papelera = 1 AND id = ?", (id,)).fetchall()

            if recordatorio:
                    cursor.execute("UPDATE recordatorios SET papelera = 0 WHERE id = ?", (id,))

                    conn.commit()
                    conn.close()

                    print("\n\n[ ! ] El recordatorio se restauró correctamente")
                    input("\n[ ! ] ENTER para continuar...\n")

            else:
                conn.close()

                print("\n\n[ ! ] El ID no existe")
                input("\n[ ! ] ENTER para continuar...\n")


        except ValueError:
            conn.close()

            print("\n\n[ ! ] Debes digitar un número entero")
            input("\n[ ! ] ENTER para continuar...\n")


    else:
        conn.close()

        print("\n\n[ ! ] No hay recordatorios...")
        input("\n[ ! ] ENTER para continuar...\n")
