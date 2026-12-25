from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla

from funciones_papelera.f_ver_notas import ver_notas
from funciones_papelera.f_restaurar_nota import restaurar_nota
from funciones_papelera.f_eliminar_nota import eliminar_nota
from funciones_papelera.f_vaciar_papelera import vaciar_papelera


# Función para mostrar las notas
def menu_papelera():

    while True:
        limpiar_pantalla()

        print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

        print("""\n\t           [ + ]  P A P E L E R A  [ + ]""")

        
        print("\n\nPAPELERA:")
        print("\n  [ 1 ] Ver notas eliminadas")
        print("  [ 2 ] Restaurar nota")
        print("  [ 3 ] Eliminar nota permanentemente")
        print("  [ 4 ] Vaciar papelera")

        print("\n  [ 0 ] Volver")

        opcion = input("\n[ + ] Selecciona una opción: ")

        if opcion == "1":
            ver_notas()

        elif opcion == "2":
            restaurar_nota()

        elif opcion == "3":
            eliminar_nota()

        elif opcion == "4":
            vaciar_papelera()

        elif opcion == "0":
            break