from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla


# Función para mostrar las notas
def desmarcar_favorita():
    limpiar_pantalla()

    print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

    print("""\n\t [ + ]  D E S M A R C A R  F A V O R I T A  [ + ]""")

    
    conn = conectar_db()
    cursor = conn.cursor()

    # Mostrar todas las notas que estan marcadas como favoritas
    resultado = cursor.execute("SELECT * FROM notas WHERE favorita = 1 AND papelera = 0").fetchall()

    if resultado:
        print("")
        for nota in resultado:
            print(f"\n\nID          : {nota[0]}")
            print(f"Título      : {nota[1]}")
            print(f"Contenido   : {nota[2]}")
            print(f"Categoría   : {nota[3]}")
            print(f"Prioridad   : {nota[4]}")
            print(f"Estado      : {nota[5]}")
            print(f"Creada      : {nota[8]}")
            print(f"Actualizada : {nota[9]}")

        try:
            id = int(input("\n\n[ + ] Seleccione el ID: "))

            nota = cursor.execute("SELECT * FROM notas WHERE id = ?", (id,)).fetchall()

            
            if nota:
                # Desmarcar nota de Favorita
                cursor.execute("UPDATE notas SET favorita = 0 WHERE id = ?", (id,))

                print("\n\n[ ! ] La nota se desmarcó correctamente")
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