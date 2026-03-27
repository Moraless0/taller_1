from datos import juegos


def add_game(name, score):
    if name in juegos:
        print("El juego ya existe")
        return
    if 0 <= score <= 10:
        if name in juegos:
            print("Juego actualizado correctamente")
        else:
            print("Juego agregado correctamente")
        
        juegos[name] = score
    else:
        print("La puntuación debe estar entre 0 y 10")


def listar_juegos():
    if len(juegos) == 0:
        print("No hay juegos registrados")
        return
    
    print("Lista de juegos:")
    for nombre, nota in juegos.items():
        print(f"{nombre} -> {nota}")


def obtener_top(n):
    lista_juegos = list(juegos.items())
    
    lista_ordenada = sorted(
        lista_juegos,
        key=lambda elemento: elemento[1],
        reverse=True
    )
    
    return lista_ordenada[:n]


def mostrar_top(n):
    top = obtener_top(n)
    
    if len(top) == 0:
        print("No hay juegos para mostrar")
        return
    
    print(f"Top {n} juegos:")
    for juego in top:
        print(juego)