from database.db import conectar_db
from funciones_notas.limpiar import limpiar_pantalla


# Función para mostrar las notas
def crear_recordatorio():
    limpiar_pantalla()

    print("""
    ███╗░░██╗░█████╗░████████╗░█████╗░░██████╗  ██████╗░██████╗░
    ████╗░██║██╔══██╗╚══██╔══╝██╔══██╗██╔════╝  ██╔══██╗██╔══██╗
    ██╔██╗██║██║░░██║░░░██║░░░███████║╚█████╗░  ██║░░██║██████╦╝
    ██║╚████║██║░░██║░░░██║░░░██╔══██║░╚═══██╗  ██║░░██║██╔══██╗
    ██║░╚███║╚█████╔╝░░░██║░░░██║░░██║██████╔╝  ██████╔╝██████╦╝
    ╚═╝░░╚══╝░╚════╝░░░░╚═╝░░░╚═╝░░╚═╝╚═════╝░  ╚═════╝░╚═════╝░""")

    print("""\n\t [ + ]  C R E A R  R E C O R D A T O R I O  [ + ]""")


    conn = conectar_db()
    cursor = conn.cursor()


    titulo = input("\n\n[ + ] Título: ")
    recordatorio = input("\n[ + ] Recordatorio (Ej: 09/08/2026 00:00): ")

    if titulo and recordatorio:

        # Agregar el recordatorio a la base de datos
        cursor.execute("INSERT INTO recordatorios (titulo, recordatorio) VALUES (?, ?)", (titulo, recordatorio))

        conn.commit()
        conn.close()

        print("\n\n[ ! ] El recordatorio se agregó correctamente")
        input("\n[ ! ] ENTER para continuar...\n")

    else:
        conn.close()
        
        print("\n\n[ ! ] Los campos no pueden estar vacíos")
        input("\n[ ! ] ENTER para continuar...\n")