
from database.db import conectar_db

from database.db import crear_tabla_notas
from funciones_notas.limpiar import limpiar_pantalla
from funciones_notas.f_crear_nota import crear_nota
from funciones_notas.f_mostrar_notas import mostrar_notas
from funciones_notas.f_buscar_notas import buscar_notas
from funciones_notas.f_actualizar_nota import actualizar_nota
from funciones_notas.f_eliminar_nota import eliminar_nota
from funciones_notas.f_marcar_favorita import marcar_favorita
from funciones_notas.f_desmarcar_favorita import desmarcar_favorita
from funciones_notas.f_marcar_completada import marcar_completada
from funciones_notas.f_marcar_pendiente import marcar_pendiente
from funciones_notas.f_archivar_nota import archivar_nota
from funciones_notas.f_desarchivar_nota import desarchivar_nota
from funciones_notas.f_mostrar_favoritas import mostrar_favoritas
from funciones_notas.f_mostrar_archivadas import mostrar_archivadas
from funciones_notas.f_mostrar_categorias import mostrar_categorias
from funciones_notas.f_mostrar_estadisticas import mostrar_estadisticas
from funciones_notas.f_exportar_notas import exportar_notas
from funciones_notas.f_crear_copia import crear_copia

from funciones_recordatorios.crear import crear_recordatorio
from funciones_recordatorios.ver import ver_recordatorios
from funciones_recordatorios.editar import editar_recordatorio
from funciones_recordatorios.eliminar import eliminar_recordatorio

from funciones_notas.f_mostrar_informacion import mostrar_informacion

from funciones_papelera.papelera import menu_papelera

from funciones_recordatorios.papelera_recordatorios.papelera_recordatorios import menu_papelera_recordatorios


# Menú principal
def menu():

    crear_tabla_notas()
    
    conn = conectar_db()
    cursor = conn.cursor()
    
    
    limpiar_pantalla()
    
    print("""        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

    print("""\n\t         [ + ]  C O D E  B Y  D A J A C H I  [ + ]""")

    print("\n                         ¡Bienvenido a NOTAS DB!")
    
    # Mostrar al iniciar si hay recordatorios
    recordatorios = cursor.execute("SELECT * FROM recordatorios WHERE papelera = 0").fetchall()

    if recordatorios:
        print("\n\nTUS RECORDATORIOS:")

        for recordatorio in recordatorios:
            print(f"\nID: {recordatorio[0]}")
            print(f"Título: {recordatorio[1]}")
            print(f"Recordatorio: {recordatorio[2]}")

        input("\n\n[ ! ] ENTER para continuar...\n")
                
        
    # Bucle principal
    while True:

        # Total de notas
        total_notas = len(cursor.execute("SELECT * FROM notas WHERE archivada = 0 AND papelera = 0").fetchall())

        # Completadas
        completadas = len(cursor.execute("SELECT * FROM notas WHERE estado = 'Completada' AND papelera = 0").fetchall())

        # Pendientes
        pendientes = len(cursor.execute("SELECT * FROM notas WHERE estado = 'Pendiente' AND papelera = 0").fetchall())

        # Favoritas
        favoritas = len(cursor.execute("SELECT * FROM notas WHERE favorita = 1 AND papelera = 0").fetchall())

        # Archivadas
        archivadas = len(cursor.execute("SELECT * FROM notas WHERE archivada = 1 AND papelera = 0").fetchall())

        limpiar_pantalla()

        print("""        ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
        ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
        ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
        ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
        ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
        ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

        print("""\n\t         [ + ]  C O D E  B Y  D A J A C H I  [ + ]""")

        print("\n                         ¡Bienvenido a NOTAS DB!")

        print(f"""
------------------------------------------------------------------------
NOTAS:                       |    ESTADO:                              |  
                             |                                         |
[ 1 ] Crear nota             |    [ 6 ] Marcar como favorita           |
[ 2 ] Mostrar notas          |    [ 7 ] Desmarcar favorita             |
[ 3 ] Buscar notas           |    -----------------                    |
[ 4 ] Actualizar nota        |    [ 8 ] Marcar como completada         |
[ 5 ] Eliminar nota          |    [ 9 ] Marcar como pendiente          |
                             |    -----------------                    |
                             |    [ 10 ] Archivar nota                 |
                             |    [ 11 ] Desarchivar nota              |
------------------------------------------------------------------------
ORGANIZACIÓN:                |    HERRAMIENTAS:                        |
                             |                                         |
[ 12 ] Favoritas             |    [ 16 ] Estadísticas                  |
[ 13 ] Archivadas            |    [ 17 ] Exportar                      |
[ 14 ] Categorías            |    [ 18 ] Backup                        |
[ 15 ] Papelera              |                                         |
------------------------------------------------------------------------
RECORDATORIOS:               |    SISTEMA:                             |
                             |                                         |
[ 19 ] Crear recordatorio    |    [ 24 ] Información                   |
[ 20 ] Ver recordatorios     |                                         |
[ 21 ] Editar recordatorio   |                                         |
[ 22 ] Eliminar recordatorio |                                         |
[ 23 ] Papelera              |                                         |
------------------------------------------------------------------------

INFO RÁPIDA:

Total de notas: {total_notas}  | Pendientes: {pendientes}  | Completadas: {completadas}  | Favoritas: {favoritas}                                 
""")

        opcion = input("\n[ + ] Selecciona una opción (0): ")

        if opcion == "0":
            break

        elif opcion == "1":
            crear_nota()

        elif opcion == "2":
            mostrar_notas()

        elif opcion == "3":
            buscar_notas()

        elif opcion == "4":
            actualizar_nota()

        elif opcion == "5":
            eliminar_nota()

        elif opcion == "6":
            marcar_favorita()
        
        elif opcion == "7":
            desmarcar_favorita()

        elif opcion == "8":
            marcar_completada()
        
        elif opcion == "9":
            marcar_pendiente()

        elif opcion == "10":
            archivar_nota()

        elif opcion == "11":
            desarchivar_nota()

        elif opcion == "12":
            mostrar_favoritas()

        elif opcion == "13":
            mostrar_archivadas()

        elif opcion == "14":
            mostrar_categorias()

        elif opcion == "15":
            menu_papelera()

        elif opcion == "16":
            mostrar_estadisticas()

        elif opcion == "17":
            exportar_notas()

        elif opcion == "18":
            crear_copia()

        elif opcion == "19":
            crear_recordatorio()

        elif opcion == "20":
            ver_recordatorios()

        elif opcion == "21":
            editar_recordatorio()

        elif opcion == "22":
            eliminar_recordatorio()

        elif opcion == "23":
            menu_papelera_recordatorios()

        elif opcion == "24":
            mostrar_informacion()

menu()