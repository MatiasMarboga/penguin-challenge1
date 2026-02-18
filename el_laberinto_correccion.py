VACIO = '.'     #definimos nuestras constantes y el tablero
PARED = '#'
GATO = 'G'
RATON = 'R'
SALIDA = 'S'

LABERINTO_TEXTO = """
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

lineas = LABERINTO_TEXTO.strip().splitlines()      #cada fila, dibujo, un string indenpendiente; .strip(limpia y borra espacios invisibles inicio y fin); .splitlines(corta texto, lista, elementos, fila del laberinto)
tablero = [list(fila) for fila in lineas]     #lista de forma compacta; cada string en lista de caracteres; tablero, matriz(lista de listas), trabajar en coordenadas

def buscar_posicion(simbolo, tab):    #buscamos simbolos en el tablero y sacamos posicion(fila, columna)
    for f, fila in enumerate(tab):    #recorre fila por fila, enumerate(numero de fila y fila(lista de caracteres en fila))
        for c, casilla in enumerate(fila):   #recorremos columnas en fila, enumerate(numero de columna y caracter en esa celda)
            if casilla == simbolo:   #comparamos cada celda con el simbolo que buscamos
                return (f, c)      #sacamos posicion como una tupla
    return None     #si no encuentra nada


def obtener_movimientos_validos(posicion, tab): #sacamos posibles movimientos de los personajes(gato, raton)
    f, c = posicion     #descomponemos posicion actual
    movimientos = []    #lista vacia donde guardamos movimientos posibles
    for df, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:   #direcciones y desplazamientos posibles
        nf, nc = f + df, c + dc       #calculamos nueva posicion(fila, columna) despues del movimiento
        if 0 <= nf < len(tab) and 0 <= nc < len(tab[0]):    #limitamos movimientos a dentro del tablero y validamos o no; len(tab) numero de fila; len(tab[0]) numero de columna 
            if tab[nf][nc] != PARED:      #tampoco la casilla donde se mueve puede ser una pared
                movimientos.append((nf, nc))   #si pasa doble validacion el movimiento se guarda como tupla(lista, columna)
    return movimientos    #devuelve la lista, osea los movimientos


def imprimir_tablero(tab): 
    print()         #mostramos linea vacia para separar visualmente el tablero del texto anterior
    for fila in tab:    #recorremos cada fila del tablero, si matriz 10x10, este loop recorre 10 veces
        print(" ".join(fila))      #convierte cada lista en un string, separando cada elemento con un espacio
    print()         #otra linea vacia para separar visualmente

def evaluar_estado(tab):        #funcion da numero para minimax evaluar si situacion es buena o mala
    pos_r = buscar_posicion(RATON, tab)     #posicion del raton 
    pos_g = buscar_posicion(GATO, tab)      #posicion del gato
    pos_s = buscar_posicion(SALIDA, tab)    #posicion de la salida

    if pos_r is None or pos_g is None or pos_s is None:     
        return 0            #si ninguno existe, tablero roto(error), devolvemos 0

    if pos_r == pos_s:
        return 100          #si raton llega a la salida, damos 100, situacion perfecta para el raton
    if pos_r == pos_g:
        return -100         #si raton esta sobre el gato, damos -100, situacion perfecta para el gato

    dist_gato = abs(pos_r[0] - pos_g[0]) + abs(pos_r[1] - pos_g[1])     #Distancia manhattan(arriba-abajo-izquierda-derecha); raton con respecto al gato, distancia vertical + distancia horizontal
    dist_salida = abs(pos_r[0] - pos_s[0]) + abs(pos_r[1] - pos_s[1])   #raton con respecto a la salida; este y el de arriba valor absoluto(abs), porque distancia no puede ser negativo

    return dist_gato - dist_salida   #devuelve un puntaje que mientras sea alto, gato lejos y salida cerca; puntaje bajo, gato cerca y salida lejos


def copiar_tablero(tab):    #funcion para copiar tablero
    return [fila.copy() for fila in tab]     #recorre fila por fila del tab, copia independiente de fila, lista nueva con filas copiadas, da tab duplicado


def simular_movimiento(tab, pos_actual, pos_nueva, simbolo): #funcion para jugar en tab duplicado
    f, c = pos_actual       #descomponemos posicion actual
    nf, nc = pos_nueva      #descomponemos posicion objetivo
    tab[f][c] = VACIO       #borramos de posicon actual y dejamos vacio
    tab[nf][nc] = simbolo   #ubicamos en posicion nueva
    return tab              #devuelve tablero modificado

def minimax(tab, profundidad, turno_raton):   #funcion MINIMAX  
    puntaje_actual = evaluar_estado(tab)      #medimos si es bueno/malo el tablero

    #verifica si llega al limite(establecido, para no pensar infinito) de profundidad
    if profundidad == 0 or abs(puntaje_actual) == 100:   #llamado de recursividad(profundidad -1), en 0(compara siempre) termina imaginacion, 100(abs) define una de las dos victorias
        return puntaje_actual  #devuelve puintaje

    if turno_raton:  #raton busca maximizar puntaje
        pos_r = buscar_posicion(RATON, tab)   #buscamos al raton
        if pos_r is None:                     #si no esta
            return puntaje_actual             #devolvemos el puntaje que habia

        movimientos = obtener_movimientos_validos(pos_r, tab)      #sacamos movimientos del raton
        if not movimientos:                                        #si no puede moverse
            return puntaje_actual                                  #devolvemos puntaje que habia

        mejor_valor = -101                   #raton busca mejor valor posible, lo mas positivo
        for mov in movimientos:                        #en cada movimiento
            copia = copiar_tablero(tab)                #copiamos el tab
            simular_movimiento(copia, pos_r, mov, RATON)    #movemos raton en esa copia
            valor = minimax(copia, profundidad - 1, False)  #call MINIMAX; turno G;(tab simulado,profundidad-1(-1 p/ no pensar ∞)(turno futuro)(arbol de decisiones), False(llamada recursiva)(mueve el gato)(MINI))
            if valor > mejor_valor:   #en movimientos queremos el mayor puntaje p/ raton 
                mejor_valor = valor   #si coinciden
        return mejor_valor            #devolvemos movimiento con mejor puntaje
    else:            #jugada gato, minimizar puntaje
        pos_g = buscar_posicion(GATO, tab)      #buscamos al gato
        if pos_g is None:                       #si no esta 
            return puntaje_actual               #devolvemos el puntaje que habia(estado actual)

        movimientos = obtener_movimientos_validos(pos_g, tab)   #sacamos movimiento del gato
        if not movimientos:                                     #si no puede moverse
            return puntaje_actual                               #no empeoro estado del raton entonces devolvemos lo actual(puntaje que habia)

        peor_valor = 101                  #gato busca peor valor posible, lo mas negativo
        for mov in movimientos:                 #en cada movimiento
            copia = copiar_tablero(tab)         #copiamos el tab 
            simular_movimiento(copia, pos_g, mov, GATO)     #movemos al gato en esa copia
            valor = minimax(copia, profundidad - 1, True)   #call MINIMAX, turno raton
            if valor < peor_valor:     #en movimientos queremos el mayor puntaje p/ gato     
                peor_valor = valor         #si coinciden
        return peor_valor                  #devolvemos movimiento con peor puntaje


def elegir_mejor_movimiento_raton(tab, profundidad):    #segun MINIMAX, buscamos mejor movimiento posible para el raton
    pos_r = buscar_posicion(RATON, tab)    #buscamos al raton
    if pos_r is None:                      #si no hay raton
        return None                        #no se puede jugar

    movimientos = obtener_movimientos_validos(pos_r, tab)       #sacamos los movimientos posibles en su posicion
    if not movimientos:                                         #si no hay movimientos, esta encerrado  
        return None                                             #no puede moverse
    
    mejor_mov = None                              
    mejor_valor = -101                  #arranca con el peor valor posible para Maximizar
    for mov in movimientos:             #probamos cada movimiento posible
        copia = copiar_tablero(tab)     #lo probamos en una copia del tab
        simular_movimiento(copia, pos_r, mov, RATON)        #movemos al raton en la copia del tab 
        valor = minimax(copia, profundidad - 1, False)      #si raton se mueve y luego le toca al gato, que tan bueno es el movimiento que hizo raton?
        if valor > mejor_valor:         #en movimientos queremos el mayor puntaje posible p/ el raton
            mejor_valor = valor         
            mejor_mov = mov             #si coinciden, guarda mejor movimiento
    return mejor_mov                    #devuelve el movimiento mas optimo


def mover_raton_minimax(tab, profundidad=4):  #movemos al raton en el tab real, usando movimiento elegido por  MINIMAX
    pos_r = buscar_posicion(RATON, tab)     #buscamos al raton
    if pos_r is None:                       #si no esta
        print('No se encontró al ratón en el tablero')      #avisamos de que no fue encontrado
        return                                              #no hay movimiento

    mejor_mov = elegir_mejor_movimiento_raton(tab, profundidad)     #MINIMAX devuelve mejor movimiento futuro
    if mejor_mov is None:                   #si no hay movimiento, el raton esta encerrado
        print('El ratón no tiene movimientos válidos')          #avisamos que el raton no se puede mover
        return                                                  #no se mueve

    fila_v, col_v = pos_r                                       
    fila_n, col_n = mejor_mov       #sacamos vieja y nueva posicion del raton respectivamente                    

    if tab[fila_n][col_n] == GATO:      #detectamos si la posicion del raton coincide con la del gato
        print('¡El gato atrapó al ratón!')      #avisamos que el raton fue capturado por el gato
        return 'FIN'                            #terminamos el movimiento con 'FIN'

    tab[fila_v][col_v] = VACIO      
    tab[fila_n][col_n] = RATON      #actualizamos tab real borrando posicion vieja del raton y colocandolo en su nueva casilla

def movimiento_gato_usuario(tab):       #funcion para controlar al gato por teclado
    pos_g = buscar_posicion(GATO, tab)  #buscamos al gato
    if pos_g is None:                   #si no esta
        print('No se encontró al gato en el tablero')   #se avisa de su ausencia
        return                                          #no hay movimiento

    fila_g, col_g = pos_g           #guardamos posicion actual del gato

    while True:
        mov = input('Mover Gato (W=arriba, S=abajo, A=izquierda, D=derecha): ').strip().upper()         #usuario ingrese; limpiamos espacios errores de formato; ingresado en mayuscula coincidir solicitado y valido

        if mov == 'W': 
            df, dc = -1, 0
        elif mov == 'S':
            df, dc = 1, 0
        elif mov == 'A':
            df, dc = 0, -1
        elif mov == 'D':
            df, dc = 0, 1        #convertir tecla ingresada en desplazamiento 
        else:                    #si no coincide con las opciones mostradas
            print('Tecla no válida. Usa W, A, S o D.')    #avisamos que lo ingresado no es valido
            continue             #vuelve a pedir hasta que lo ingresado este en las opciones y sea movimiento valido

        nf, nc = fila_g + df, col_g + dc        #nueva posicion = posicion actual + desplazamiento

        if not (0 <= nf < len(tab) and 0 <= nc < len(tab[0])):      #limitamos el movimiento del gato dentro del tab
            print('Ese movimiento saca al gato del tablero.')       #avisamos si el usuario se quiere salir del tab
            continue                                                #seguimos avisando si no entiende
        if tab[nf][nc] == PARED:                   #tampoco puede coincidir casilla con paredes
            print('Hay una pared ahí.')            #avisamos que no puede atravesar paredes
            continue                               #seguimos avisando si no entiende
        if tab[nf][nc] == SALIDA:                  #tampoco puede coincidir casilla con la salida
            print('Esa es la salida, primero atrapa al ratón.')   #avisamos que no puede huir
            continue                                              #seguimos avisando si no entiende
        if tab[nf][nc] == RATON:                   #si coincide casilla con raton
            print('¡El gato atrapó al ratón!')     #avisamos que atrapo al raton
            return 'FIN'                           #finalizamos por que gano el gato

        tab[fila_g][col_g] = VACIO              
        tab[nf][nc] = GATO               #vaciamos su posicion vieja y ponemos al gato en su posicion nueva
        break                            #termino el turno

def juego(tab, turnos_max=50):          #funcion del juego, limitamos la cantidad de turnos a 50
    pos_salida = buscar_posicion(SALIDA, tab)      #buscamos la salida
    if pos_salida is None:                         #si no hay salida
        print('No se encontró la salida en el tablero')     #avisamos que no hay
        return                                              #no se juega

    for turno in range(turnos_max):                 
        print(f"\n=== TURNO {turno + 1} ===")

        resultado = mover_raton_minimax(tab, profundidad=3)
        if resultado == 'FIN':
            return

        imprimir_tablero(tab)

        pos_r = buscar_posicion(RATON, tab)
        pos_g = buscar_posicion(GATO, tab)

        if pos_r is None:
            print("Algo raro pasó, falta el ratón")
            return
        if pos_g is None:
            print("Algo raro pasó, falta el gato")
            return

        if pos_r == pos_salida:
            print('¡El ratón llegó a la salida y escapó!')
            return

        if pos_r == pos_g:
            print("¡El gato atrapó al ratón!")
            return

        resultado = movimiento_gato_usuario(tab)
        if resultado == 'FIN':
            return

        imprimir_tablero(tab)

        pos_r = buscar_posicion(RATON, tab)
        pos_g = buscar_posicion(GATO, tab)
        if pos_r == pos_g:
            print("¡El gato atrapó al ratón!")
            return

    print("Se acabaron los turnos. El ratón sobrevivió.")

if __name__ == "__main__":
    imprimir_tablero(tablero)
    juego(tablero)
    print('Puntaje del estado final:', evaluar_estado(tablero))
