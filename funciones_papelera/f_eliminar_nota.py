from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla


# Función para mostrar las notas
def eliminar_nota():
    limpiar_pantalla()

    print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

    print("""\n\t       [ + ]  E L I M I N A R  N O T A  [ + ]""")

    
    conn = conectar_db()
    cursor = conn.cursor()

    # Mostrar todas las notas de la base de datos
    notas_eliminadas = cursor.execute("SELECT * FROM notas WHERE papelera = 1").fetchall()


    # Mostrar notas
    print("\n\nNOTAS ELIMINADAS:")
    if notas_eliminadas:
        for nota in notas_eliminadas:
            print(f"\nID          : {nota[0]}")
            print(f"Título      : {nota[1]}")
            print(f"Contenido   : {nota[2]}")
            print(f"Categoría   : {nota[3]}")
            print(f"Prioridad   : {nota[4]}")
            print(f"Estado      : {nota[5]}")
            print(f"Creada      : {nota[8]}")
            print(f"Actualizada : {nota[9]}")

        try:
            id = int(input("\n\n[ + ] Seleccione el ID: "))

            nota = cursor.execute("SELECT * FROM notas WHERE papelera = 1 AND id = ?", (id,)).fetchone()

            if nota:
                print("\n\n[ ! ] Esta acción no se puede deshacer.")
                confirmar = input(f"\n¿Deseas eliminar permanentemente la nota #{id}?\n\n[ S ] Si\n[ N ] No\n\n[ + ] Selecciona una opción: ").lower()

                if confirmar == "s":
                    cursor.execute("DELETE FROM notas WHERE id = ?", (id,))

                    conn.commit()
                    conn.close()

                    print("\n\n[ ! ] La nota se eliminó correctamente")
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

        print("\n\n[ ! ] No hay notas...")
        input("\n[ ! ] ENTER para continuar...\n")
