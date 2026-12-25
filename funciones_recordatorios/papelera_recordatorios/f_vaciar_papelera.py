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

    # Mostrar todos los recordatorios eliminados
    eliminados = cursor.execute("SELECT * FROM recordatorios WHERE papelera = 1").fetchall()


    # Mostrar recordatorios
    print("\n\nRECORDATORIOS ELIMINADOS:")
    if eliminados:
        for recordatorio in eliminados:
            print(f"\nID            : {recordatorio[0]}")
            print(f"Título        : {recordatorio[1]}")
            print(f"Recordatorio  : {recordatorio[2]}")
                
        
        print("\n\n[ ! ] Esta acción no se puede deshacer.")
        confirmar = input(f"\n¿Deseas vaciar la papelera?\n\n[ S ] Si\n[ N ] No\n\n[ + ] Selecciona una opción: ").lower()

        if confirmar == "s":
            cursor.execute("DELETE FROM recordatorios WHERE papelera = 1")

            conn.commit()
            conn.close()

            print("\n\n[ ! ] La papelera se vació correctamente")
            input("\n[ ! ] ENTER para continuar...\n")


        elif confirmar == "n":
            conn.close()
            
            print("\n\n[ ! ] Acción cancelada")
            input("\n[ !] ENTER para continuar...\n")
            
            return

        
        else:
            conn.close()

            print("\n\n[ ! ] Esa opción no existe")
            input("\n[ ! ] ENTER para continuar...\n")


    else:
        conn.close()

        print("\n\n[ ! ] No hay recordatorios...")
        input("\n[ ! ] ENTER para continuar...\n")
