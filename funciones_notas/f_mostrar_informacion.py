from database.db import conectar_db
from database.db import obtener_nombre_archivo
from funciones_notas.limpiar import limpiar_pantalla


# Función para mostrar las notas
def mostrar_informacion():
    limpiar_pantalla()

    print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

    print("""\n\t    [ + ]  I N F O R M A C I Ó N  [ + ]""")

    
    print("\n\nINFORMACIÓN DE LA BASE DE DATOS:")
    print(f"\nBase de Datos: {obtener_nombre_archivo()}")
    print("\nCopia el archivo de respaldo ubicado en la carpeta 'backups'\n en la carpeta 'database' para restaurar la base de datos.")

    input("\n\n[ ! ] ENTER para continuar...\n")