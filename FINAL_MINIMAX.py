import random       #modulo estandar de Python, permite generar comportamiento aleatorio

VACIO = '.'     #definimos nuestras constantes y el tablero
PARED = '#'
GATO = 'G'
RATON = 'R'
#"""  """ permite ecribir texto multilinea incluyendo: saltos de linea, espacios.
LABERINTO_TEXTO = """               
###############
#R....#.......#
#.##.#.####.#.#
#.#..#......#.#
#.#.##.###....#
#.#........#..#
#.#.###..#.#..#
#....#..#...G.#
###############
"""

lineas = LABERINTO_TEXTO.strip().splitlines()      #tomamos el texto del laberinto y lo convertimos en filas limpias; .strip() elimina saltos de lineas y espacios al inicio y al final del texto; .splitlines() separa el texto en una lista, donde cada elemento es una fila del laberinto
tablero = [list(fila) for fila in lineas]     #cada fila(string) del laberinto en lista de caracteres; asi una matriz(lista de listas), trabajar en coordenadas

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
        print(" ".join(fila))      #convierte cada lista de caracteres en un string(cadena), separando cada elemento con un espacio
    print()         #otra linea vacia para separar visualmente

def evaluar_estado(tab):        #funcion da numero para minimax evaluar si situacion es buena o mala
    pos_r = buscar_posicion(RATON, tab)     #posicion del raton 
    pos_g = buscar_posicion(GATO, tab)      #posicion del gato

    if pos_r is None or pos_g is None:     
        return 0            #si ninguno existe, tablero roto(error), devoalvemos 0

    if pos_r == pos_g:
        return -100         #si raton esta sobre el gato, damos -100(convencion), situacion perfecta para el gato

    dist_gato = abs(pos_r[0] - pos_g[0]) + abs(pos_r[1] - pos_g[1])     #Distancia manhattan(suma magnitudes, no direcciones)(arriba-abajo-izquierda-derecha); raton con respecto al gato, distancia vertical + distancia horizontal

    return dist_gato


def copiar_tablero(tab):    #funcion para copiar tablero
    return [fila.copy() for fila in tab]     #recorre fila por fila del tab, copia independiente de fila, lista nueva con filas copiadas, da tab duplicado


def simular_movimiento(tab, pos_actual, pos_nueva, simbolo): #funcion para jugar en tab duplicado
    f, c = pos_actual       #descomponemos posicion actual
    nf, nc = pos_nueva      #descomponemos posicion objetivo
    tab[f][c] = VACIO       #borramos de posicon actual y dejamos vacio
    tab[nf][nc] = simbolo   #ubicamos en posicion nueva
    return tab              #devuelve tablero modificado

def minimax(tab, profundidad, turno_raton):   #funcion MINIMAX  //recursividad(es cuando la funcion se llama a si misma para resolver versiones mas pequenhas del mismo problema, hasta llegar a un caso base donde se detiene, en este caso 0)
    puntaje_actual = evaluar_estado(tab)      #medimos si es bueno/malo el tablero

    #verifica si llega al limite(establecido, para no pensar infinito) de profundidad
    if profundidad == 0 or abs(puntaje_actual) == 100:   #== 0 (ya se exploraron los turnos futuros permitidos, deja de simular); abs() evita escribir dos condiciones porque detecta cualquier estado terminal sin importar el signo(independientemente de quien gane), == 100 (el juego termino, alguien gano)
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
            valor = minimax(copia, profundidad - 1, False)  #call MINIMAX; turno G;(tab simulado,profundidad-1(-1 usa un futuro del arbol de decisiones para no pensar ∞)(turno futuro)(arbol de decisiones), False(llamada recursiva)(mueve el gato)(MINI))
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


def mover_raton_minimax(tab, profundidad=3):  #movemos al raton en el tab real, usando movimiento elegido por  MINIMAX
    pos_r = buscar_posicion(RATON, tab)     #buscamos al raton
    if pos_r is None:                       #si no esta
        print('No se encontró al ratón en el tablero')      #avisamos de que no fue encontrado
        return                                              #no hay movimiento

    movimientos = obtener_movimientos_validos(pos_r, tab)  #sacamos todos lo movimientos posibles del raton
    if not movimientos:                                    #si no hay movimientos/lista vacia
        print('El raton no tiene movimientos validos')     #avisamos que el raton no puede moverse
        return                                             #raton encerrado, no puede moverse, se termina el turno
    
    if random.random() < 0.15:                           #random.random() da un numero entre 0 y 1, permite decidir probabilidades(como ignorar MINIMAX a veces) 
        mejor_mov = random.choice(movimientos)          #hay un 15% de probabilidad de que ignore el MINIMAX y se mueva aleatoriamente
    else:                                               #o si no 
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
        if tab[nf][nc] == RATON:                   #si coincide casilla con raton
            print('¡El gato atrapó al ratón!')     #avisamos que atrapo al raton
            return 'FIN'                           #finalizamos por que gano el gato

        tab[fila_g][col_g] = VACIO              
        tab[nf][nc] = GATO               #vaciamos su posicion vieja y ponemos al gato en su posicion nueva
        break                            #termino el turno

def juego(tab, turnos_max=50):          #bucle principal, funcion del juego, limitamos la cantidad de turnos a 50
    for turno in range(turnos_max):      #iteramos turno por turno          
        print(f"\n=== TURNO {turno + 1} ===")   #avisamos en que turno esta la jugada

        resultado = mover_raton_minimax(tab, profundidad=3)     #raton se mueve con MINIMAX, predice un turno futuro
        if resultado == 'FIN':                                   
            return                                              #si pisa al gato avisa que termino el juego

        imprimir_tablero(tab)                                   #muestra como quedo el tablero

        pos_r = buscar_posicion(RATON, tab)                     
        pos_g = buscar_posicion(GATO, tab)                      #buscamos la posicion de ambos

        if pos_r == pos_g:                          #si la posicion del raton  coincide con la del gato
            print(f"¡El gato atrapó al ratón!")      #avisamos que el raton fue atrapado por el gato
            return                                  #concluimos el juego

        resultado = movimiento_gato_usuario(tab)    #llamamos a la funcion que mueve al gato
        if resultado == 'FIN':                      #si el usuario coloca al gato sobre el raton  
            return                                  #se detiene el juego

        imprimir_tablero(tab)           #mostramos estado actual del tab

        pos_r = buscar_posicion(RATON, tab)         #buscamos al raton
        pos_g = buscar_posicion(GATO, tab)          #buscamos al gato
        if pos_r == pos_g:                          #si raton y gato coinciden en posicion
            print("¡El gato atrapó al ratón!")      #avisamos que el gato atrapo al raton
            return                                  #se detiene el juego

    print(f"Se acabaron los turnos. El ratón sobrevivió tras {turno + 1} turnos..")       #si se acaban los turnos avisamos que el raton gano

if __name__ == "__main__":                                              #ejecutamos el juego
    imprimir_tablero(tablero)                                           #mostramos el tablero inicial   
    juego(tablero)                                                      #arracamos el juego
    print('Puntaje del estado final:', evaluar_estado(tablero))         #cuando termina el juego mostramos la evaluacion final