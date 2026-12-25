from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla
from funciones_notas.f_crear_nota import definir_categoria
from funciones_notas.f_crear_nota import definir_prioridad

from time import strftime


# Función para definir estado
def definir_estado():
    while True:
        print("\n\nESTADO:")
        print("\n  [ 1 ] Completada")
        print("  [ 2 ] Pendiente")

        print("\n  [ 0 ] Cancelar")

        opcion = input("\n[ + ] Selecciona una opción: ")

        if opcion == "1":
            return "Completada"

        elif opcion == "2":
            return "Pendiente"

        elif opcion == "0":
            break

        else:
            print("\n[ ! ] Debes seleccionar una opción")

# Función para mostrar las notas
def actualizar_nota():
    limpiar_pantalla()

    print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

    print("""\n\t    [ + ]  A C T U A L I Z A R  N O T A  [ + ]""")

    
    conn = conectar_db()
    cursor = conn.cursor()

    # Mostrar todas las notas de la tabla notas
    resultado = cursor.execute("SELECT * FROM notas").fetchall()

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

            resultado = cursor.execute("SELECT (id) FROM notas").fetchall()

            ids = []

            for id in resultado:
                ids.append(id[0])


            id = int(input("\n\n[ + ] Seleccione el ID de la nota: "))

            if id in ids:
                nota = cursor.execute("SELECT * FROM notas WHERE id = ?", (id,)).fetchall()
                
                limpiar_pantalla()

                print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")
                
                print("""\n\t    [ + ]  A C T U A L I Z A R  N O T A  [ + ]""")

                resultado = cursor.execute("SELECT * FROM notas WHERE id = ? AND papelera = 0", (id,)).fetchall()
                
                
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


                titulo = input("\n\n[ + ] Titulo: ")
                contenido = input("\n[ + ] Contenido: ")
                categoria = definir_categoria()
                prioridad = definir_prioridad()
                estado = definir_estado()
                creada = nota[8]
                actualizada = strftime("%d/%m/%Y")

                cursor.execute("UPDATE notas SET titulo = ?, contenido = ?, categoria = ?, prioridad = ?, estado = ?, creada = ?, actualizada = ? WHERE id = ?", (titulo, contenido, categoria, prioridad, estado, creada, actualizada, id))

                conn.commit()
                conn.close()

                print("\n\n[ + ] La nota se actualizó correctamente")
                input("\n[ ! ] ENTER para continuar...\n")


            else:
                conn.close()

                print("\n\n[ ! ] EL ID no existe")
                input("\n[ ! ] ENTER para continuar...\n")


        except ValueError:
            conn.close()

            print("\n\n[ ! ] Debes digitar un número entero")
            input("\n[ ! ] ENTER para continuar...\n")


    else:
        conn.close()
        
        print("\n\n[ ! ] No hay nada que mostrar")
        input("\n[ ! ] ENTER para continuar...\n")