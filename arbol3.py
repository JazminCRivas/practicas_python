import os
import time
import winsound
import threading

 #Música de Navidad usando tonos
def musica_navidad():
    melodía = [
        (659, 250), (659, 250), (659, 500),
        (659, 250), (659, 250), (659, 500),
        (659, 250), (784, 250), (523, 250), (587, 250), (659, 700),
        (700, 250), (700, 250), (700, 500),
        (700, 250), (659, 250), (659, 500),
        (659, 250), (587, 250), (587, 250), (659, 250), (587, 700)
    ]

    while True:
        for nota, duracion in melodía:
            winsound.Beep(nota, duracion)

# limpiar la pantallaa
def limpiar_consola():
    os.system('cls' if os.name == 'nt' else 'clear')

# arbol moviendose
def mostrar_arbol(turno):

    arbol = [
        "        ★",
        "        *",
        "       ***",
        "      **o**",
        "     **+***o",
        "    ***@***+*",
        "   **o****+***",
        "  ****+***o****",
        " ********@******",
        "      ***",
        "      ***",
        "  [🎁]   [🎁]   [🎁]"
    ]

    # Paleta ordenada de colores
    colores = [
        "\033[31m",  # rojo
        "\033[32m",  # verde
        "\033[33m",  # amarillo
        "\033[34m",  # azul
        "\033[35m",  # violeta
        "\033[36m"   # cyan
    ]

    # Recorremos cada línea del árbol
    for i, linea in enumerate(arbol):

        # Color de esta línea basado en el turno
        color_de_linea = colores[(i + turno) % len(colores)]

        for char in linea:

            # Estrella siempre amarilla
            if char == "★":
                print("\033[93m" + char, end="")
                continue

            # Decoraciones usan el color de la fila
            if char in ["*", "o", "+", "@"]:
                print(color_de_linea + char, end="")
            else:
                print("\033[0m" + char, end="")

        print("\033[0m")  # reset

#  Programa principal 
def main():
    hilo_musica = threading.Thread(target=musica_navidad, daemon=True)
    hilo_musica.start()

    turno = 0
    while True:
        limpiar_consola()
        mostrar_arbol(turno)
        turno += 1      # Avanza el color
        time.sleep(0.4) # Velocidad del efecto

main()
