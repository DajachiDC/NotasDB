from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla

from .f_ver_recordatorios import ver_recordatorios
from .f_restaurar_recordatorio import restaurar_recordatorio
from .f_eliminar_recordatorio import eliminar_recordatorio
from .f_vaciar_papelera import vaciar_papelera


# Función para mostrar las notas
def menu_papelera_recordatorios():

    while True:
        limpiar_pantalla()

        print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

        print("""\n     [ + ]  P A P E L E R A   R E C O R D A T O R I O S  [ + ]""")

        
        print("\n\nPAPELERA:")
        print("\n  [ 1 ] Ver recordatorios eliminados")
        print("  [ 2 ] Restaurar recordatorio")
        print("  [ 3 ] Eliminar recordatorio permanentemente")
        print("  [ 4 ] Vaciar papelera")

        print("\n  [ 0 ] Volver")

        opcion = input("\n[ + ] Selecciona una opción: ")

        if opcion == "1":
            ver_recordatorios()

        elif opcion == "2":
            restaurar_recordatorio()

        elif opcion == "3":
            eliminar_recordatorio()

        elif opcion == "4":
            vaciar_papelera()

        elif opcion == "0":
            break