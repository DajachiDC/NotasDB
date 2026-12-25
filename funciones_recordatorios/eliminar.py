from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla


# Función para mostrar las notas
def eliminar_recordatorio():
    limpiar_pantalla()

    print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

    print("""\n       [ + ]  E L I M I N A R  R E C O R D A T O R I O  [ + ]""")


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


        try:
            id = int(input("\n\n[ + ] Seleccione el ID: "))

            recordatorio = cursor.execute("SELECT * FROM recordatorios WHERE id = ? AND papelera = 0", (id,)).fetchone()

            if recordatorio:
                cursor.execute("UPDATE recordatorios SET papelera = 1 WHERE id = ?", (id,))

                conn.commit()
                conn.close()

                print("\n\n[ ! ] El recordatorio se eliminó correctamente")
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
        
        print("\n\n[ ! ] No hay nada que ver")
        input("\n[ ! ] ENTER para continuar...\n")