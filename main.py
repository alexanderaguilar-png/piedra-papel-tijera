import random

# Juego Piedra, Papel o Tijera

# Bienvenida al jugador
print("Bienvenido al juego Piedra, Papel o Tijera")

# Solicitar el nombre del jugador
nombre = input("Ingrese su nombre: ")

# Inicializar los contadores
victorias = 0
derrotas = 0
empates = 0

# Bucle principal del juego
continuar = "s"

while continuar == "s":

    # Validar la opción del jugador
    while True:
        print("\nSeleccione una opción:")
        print("1. Piedra")
        print("2. Papel")
        print("3. Tijera")

        jugador = input("Ingrese su opción: ")

        if jugador == "1" or jugador == "2" or jugador == "3":
            break
        else:
            print("Opción inválida. Intente nuevamente.")

    # Generar la elección de la computadora
    computadora = random.randint(1, 3)
    jugador = int(jugador)

    print("La computadora eligió:", computadora)

    # Determinar el resultado de la partida
    if jugador == computadora:
        resultado = "Empate"
    elif jugador == 1 and computadora == 3:
        resultado = "Victoria"
    elif jugador == 2 and computadora == 1:
        resultado = "Victoria"
    elif jugador == 3 and computadora == 2:
        resultado = "Victoria"
    else:
        resultado = "Derrota"

    # Actualizar los contadores
    if resultado == "Victoria":
        victorias = victorias + 1
    elif resultado == "Derrota":
        derrotas = derrotas + 1
    else:
        empates = empates + 1

    # Mostrar el resultado
    print("Resultado:", resultado)

    # Validar si el jugador desea continuar
    while True:
        continuar = input("\n¿Desea continuar jugando? (s/n): ")

        if continuar == "s" or continuar == "n":
            break
        else:
            print("Respuesta inválida. Ingrese s o n.")

            # Mostrar las estadísticas finales
total = victorias + derrotas + empates

print("\n===== ESTADÍSTICAS FINALES =====")
print("Jugador:", nombre)
print("Partidas jugadas:", total)
print("Victorias:", victorias)
print("Derrotas:", derrotas)
print("Empates:", empates)

print("\nGracias por jugar,", nombre)