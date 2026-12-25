from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla


# Función para mostrar las notas
def editar_recordatorio():
    limpiar_pantalla()

    print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

    print("""\n         [ + ]  E D I T A R  R E C O R D A T O R I O  [ + ]""")


    conn = conectar_db()
    cursor = conn.cursor()


    recordatorios = cursor.execute("SELECT * FROM recordatorios").fetchall()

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

                print("\n\nEDITAR:")

                titulo = input("\n[ + ] Título: ")
                recordatorio = input("\n[ + ] Recordatorio (Ej: 09/08/2026 00:00): ")


                # Verificar que los campos no estan vacíos
                if titulo and recordatorio:
                    cursor.execute("UPDATE recordatorios SET titulo = ?, recordatorio = ? WHERE id = ?", (titulo, recordatorio, id))

                    conn.commit()
                    conn.close()

                    print("\n\n[ ! ] El recordatorio se actualizó correctamente")
                    input("\n[ ! ] ENTER para continuar...\n")
                    
                else:
                    conn.close()

                    print("\n\n[ ! ] Los campos no pueden estar vacíos")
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