#declaramos nuestras constantes que vendrian a ser los personajes, la salida, las paredes del laberinto y los espacios vacios dentro del mismo
vacio = '.'
pared = '#'
gato = 'G'
raton = 'R'
salida = 'S'

laberinto_texto = """
###############
#R....#.......#
#.##.#.####.#.#
#.#..#......#.#
#.#.##.###....#
#.#........#..#
#.#.###..#.#..#
#....#..#...G.#
###########S###
"""
#limpiamos espacios invisibles y cortamos el texto de la constante laberinto en una lista, donde cada elemento es una fila del laberinto
lineas = laberinto_texto.strip().splitlines()
#hacemos de cada fila de texto una lista de caracteres
tablero = [list(fila) for fila in lineas]

#buscamos linea por linea la posicion de los personajes y la salida
def buscar_posicion(simbolo, tablero):
    #recorremos fila por fila
    for f, fila in enumerate(tablero):
        #recorremos columna por columna
        for c, casilla in enumerate(fila):
            #recorremos columna por columna
            if casilla == simbolo:
                #devolvemos la posicion exacta como una tupla
                return (f, c)
    return None  #si recorre todo y no encuentra simbolo

#buscamos los movimientos posibles que puede hacer cada personaje
def obtener_movimientos_validos(posicion, tablero):
    #desarmamos la posicion actual
    f, c = posicion
    #creamos una lista donde guardaremos todos los movimientos validos
    movimientos = []

    #definimos las 4 posibles direcciones a las que se puede mover cada personaje
    direcciones = [
        (-1, 0),  # arriba
        (1, 0),   # abajo
        (0, -1),  # izquierda
        (0, 1),   # derecha
    ]
    #recorremos cada direccion posible
    for df, dc in direcciones:
        #calculamos la nueva posible posicion
        nf = f + df
        nc = c + dc

        #hacemos un primer chequeo que verifica que no nos salgamos del tablero
        if 0 <= nf < len(tablero) and 0 <= nc < len(tablero[0]):
            #el segundo chequeo consiste en que no es posible pisar o pasar encima de una pared
            if tablero[nf][nc] != pared:
                #si ambos chequeos pasan guardamos ese movimiento como valido
                movimientos.append((nf, nc))

    return movimientos      #devuelve lista de tuplas, pero si no hay movimiento valido devuelve []

#mostramos el tablero de forma ordenada
def imprimir_tablero(tab):
    print()
    #recorremos cada fila del tablero
    for fila in tab:
        #mostramos la lista del tablero en un texto unido por espacios
        print(" ".join(fila))
    print()

#sacamos un puntaje numerico que representa el estado del tablero para saber si favorece a un personaje u otro para el minimax
def evaluar_estado(tab):
    #obtenemos la posicion de los personajes y de la salida
    pos_raton = buscar_posicion(raton, tab)
    pos_gato = buscar_posicion(gato, tab)
    pos_salida = buscar_posicion(salida, tab)

    #si algun personaje falta o hay algun error en el tablero devuelve terminamos el juego
    if pos_raton is None or pos_gato is None or pos_salida is None:
        return 0

    #definimos con un puntaje numerico la victoria del raton
    if pos_raton == pos_salida:
        return 1000                 #raton llego a la salida
    #definimos con un puntaje numerico la victoria del gato
    if pos_raton == pos_gato:
        return -1000                #gato atrapo al raton

    #calculamos la distancia entre el raton y el gato
    dist_gato = abs(pos_raton[0] - pos_gato[0]) + abs(pos_raton[1] - pos_gato[1])
    #calculamos la distancia del raton con respecto a la salida
    dist_salida = abs(pos_raton[0] - pos_salida[0]) + abs(pos_raton[1] - pos_salida[1])

    #calculamos el puntaje numerico que define el estado de la partida, si el puntaje va subiendo(ventaja del raton), si puntaje va bajando(ventaja del gato)
    puntaje = dist_gato - dist_salida
    return puntaje

#creamos una copia real independiente del tablero original
def copiar_tablero(tab):
    #recorremos todas las filas del tablero original y las copiamos en una lista nueva
    return [fila.copy() for fila in tab]

#movemos uns de los personajes de una posicion a otra dentro de la copia del tablero
def simular_movimiento(tab, pos_actual, pos_nueva, simbolo):
    f, c = pos_actual
    nf, nc = pos_nueva
    tab[f][c] = vacio
    tab[nf][nc] = simbolo
    return tab

#creamos la funcion del MINIMAX donde dos jugadores compiten, uno maximiza el puntaje otro minimiza, el minimax imagina futuros tableros, los evalua y elige el mejor movimiento posible
def minimax(tab, profundidad, turno_raton):
    #calculamos el puntaje actual del tablero
    puntaje_actual = evaluar_estado(tab)

    #el minimax detiene su imaginacion si llega al limite de profundidad o si alguien gano
    if profundidad == 0 or abs(puntaje_actual) == 1000:
        return puntaje_actual

    #turno del raton (maximiza)
    if turno_raton:
        #buscamos al raton
        pos_r = buscar_posicion(raton, tab)
        if pos_r is None:
            return puntaje_actual

        #calculamos sus movimientos posibles
        movimientos = obtener_movimientos_validos(pos_r, tab)
        if not movimientos:
            return puntaje_actual

        #creamos una variable donde guardamos el mejor puntaje
        mejor_valor = -999999

        #probamos cada movimiento posible
        for mov in movimientos:
            #el raton se mueve en una copia del tablero
            copia = copiar_tablero(tab)
            simular_movimiento(copia, pos_r, mov, raton)
            
            #movimiento del gato en ese tablero
            valor = minimax(copia, profundidad - 1, False)

            #compara si el movimiento es el mejor
            if valor > mejor_valor:
                mejor_valor = valor

        return mejor_valor                  #devuelve el mejor puntaje

    #turno del gato para conseguir el valor mas bajo(minimiza)
    else:
       #buscamos al gato
        pos_g = buscar_posicion(gato, tab)
        if pos_g is None:
            return puntaje_actual

        #calculamos sus movimientos posibles
        movimientos = obtener_movimientos_validos(pos_g, tab)
        if not movimientos:
            return puntaje_actual

        #creamos una variable donde guardamos el peor puntaje
        peor_valor = 999999

        #probamos todos los movimientos del gato
        for mov in movimientos:
            #el gato se mueve en la copia del tablero
            copia = copiar_tablero(tab)
            simular_movimiento(copia, pos_g, mov, gato)

            #el raton se mueve en ese tablero
            valor = minimax(copia, profundidad - 1, True)

            #el gato elige el valor mas bajo
            if valor < peor_valor:
                peor_valor = valor

        return peor_valor                       #devuelve el puntaje mas bajo

#hacemos que el raton elija el mejor movimiento
def elegir_mejor_movimiento_raton(tab, profundidad):
    #buscamos al raton
    pos_r = buscar_posicion(raton, tab)
    if pos_r is None:
        return None

    #calculamos sus posibles movimientos
    movimientos = obtener_movimientos_validos(pos_r, tab)
    if not movimientos:
        return None

    #creamos variables para guardar los mejores movimientos
    mejor_mov = None
    mejor_valor = -999999

    #recorremos cada movimiento posible
    for mov in movimientos:
        #hacemos una copia del tablero
        copia = copiar_tablero(tab)
        simular_movimiento(copia, pos_r, mov, raton)

        #minimax evalua los movimientos
        valor = minimax(copia, profundidad - 1, False)

        #compara con el mejor movimiento guardado
        if valor > mejor_valor:
            mejor_valor = valor
            mejor_mov = mov

    return mejor_mov                               #devuelve el movimiento ganador

#hacemos que el raton ya se mueva por el tablero real
def mover_raton_minimax(tab, profundidad=3):
    #sacamos la posicion actual del raton
    posicion_raton = buscar_posicion(raton, tab)
    if posicion_raton is None:
        print('No se encontró al ratón en el tablero')
        return

    #minimax calcula el mejor movimiento
    mejor_mov = elegir_mejor_movimiento_raton(tab, profundidad)
    if mejor_mov is None:
        print('El ratón no tiene movimientos válidos')
        return

    #sacamos las posiciones viejas y nuevas luego de cada movimiento
    fila_vieja, columna_vieja = posicion_raton
    fila_nueva, columna_nueva = mejor_mov

    #si el raton colisiona o coincide posicion con el gato termina el juego
    if tab[fila_nueva][columna_nueva] == gato:
        print('¡El gato atrapó al ratón!')
        return 'FIN'

    #se actualiza el tablero y las posiciones
    tab[fila_vieja][columna_vieja] = vacio
    tab[fila_nueva][columna_nueva] = raton

#hacemos que el gato pueda ser controlado por el usuario a su gusto
def movimiento_gato_usuario(tab):
    #sacamos posicion del gato
    posicion_gato = buscar_posicion(gato, tab)
    if posicion_gato is None:
        print('No se encontró al gato en el tablero')
        return
    
    #guardamos la posicion conseguida del gato
    fila_gato, columna_gato = posicion_gato

    #pedimos al usuario que ingrese por teclado el movimiento que quiere realizar
    while True:
        movimiento = input('Mover Gato (W=arriba, S=abajo, A=izquierda, D=derecha): ')
        movimiento = movimiento.strip().upper()

        #convertimos lo ingresado del usuario en un desplazamiento por el tablero
        if movimiento == 'W':
            df, dc = -1, 0
        elif movimiento == 'S':
            df, dc = 1, 0
        elif movimiento == 'A':
            df, dc = 0, -1
        elif movimiento == 'D':
            df, dc = 0, 1
        #si lo ingresado no esta dentro de los valores permitidos vuelve a pedir que ingrese uno valido
        else:
            print('Tecla no válida. Usa W, A, S o D.')
            continue
        
        #calculamos la nueva posicion del gato
        nf = fila_gato + df
        nc = columna_gato + dc

        #condicionamos los limites del tablero por donde el gato se puede mover
        #condicionamos para que no se salga del tablero
        if not (0 <= nf < len(tab) and 0 <= nc < len(tab[0])):
            print('Ese movimiento saca al gato del tablero.')
            continue
        
        #las paredes frenan el movimiento del gato en esa direccion
        if tab[nf][nc] == pared:
            print('Hay una pared ahí.')
            continue
        
        #el gato no puede usar la salida para salirse del talbero, debe atrapar al raton
        if tab[nf][nc] == salida:
            print('Esa es la salida, ve a atrapar al ratón primero.')
            continue
        
        #si su posicion coincide con la del raton lo atrapa y gana la partida
        if tab[nf][nc] == raton:
            print('¡El gato atrapó al ratón!')
            return 'FIN'

        #el movimiento del gato que vacia su antigua posicion y ocupa su nueva posicion
        tab[fila_gato][columna_gato] = vacio
        tab[nf][nc] = gato

        #actualizamos la nueva posicion del gato
        fila_gato, columna_gato = nf, nc
        break

#iniciamos el juego condicionando la cantidad de turnos
def juego(tab, turnos_max=50):
    #buscamos la salida, y si no hay el juego se termina
    pos_salida = buscar_posicion(salida, tab)
    if pos_salida is None:
        print('No se encontró la salida en el tablero')
        return

    #hacemos el bucle de turnos donde definimos cada vuelta dependiendo del maximo de turnos
    for turno in range(turnos_max):
        print(f"\n=== TURNO {turno + 1} ===")

        #comienza el turno del raton que piensa con el MINIMAX y se mueve 
        resultado = mover_raton_minimax(tab, profundidad=3)
        #si cae sobre el gato
        if resultado == 'FIN':
            return  #el gato lo atrapo durante el movimiento del raton y termina el juego

        #mostramos como quedo el tablero y actualizamos las posiciones del los personajes
        imprimir_tablero(tab)
        pos_r = buscar_posicion(raton, tab)
        pos_g = buscar_posicion(gato, tab)

        #chequeamos si los personajes se encuentran en el tablero, en caso contrario se termina la partida
        if pos_r is None:
            print("Algo raro pasó, falta el ratón")
            return
        if pos_g is None:
            print("Algo raro pasó, falta el gato")
            return

        #si la posicion del raton coincide con la salida, gana la partida
        if pos_r == pos_salida:
            print('¡El ratón llegó a la salida y escapó!')
            return

        #si la posicion del raton y del gato coinciden, el gato gana la partida
        if pos_r == pos_g:
            print("¡El gato atrapó al ratón!")
            return

        #pide al usuario mover al gato por teclado W/A/S/D
        #si pisa al raton termina la partida FIN
        resultado = movimiento_gato_usuario(tab)
        if resultado == 'FIN':
            return

        #mostramos el tablero y revisamos si al final del turno ambos personajes comparten casilla, si lo hacen gana el gato
        imprimir_tablero(tab)

        pos_r = buscar_posicion(raton, tab)
        pos_g = buscar_posicion(gato, tab)

        if pos_r == pos_g:
            print("¡El gato atrapó al ratón!")
            return

    #si se acaban los turnos y el gato no lo atrapa, el raton sobrevive
    print("Se acabaron los turnos. El ratón sobrevivió.")


#nuestro MAIN, imprimimos el tablero inicial y arranca el juego
imprimir_tablero(tablero)
juego(tablero)

#mostramos el puntaje del estado final del tablero
print('Puntaje del estado final:', evaluar_estado(tablero))