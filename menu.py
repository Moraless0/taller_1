from operaciones import add_game, listar_juegos, mostrar_top
from datos import juegos


def mostrar_separador():
    print("====================================")


def mostrar_menu():
    mostrar_separador()
    print("1. Agregar juego")
    print("2. Listar juegos")
    print("3. Mostrar Top 3")
    print("4. Salir")


while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Ingrese el nombre del juego: ").capitalize()

        if nombre in juegos:
            print("El juego ya existe")
        else:
            try:
                puntuacion = float(input("Ingrese la puntuación del juego (0-10): "))
                add_game(nombre, puntuacion)
            except ValueError:
                print("Puntuación inválida.")
        
    elif opcion == "2":
        listar_juegos()

    elif opcion == "3":
        mostrar_top(3)

    elif opcion == "4":
        print("Saliendo del programa...")
        break

    else:
        print("Opción inválida")