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
    resultado = cursor.execute("SELECT * FROM notas WHERE papelera = 0").fetchall()

    if resultado:
        print("")
        for nota in resultado:

            # Verificar si la nota esta marcada como Favorita
            if nota[6] == 1:
                print(f"\n\nID          : {nota[0]}")
                print(f"Título      : {nota[1]}")
                print(f"Contenido   : {nota[2]}")
                print(f"Categoría   : {nota[3]}")
                print(f"Prioridad   : {nota[4]}")
                print(f"Estado      : {nota[5]}")
                print(f"Favorita    : Favorita")
                print(f"Creada      : {nota[8]}")
                print(f"Actualizada : {nota[9]}")

            else:
                print(f"\n\nID          : {nota[0]}")
                print(f"Título      : {nota[1]}")
                print(f"Contenido   : {nota[2]}")
                print(f"Categoría   : {nota[3]}")
                print(f"Prioridad   : {nota[4]}")
                print(f"Estado      : {nota[5]}")
                print(f"Creada      : {nota[8]}")
                print(f"Actualizada : {nota[9]}")


        try:
            id = int(input("\n\n[ + ] Seleccione el ID de la nota: "))
            
            nota = cursor.execute("SELECT * FROM notas WHERE id = ?", (id,)).fetchall()

            if nota:
                cursor.execute("UPDATE notas SET papelera = 1 WHERE id = ?", (id,))

                print("\n\n[ ! ] La nota se eliminó correctamente")
                input("\n[ ! ] ENTER para continuar...\n")

                conn.commit()
                conn.close()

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

        print("\n\n[ ! ] No hay nada que mostrar")
        input("\n[ ! ] ENTER para continuar...\n")