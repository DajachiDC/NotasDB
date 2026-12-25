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

    # Mostrar todos los recordatorios eliminados
    eliminados = cursor.execute("SELECT * FROM recordatorios WHERE papelera = 1").fetchall()


    # Mostrar recordatorios
    print("\n\nRECORDATORIOS ELIMINADOS:")
    if eliminados:
        for recordatorio in eliminados:
            print(f"\nID            : {recordatorio[0]}")
            print(f"Título        : {recordatorio[1]}")
            print(f"Recordatorio  : {recordatorio[2]}")

        try:
            id = int(input("\n\n[ + ] Seleccione el ID: "))

            nota = cursor.execute("SELECT * FROM recordatorios WHERE papelera = 1 AND id = ?", (id,)).fetchone()

            if nota:
                print("\n\n[ ! ] Esta acción no se puede deshacer.")
                confirmar = input(f"\n¿Deseas eliminar permanentemente el recordatorio #{id}?\n\n[ S ] Si\n[ N ] No\n\n[ + ] Selecciona una opción: ").lower()

                if confirmar == "s":
                    cursor.execute("DELETE FROM recordatorios WHERE id = ?", (id,))

                    conn.commit()
                    conn.close()

                    print("\n\n[ ! ] El recordatorio se eliminó correctamente")
                    input("\n[ ! ] ENTER para continuar...\n")

                elif confirmar == "n":
                    conn.close()
                    
                    print("\n\n[ ! ] Acción cancelada")
                    input("\n[ !] ENTER para continuar...\n")
                
                else:
                    conn.close()

                    print("\n\n[ ! ] Esa opción no existe")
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
