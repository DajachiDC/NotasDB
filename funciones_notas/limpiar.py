from os import system, name

# Función para limpiar la pantalla
def limpiar_pantalla():
    system("cls" if name == "nt" else "clear")