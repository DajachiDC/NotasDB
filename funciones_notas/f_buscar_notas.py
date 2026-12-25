from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla


# Función para mostrar las notas
def buscar_notas():

    while True:

        limpiar_pantalla()

        print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

        print("""\n\t          [ + ]  B U S C A R  N O T A S  [ + ]""")

        
        print("\nBUSCAR POR:")

        print("\n  [ 1 ] ID")
        print("  [ 2 ] Categoría")
        print("  [ 3 ] Prioridad")
        print("  [ 4 ] Estado")
        print("  [ 5 ] Favorita")
        print("  [ 6 ] Archivada")

        print("\n  [ 0 ] Volver")

        opcion = input("\n[ + ] Seleccione una opción: ")


        # Buscar por ID

        if opcion == "1":

            try:
                limpiar_pantalla()
                                    
                print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")
            
                print("""\n\t          [ + ]  B U S C A R  N O T A S  [ + ]""")

                print("\n\nBUSCAR POR: ID")
                
                id = int(input("\n[ + ] Digite el ID: "))

                conn = conectar_db()
                cursor = conn.cursor()

                resultado = cursor.execute("SELECT * FROM notas WHERE id = ? AND papelera = 0", (id,)).fetchall()

                if resultado:
                    print("")
                    
                    for nota in resultado:
                        print(f"\nID          : {nota[0]}")
                        print(f"Título      : {nota[1]}")
                        print(f"Contenido   : {nota[2]}")
                        print(f"Categoría   : {nota[3]}")
                        print(f"Prioridad   : {nota[4]}")
                        print(f"Estado      : {nota[5]}")
                        print(f"Creada      : {nota[8]}")
                        print(f"Actualizada : {nota[9]}")
            
                    input("\n\n[ ! ] ENTER para continuar...\n")
            
                    conn.close()
            
                else:
                    conn.close()

                    print("\n\n[ ! ] No hay nada que mostrar")
                    input("\n[ ! ] ENTER para continuar...\n")

            
            except ValueError:
                conn.close()

                print("\n[ ! ] Debes digitar un número entero")
                input("\n[ ! ] ENTER para continuar...\n")


        # Buscar por Categoría

        elif opcion == "2":

            print("\n\nCATEGORÍAS:")
            print("\n  [ 1 ] Programación")
            print("  [ 2 ] Estudios")
            print("  [ 3 ] Proyectos")
            print("  [ 4 ] Personal")
            print("  [ 5 ] Ideas")
    
            print("\n  [ 0 ] Cancelar")
    
            opcion = input("\n[ + ] Selecciona una opción: ")

            # Programación
            if opcion == "1":

                conn = conectar_db()
                cursor = conn.cursor()

                resultado = cursor.execute("SELECT * FROM notas WHERE categoria = ? AND papelera = 0", ("Programación",)).fetchall()

                if resultado:
                    print("")

                    limpiar_pantalla()

                    print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")
            
                    print("""\n\t          [ + ]  B U S C A R  N O T A S  [ + ]""")

                    print("\n\nCATEGORÍA: Programación")

                    for nota in resultado:
                        print(f"\n\nID          : {nota[0]}")
                        print(f"Título      : {nota[1]}")
                        print(f"Contenido   : {nota[2]}")
                        print(f"Categoría   : {nota[3]}")
                        print(f"Prioridad   : {nota[4]}")
                        print(f"Estado      : {nota[5]}")
                        print(f"Creada      : {nota[8]}")
                        print(f"Actualizada : {nota[9]}")
            
                    input("\n\n[ ! ] ENTER para continuar...\n")
            
                    conn.close()
            
                else:
                    conn.close()

                    print("\n\n[ ! ] No hay nada que mostrar")
                    input("\n[ ! ] ENTER para continuar...\n")

            # Estudios
            elif opcion == "2":

                conn = conectar_db()
                cursor = conn.cursor()

                resultado = cursor.execute("SELECT * FROM notas WHERE categoria = ? AND papelera = 0", ("Estudios",)).fetchall()

                if resultado:
                    print("")

                    limpiar_pantalla()
                    
                    print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")
            
                    print("""\n\t          [ + ]  B U S C A R  N O T A S  [ + ]""")

                    print("\n\nCATEGORÍA: Estudios")
                    
                    for nota in resultado:
                        print(f"\n\nID          : {nota[0]}")
                        print(f"Título      : {nota[1]}")
                        print(f"Contenido   : {nota[2]}")
                        print(f"Categoría   : {nota[3]}")
                        print(f"Prioridad   : {nota[4]}")
                        print(f"Estado      : {nota[5]}")
                        print(f"Creada      : {nota[8]}")
                        print(f"Actualizada : {nota[9]}")
            
                    input("\n\n[ ! ] ENTER para continuar...\n")
            
                    conn.close()
            
                else:
                    conn.close()

                    print("\n\n[ ! ] No hay nada que mostrar")
                    input("\n[ ! ] ENTER para continuar...\n")


            # Proyectos
            elif opcion == "3":

                conn = conectar_db()
                cursor = conn.cursor()

                resultado = cursor.execute("SELECT * FROM notas WHERE categoria = ? AND papelera = 0", ("Proyectos",)).fetchall()

                if resultado:
                    print("")

                    limpiar_pantalla()
                    
                    print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")
            
                    print("""\n\t          [ + ]  B U S C A R  N O T A S  [ + ]""")

                    print("\n\nCATEGORÍA: Proyectos")
                    
                    for nota in resultado:
                        print(f"\n\nID          : {nota[0]}")
                        print(f"Título      : {nota[1]}")
                        print(f"Contenido   : {nota[2]}")
                        print(f"Categoría   : {nota[3]}")
                        print(f"Prioridad   : {nota[4]}")
                        print(f"Estado      : {nota[5]}")
                        print(f"Creada      : {nota[8]}")
                        print(f"Actualizada : {nota[9]}")
            
                    input("\n\n[ ! ] ENTER para continuar...\n")
            
                    conn.close()
            
                else:
                    conn.close()

                    print("\n\n[ ! ] No hay nada que mostrar")
                    input("\n[ ! ] ENTER para continuar...\n")

            # Personal
            elif opcion == "4":

                conn = conectar_db()
                cursor = conn.cursor()

                resultado = cursor.execute("SELECT * FROM notas WHERE categoria = ? AND papelera = 0", ("Personal",)).fetchall()

                if resultado:
                    print("")

                    limpiar_pantalla()
                    
                    print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")
            
                    print("""\n\t          [ + ]  B U S C A R  N O T A S  [ + ]""")

                    print("\n\nCATEGORÍA: Personal")

                    for nota in resultado:
                        print(f"\n\nID          : {nota[0]}")
                        print(f"Título      : {nota[1]}")
                        print(f"Contenido   : {nota[2]}")
                        print(f"Categoría   : {nota[3]}")
                        print(f"Prioridad   : {nota[4]}")
                        print(f"Estado      : {nota[5]}")
                        print(f"Creada      : {nota[8]}")
                        print(f"Actualizada : {nota[9]}")
            
                    input("\n\n[ ! ] ENTER para continuar...\n")
            
                    conn.close()
            
                else:
                    conn.close()

                    print("\n\n[ ! ] No hay nada que mostrar")
                    input("\n[ ! ] ENTER para continuar...\n")

            # Ideas
            elif opcion == "5":

                conn = conectar_db()
                cursor = conn.cursor()

                resultado = cursor.execute("SELECT * FROM notas WHERE categoria = ? AND papelera = 0", ("Ideas",)).fetchall()

                if resultado:
                    print("")

                    limpiar_pantalla()
                    
                    print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")
            
                    print("""\n\t          [ + ]  B U S C A R  N O T A S  [ + ]""")

                    print("\n\nCATEGORÍA: Ideas")
                    
                    for nota in resultado:
                        print(f"\n\nID          : {nota[0]}")
                        print(f"Título      : {nota[1]}")
                        print(f"Contenido   : {nota[2]}")
                        print(f"Categoría   : {nota[3]}")
                        print(f"Prioridad   : {nota[4]}")
                        print(f"Estado      : {nota[5]}")
                        print(f"Creada      : {nota[8]}")
                        print(f"Actualizada : {nota[9]}")
            
                    input("\n\n[ ! ] ENTER para continuar...\n")
            
                    conn.close()
            
                else:
                    conn.close()

                    print("\n\n[ ! ] No hay nada que mostrar")
                    input("\n[ ! ] ENTER para continuar...\n")


            # Volver
            elif opcion == "0":
                pass


            else:
                conn.close()

                print("\n\n[ ! ] Esa opción no existe")
                input("\n[ ! ] ENTER para continuar...\n")


        # Buscar por Prioridad

        elif opcion == "3":
            limpiar_pantalla()
                                
            print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")
        
            print("""\n\t          [ + ]  B U S C A R  N O T A S  [ + ]""")

            print("\n\nPRIORIDAD:")
            print("\n  [ 1 ] Alta")
            print("  [ 2 ] Media")
            print("  [ 3 ] Baja")
    
            print("\n  [ 0 ] Cancelar")
    
            opcion = input("\n[ + ] Selecciona una opción: ")


            # Alta
            if opcion == "1":
                conn = conectar_db()
                cursor = conn.cursor()

                resultado = cursor.execute("SELECT * FROM notas WHERE prioridad = ? AND papelera = 0", ("Alta",)).fetchall()

                if resultado:
                    print("")

                    limpiar_pantalla()
                    
                    print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")
            
                    print("""\n\t          [ + ]  B U S C A R  N O T A S  [ + ]""")

                    print("\n\nPRIORIDAD: Alta")

                    for nota in resultado:
                        print(f"\n\nID          : {nota[0]}")
                        print(f"Título      : {nota[1]}")
                        print(f"Contenido   : {nota[2]}")
                        print(f"Categoría   : {nota[3]}")
                        print(f"Prioridad   : {nota[4]}")
                        print(f"Estado      : {nota[5]}")
                        print(f"Creada      : {nota[8]}")
                        print(f"Actualizada : {nota[9]}")
            
                    input("\n\n[ ! ] ENTER para continuar...\n")
            
                    conn.close()
                    
            
                else:
                    conn.close()

                    print("\n\n[ ! ] No hay nada que mostrar")
                    input("\n[ ! ] ENTER para continuar...\n")


            # Media

            elif opcion == "2":
                conn = conectar_db()
                cursor = conn.cursor()

                resultado = cursor.execute("SELECT * FROM notas WHERE prioridad = ? AND papelera = 0", ("Media",)).fetchall()

                if resultado:
                    print("")

                    limpiar_pantalla()
                    
                    print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")
            
                    print("""\n\t          [ + ]  B U S C A R  N O T A S  [ + ]""")

                    print("\n\nPRIORIDAD: Media")

                    for nota in resultado:
                        print(f"\n\nID          : {nota[0]}")
                        print(f"Título      : {nota[1]}")
                        print(f"Contenido   : {nota[2]}")
                        print(f"Categoría   : {nota[3]}")
                        print(f"Prioridad   : {nota[4]}")
                        print(f"Estado      : {nota[5]}")
                        print(f"Creada      : {nota[8]}")
                        print(f"Actualizada : {nota[9]}")
            
                    input("\n\n[ ! ] ENTER para continuar...\n")
            
                    conn.close()
                    
            
                else:
                    conn.close()

                    print("\n\n[ ! ] No hay nada que mostrar")
                    input("\n[ ! ] ENTER para continuar...\n")


            # Baja
            
            elif opcion == "3":
                conn = conectar_db()
                cursor = conn.cursor()

                resultado = cursor.execute("SELECT * FROM notas WHERE prioridad = ? AND papelera = 0", ("Baja",)).fetchall()

                if resultado:
                    print("")

                    limpiar_pantalla()
                    
                    print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")
            
                    print("""\n\t          [ + ]  B U S C A R  N O T A S  [ + ]""")

                    print("\n\nPRIORIDAD: Baja")

                    for nota in resultado:
                        print(f"\n\nID          : {nota[0]}")
                        print(f"Título      : {nota[1]}")
                        print(f"Contenido   : {nota[2]}")
                        print(f"Categoría   : {nota[3]}")
                        print(f"Prioridad   : {nota[4]}")
                        print(f"Estado      : {nota[5]}")
                        print(f"Creada      : {nota[8]}")
                        print(f"Actualizada : {nota[9]}")
            
                    input("\n\n[ ! ] ENTER para continuar...\n")
            
                    conn.close()
                    
            
                else:
                    conn.close()

                    print("\n\n[ ! ] No hay nada que mostrar")
                    input("\n[ ! ] ENTER para continuar...\n")


            # Volver
            elif opcion == "0":
                pass


            else:
                conn.close()

                print("\n\n[ ! ] Esa opción no existe")
                input("\n[ ! ] ENTER para continuar...\n")


        # Buscarpor Estado

        elif opcion == "4":

            limpiar_pantalla()
                                            
            print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")
        
            print("""\n\t          [ + ]  B U S C A R  N O T A S  [ + ]""")

            print("\n\nESTADO:")
            print("\n  [ 1 ] Completada")
            print("  [ 2 ] Pendiente")
    
            print("\n  [ 0 ] Cancelar")
    
            opcion = input("\n[ + ] Selecciona una opción: ")


            # Completada
            
            if opcion == "1":
                conn = conectar_db()
                cursor = conn.cursor()

                resultado = cursor.execute("SELECT * FROM notas WHERE estado = ? AND papelera = 0", ("Completada",)).fetchall()

                if resultado:
                    print("")

                    limpiar_pantalla()
                    
                    print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")
            
                    print("""\n\t          [ + ]  B U S C A R  N O T A S  [ + ]""")

                    print("\n\nESTADO: Completada")

                    for nota in resultado:
                        print(f"\n\nID          : {nota[0]}")
                        print(f"Título      : {nota[1]}")
                        print(f"Contenido   : {nota[2]}")
                        print(f"Categoría   : {nota[3]}")
                        print(f"Prioridad   : {nota[4]}")
                        print(f"Estado      : {nota[5]}")
                        print(f"Creada      : {nota[8]}")
                        print(f"Actualizada : {nota[9]}")
            
                    input("\n\n[ ! ] ENTER para continuar...\n")
            
                    conn.close()
                    
            
                else:
                    conn.close()

                    print("\n\n[ ! ] No hay nada que mostrar")
                    input("\n[ ! ] ENTER para continuar...\n")


            # Pendiente

            elif opcion == "2":
                conn = conectar_db()
                cursor = conn.cursor()

                resultado = cursor.execute("SELECT * FROM notas WHERE estado = ? AND papelera = 0", ("Pendiente",)).fetchall()

                if resultado:
                    print("")

                    limpiar_pantalla()
                    
                    print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")
            
                    print("""\n\t          [ + ]  B U S C A R  N O T A S  [ + ]""")

                    print("\n\nESTADO: Pendiente")

                    for nota in resultado:
                        print(f"\n\nID          : {nota[0]}")
                        print(f"Título      : {nota[1]}")
                        print(f"Contenido   : {nota[2]}")
                        print(f"Categoría   : {nota[3]}")
                        print(f"Prioridad   : {nota[4]}")
                        print(f"Estado      : {nota[5]}")
                        print(f"Creada      : {nota[8]}")
                        print(f"Actualizada : {nota[9]}")
            
                    input("\n\n[ ! ] ENTER para continuar...\n")
            
                    conn.close()
                    
            
                else:
                    conn.close()

                    print("\n\n[ ! ] No hay nada que mostrar")
                    input("\n[ ! ] ENTER para continuar...\n")


            # Volver
            
            elif opcion == "0":
                pass


            else:
                conn.close()

                print("\n\n[ ! ] Esa opción no existe")
                input("\n[ ! ] ENTER para continuar...\n")


        # Buscar por Favoritas
        
        elif opcion == "5":

            limpiar_pantalla()
                                            
            print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")
        
            print("""\n\t          [ + ]  B U S C A R  N O T A S  [ + ]""")

            print("\n\nFAVORITAS:")
            
            conn = conectar_db()
            cursor = conn.cursor()

            resultado = cursor.execute("SELECT * FROM notas WHERE favorita = 1 AND papelera = 0").fetchall()

            if resultado:
                for nota in resultado:
                    print(f"\n\nID          : {nota[0]}")
                    print(f"Título      : {nota[1]}")
                    print(f"Contenido   : {nota[2]}")
                    print(f"Categoría   : {nota[3]}")
                    print(f"Prioridad   : {nota[4]}")
                    print(f"Estado      : {nota[5]}")
                    print(f"Creada      : {nota[8]}")
                    print(f"Actualizada : {nota[9]}")
        
                input("\n\n[ ! ] ENTER para continuar...\n")
        
                conn.close()
                    
            
            else:
                conn.close()

                print("\n\n[ ! ] No hay nada que mostrar")
                input("\n[ ! ] ENTER para continuar...\n")


        # Buscar por Archivadas
                
        elif opcion == "6":

            limpiar_pantalla()
                                            
            print("""
        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")
        
            print("""\n\t          [ + ]  B U S C A R  N O T A S  [ + ]""")

            print("\n\nARCHIVADAS:")
            
            conn = conectar_db()
            cursor = conn.cursor()

            resultado = cursor.execute("SELECT * FROM notas WHERE archivada = 1 AND papelera = 0").fetchall()

            if resultado:
                for nota in resultado:
                    print(f"\n\nID          : {nota[0]}")
                    print(f"Título      : {nota[1]}")
                    print(f"Contenido   : {nota[2]}")
                    print(f"Categoría   : {nota[3]}")
                    print(f"Prioridad   : {nota[4]}")
                    print(f"Estado      : {nota[5]}")
                    print(f"Creada      : {nota[8]}")
                    print(f"Actualizada : {nota[9]}")
        
                input("\n\n[ ! ] ENTER para continuar...\n")
        
                conn.close()
                    
            
            else:
                conn.close()

                print("\n\n[ ! ] No hay nada que mostrar")
                input("\n[ ! ] ENTER para continuar...\n")


        # Volver al Menú principal
        elif opcion == "0":
            break

        