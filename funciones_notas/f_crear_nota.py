from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla

from time import strftime


# Función para definir la categoría
def definir_categoria():
    while True:
        print("\n\nCATEGORÍAS:")
        print("\n  [ 1 ] Programación")
        print("  [ 2 ] Estudios")
        print("  [ 3 ] Proyectos")
        print("  [ 4 ] Personal")
        print("  [ 5 ] Ideas")

        print("\n  [ 0 ] Cancelar")

        opcion = input("\n[ + ] Selecciona una opción: ")

        if opcion == "1":
            return "Programación"

        elif opcion == "2":
            return "Estudios"

        elif opcion == "3":
            return "Proyectos"

        elif opcion == "4":
            return "Personal"

        elif opcion == "5":
            return "Ideas"

        elif opcion == "0":
            return ""

        else:
            print("\n\n[ ! ] Debes seleccionar una opción")


# Función para definir la prioridad
def definir_prioridad():
    while True:
        print("\n\nPRIORIDAD:")
        print("\n  [ 1 ] Alta")
        print("  [ 2 ] Media")
        print("  [ 3 ] Baja")

        print("\n  [ 0 ] Cancelar")

        opcion = input("\n[ + ] Selecciona una opción: ")

        if opcion == "1":
            return "Alta"

        elif opcion == "2":
            return "Media"

        elif opcion == "3":
            return "Baja"

        elif opcion == "0":
            return ""

        else:
            print("\n\n[ ! ] Debes seleccionar una opción")


# Función para crear una nota
def crear_nota():

    while True:

        limpiar_pantalla()

        print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

        print("""\n\t            [ + ]  C R E A R  N O T A  [ + ]""")

        titulo = input("\n[ + ] Titulo: ")
        contenido = input("\n[ + ] Contenido: ")
        categoria = definir_categoria()
        prioridad = definir_prioridad()
        creada = strftime("%d/%m/%Y")
        actualizada = creada

        if titulo == "" or contenido == "" or categoria == "" or prioridad == "":
            print("\n\n[ ! ] Los campos no pueden estar vacíos")
            input("\n[ ! ] ENTER para continuar...\n")
            break

        else:
            conn = conectar_db()
            cursor = conn.cursor()

            # Insertar datos a la tabla
            cursor.execute("INSERT INTO notas (titulo, contenido, categoria, prioridad, creada, actualizada) VALUES (?, ?, ?, ?, ?, ?)", (titulo, contenido, categoria, prioridad, creada, actualizada))

            conn.commit()
            conn.close()

            print("\n\n[ ! ] Los nota se guardó correctamente")
            input("\n[ ! ] ENTER para continuar...\n")
            break