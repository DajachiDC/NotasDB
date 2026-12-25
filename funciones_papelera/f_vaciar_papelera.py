from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla


# Función para mostrar las notas
def vaciar_papelera():
    limpiar_pantalla()

    print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

    print("""\n\t      [ + ]  V A C I A R  P A P E L E R A  [ + ]""")

    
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

        
            print("\n\n[ ! ] Esta acción no se puede deshacer.")
            confirmar = input(f"\n¿Deseas vaciar la papelera?\n\n[ S ] Si\n[ N ] No\n\n[ + ] Selecciona una opción: ").lower()

            if confirmar == "s":
                cursor.execute("DELETE FROM notas WHERE papelera = 1")

                conn.commit()
                conn.close()

                print("\n\n[ ! ] La papelera se vació correctamente")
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

        print("\n\n[ ! ] No hay notas...")
        input("\n[ ! ] ENTER para continuar...\n")
