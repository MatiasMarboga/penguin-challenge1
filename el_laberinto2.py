import  random

#creamos las variables que definan el tablero y a los personajes.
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

#Hacemos que el tablero dibujado pueda ser utilizado por el programa.
lineas = laberinto_texto.strip().splitlines()
tablero = [list(fila) for fila in lineas]

#List comprehension: recorremos cada fila de lineas y convertimos el texto en una lista de caracteres.
for fila in tablero:
     print("  ".join(fila))


#Recorremos el tablero fila por fila
#Dentro de cada fila, recorremos columna por columna
#Si encontramos el simbolo que busco, devuelvo sus coordenadas, osea su (fila, columna)
#Como 'sopa de letras': miras cada fila; dentro de la fila, cada letra; hasta encontrar la letra que queres

#definimos una funcion que busque por posicion que reciba simbolo('R','G','S') y el tablero(matriz(lista de listas))
def buscar_posicion(simbolo, tablero):  
     #recorremos cada fila, 'enumerate' nos da numero de fila(f) y el contenido de esa fila(fila)
     for f, fila in enumerate(tablero):         #f = indice de la fila (0, 1, 2....)
          #recorremos cada casilla dentro de esa fila, 'c' numero de la columna, 'casilla' caracter en esa posicion
          for c, casilla in enumerate(fila):    #c = indice de la columna (0, 1, 2...) 
               #verificamos si la casilla es igual al simbolo que buscamos
               if casilla == simbolo:
                    #si es igual devolvemos (f, c), osea la posicion en la que esta
                    return(f,c)                 # devolvemos una tupla (fila, columna)
               
#llamamos a la posicion de ambos personajes
pos_raton = buscar_posicion(raton, tablero)
pos_gato = buscar_posicion(gato, tablero)

#mostramos sus posiciones
print('Gato en:', pos_gato)
print('Raton en:', pos_raton)

#buscamos si hay movimientos validos para cada personaje: arriba, abajo, izquieda, derecha
def obtener_movimientos_validos(posicion, tablero):
     #extraemos la fila actual(f), y la columna actual(c), colectando asi las coordenadas
     f, c = posicion
     #guardamos las coordenadas/posiciones en una lista vacia
     movimientos = []

     #posibles direcciones: (delta_fila, delta_columna)
     #(df, dc)
     direcciones = [
          (-1, 0), #arriba
          (1, 0), #abajo
          (0, -1), #izquierda
          (0, 1), #derecha
     ]
     
     #probamos cada posible solucion calculando la nueva fila y columna
     for df, dc in direcciones:
          nf = f + df    #nueva fila
          nc = c + dc    #nueva columna

          #se verifica si la nueva fila y columna(nf y nc) estan dentro de los limites, osea dentro del tablero
          #con len(tablero) vemos cuantas filas hay y con len(tablero[0]) cuantas columnas tiene la primera fila
          if 0 <= nf < len(tablero) and 0 <= nc < len(tablero[0]):
               #se verifica si la posicion es pared
               if tablero[nf][nc] != pared:
                    #si lo es es agregado a la lista de movimientos validos
                    movimientos.append((nf, nc))

     return movimientos
               
#buscamos las posibilidades de movimientos de mabos personajes
movs_raton = obtener_movimientos_validos(pos_raton, tablero)
movs_gato = obtener_movimientos_validos(pos_gato, tablero)

#mostramos sus posibilidades de movimiento
print('Raton puede moverse a:', movs_raton)
print('Gato puede moverse a:', movs_gato)

#funcion para imprimir el tablero             
def imprimir_tablero(tablero):
     print()                      #linea vacia
     for fila in tablero:
          print(' '.join(fila))
     print()                      #otra linea vacia al final

#creamos una funcion para el raton con movimiento random
def mover_raton_azar(tablero):
     #encontramos al raton
     posicion_raton = buscar_posicion(raton, tablero)
     if posicion_raton is None:
          print('No se encontro al raton en el tablero')
          return
     
     #ver movimientos posibles del raton
     movimientos = obtener_movimientos_validos(posicion_raton, tablero)
     if not movimientos:
          print('El raton no tiene movimientos validos')
          return
     
     #elige movimiento al azar
     nueva_posicion = random.choice(movimientos)

     #actualiza el tablero
     fila_vieja, columna_vieja = posicion_raton
     fila_nueva, columna_nueva = nueva_posicion

     #si el moviento del raton coincide con la posicion del gato, el gato lo atrapa y gana
     if tablero[fila_nueva][columna_nueva] == gato:
        print('El gato atrapo al raton!')
        return 'FIN'

     tablero[fila_vieja][columna_vieja] = vacio     #donde estaba el raton ahora queda vacio
     tablero[fila_nueva][columna_nueva] = raton     #nueva casilla donde se encuentra el raton

#funcion para el movimiento del gato a gusto del usuario por teclado
def movimiento_gato_usuario(tablero):
     #encontramos la posicion del raton 
     posicion_gato = buscar_posicion(gato, tablero)
     #si no se encuentra al gato
     if posicion_gato is None:
          #avisamos que no se encontro al gato
          print('No se encontro al gato en el tablero')
          return
     
     fila_gato, columna_gato = posicion_gato

     #definimos las teclas validas para el movimiento del gato a gusto del usuario
     #utilizamos un ciclo while true porque estamos abiertos a que el usuario se equivoque y le vuelva a pedir un movimiento valido
     while True:
          
          movimiento = input('Ingrese movimiento que desee que haga el Gato (W=arriba, S=abajo, A=izquierda, D=derecha)')
          movimiento = movimiento.strip().upper()

          #establecemos la direccion de lmovimiento segun la letra ingresada
          if movimiento == 'W':
               df, dc = -1, 0
          elif movimiento == 'S':
               df, dc = 1, 0
          elif movimiento == 'A':
               df, dc = 0, -1
          elif movimiento == 'D':
               df, dc = 0, 1
          else:
               print('Tecla no valida. Solo usar W, A, S o D')
               continue        #para volver a repetir la peticion

          nf = fila_gato + df
          nc = columna_gato + dc

          #revisamos si el movimiento sobrepasa los limites del tablero
          if not (0 <= nf < len(tablero) and 0 <= nc < len(tablero[0])):
               print('Ese movimiento exede los limites del tablero y saca al gato del mismo. Intente otra direccion')
               continue

          #revisamos si el movimiento colisiona con paredes
          if tablero[nf][nc] == pared:
               print('Hay una pared ahi y el gato no puede pasar')
               continue
          
          if tablero[nf][nc] == salida:
               print('Estas saliendo del tablero, ve y atrapa al raton!')
               continue
          
          if tablero[nf][nc] == raton:
               print('El gato atrapo al raton!')
               return 'FIN'

          #si las anteriores condiciones no se cumplen confirmamos que el movimiento sea valido
          #borramos la casilla vieja y escribimos al gato en la casilla nueva
          tablero[fila_gato][columna_gato] = vacio
          tablero[nf][nc] = gato

          #actualizamos posicion del gato para proximos turnos
          fila_gato, columna_gato = nf, nc       

          break     #terminamos el turno del gato cuando hizo un movimiento valido

#hacemos una funcion para iniciar el juego definiendo la cantidad de turnos
def juego(tablero, turnos_max=100):
    #buscamos la posicion de la salida
    pos_salida = buscar_posicion(salida, tablero)
    if pos_salida is None:
         print('No se encontro la salida en el tablero')
         return

    #cada movimento representa un turno y eso se va sumando al numero de turnos totales, en un bucle
    for turno in range(turnos_max):
        #muestra la cantidad de turnos que va
        print(f"\n=== TURNO {turno + 1} ===")

        #movimiento del ratón
        resultado = mover_raton_minimax(tablero, profundidad=3)
        if resultado == 'FIN':
             return                  #el gato atrapo al raton durante el movimiento del raton

        #mostramos el tablero
        imprimir_tablero(tablero)

        #revisamos si el gato atrapó al ratón
        pos_r = buscar_posicion(raton, tablero)
        pos_g = buscar_posicion(gato, tablero)

        #si el raton o el gato desaparecen del tablero por algun error
        if pos_r is None:
            print("Algo raro pasó, falta el ratón")
            return
    
        if pos_g is None:
            print("Algo raro pasó, falta el gato")
            return
        
        #verificamos si el raton llego a la salida y escapa
        if pos_raton == pos_salida:
            print('El raton llego a la salida y escapo!')
            return
        
        #si el gato coincide posicion con el raton y lo atrapo
        if pos_r == pos_g:
            print("¡El gato atrapó al ratón!")
            return

        #movimiento del gato, definido por el usuario
        resultado = movimiento_gato_usuario(tablero)
        if resultado == 'FIN':
             return                  #captura del raton durante el movimiento del gato


        #mostramos el tablero otra vez para ver posiciones de los personajes
        imprimir_tablero(tablero)

        #confirmamos otra vez la colisión de ambos personajes
        pos_r = buscar_posicion(raton, tablero)
        pos_g = buscar_posicion(gato, tablero)

        if pos_r == pos_g:
            print("¡El gato atrapó al ratón!")
            return
    
    #si se terminan los turnos el raton logra sobrevivir
    else:
        print("Se acabaron los turnos. El ratón sobrevivió.")

#sacamos el estado en el juego de los personajes, osea encuentra sus coordenadas
def evaluar_estado(tablero):
    pos_raton = buscar_posicion(raton, tablero)
    pos_gato = buscar_posicion(gato, tablero)
    pos_salida = buscar_posicion(salida, tablero)

    #confirmamos que hay un error si no se encuentra a alguno de los personaje
    if pos_raton is None or pos_gato is None or pos_salida is None:
        return 0
    
    #establecemos las condiciones para la victoria
    if pos_raton == pos_salida:
        return 1000               #victoria para el raton, esta en la salida
    if pos_raton == pos_gato:
         return -1000             #victoria para el gato, esta sobre el raton

    #establecemos la distancia Manhattan
    dist_gato = abs(pos_raton[0] - pos_gato[0]) + abs(pos_raton[1] - pos_gato[1])       
    dist_salida = abs(pos_raton[0] - pos_salida[0]) + abs(pos_raton[1] - pos_salida[1])

    #sacamos los puntajes combinados
    puntaje = dist_gato - dist_salida

    return puntaje

print('El puntaje del estado actual es: ', evaluar_estado(tablero))

#creamos un nuevo tablero imaginario/temporal para que el raton dentro del mismo genere jugadas futuras para predecir jugadas del presente
def copiar_tablero(tablero):
    #la copia del tablero tendra copias independientes de cada fila
    return[fila.copy() for fila in tablero]

tablero2 = copiar_tablero(tablero)
tablero2[1][1] = 'X'
imprimir_tablero(tablero)
imprimir_tablero(tablero2)

def minimax(tablero, profundidad, turno_raton):
     puntaje_actual = evaluar_estado(tablero)

     #estado terminal o profundidad limite\
     if profundidad == 0 or abs(puntaje_actual) == 1000:
          return puntaje_actual
     
     if turno_raton:
          #turno del raton que maximiza
          pos_r = buscar_posicion(raton, tablero)
          if pos_r is None:
               return puntaje_actual
          
          movimientos = obtener_movimientos_validos(pos_raton, tablero)
          if not movimientos: 
               #si el raton no puede moverse, devolvemos evaluacion actual
               return puntaje_actual
          
          mejor_valor = -999999

          for mov in movimientos:
               nf, nc = mov

                #clonamos tablero y simulamos movimientos del raton
               copia = copiar_tablero(tablero)
               simular_movimiento(copia, pos_r, mov, raton)

               #procedemos al turno del gato
               valor = minimax(copia, profundidad - 1, False)

               if valor > mejor_valor:
                    mejor_valor = valor

          return mejor_valor
     
     else: 
          #turno del gato que minimiza 
          pos_g = buscar_posicion(gato, tablero)
          if pos_g is None:
               return puntaje_actual
          
          movimientos = obtener_movimientos_validos(pos_g, tablero)
          if not movimientos:
               return puntaje_actual
          
          peor_valor = 999999

          for mov in movimientos:
               nf, nc = mov

               copia = copiar_tablero(tablero)
               simular_movimiento(copia, pos_g, gato)

               #regresa al turno del raton
               valor = minimax(copia, profundidad -1, True)

               if valor < peor_valor:
                    peor_valor = valor

          return peor_valor


def simular_movimiento(tablero, pos_actual, pos_nueva, simbolo):
     '''
     Mueve 'simbolo' desde pos_actual hacia pos_nueva dentro del tablero dado.
     No imprime nada. No valida reglas. Solo mueve.
     '''

     f, c = pos_actual
     nf, nc = pos_nueva

     #sacamos al personaje de su posicion actual
     tablero[f][c] = vacio

     #ubicamos al personaje en us nueca casilla 
     tablero[nf][nc] = simbolo

     return tablero

def simular_movimieno_gato(tablero):
     '''
     Mueve el gato dentro del tablero simulado.
     Estrategia simple: el gato intenta acercarse al raton.
     '''

     pos_g = buscar_posicion(gato, tablero)
     pos_r = buscar_posicion(raton, tablero)

     #si uno de los dos falta por algun motivo no se hace nada

     if pos_g is None or pos_r is None:
          return tablero
     
     #sacamos los movimientos posibles del gato
     movimientos = obtener_movimientos_validos(pos_g, tablero)
     if not movimientos:
          return tablero                #gato congelado o sin movimientos
     
     #su distancia actual
     dist_actual = abs(pos_g[0] - pos_r[0]) + abs(pos_g[1] - pos_r[1])

     mejor_mov = None
     mejor_dist = dist_actual
     
     #probamos todos los movimientos y vemos cual se acerca mas al raton
     for mov in movimientos:
          nf, nc = mov
          nueva_dist = abs(nf - pos_r[0]) + abs(nc - pos_r[1])

          if nueva_dist < mejor_dist:
               mejor_dist = nueva_dist
               mejor_mov = mov

     #si encontramos un movimiento que nos acerca al raton lo utilizamos
     if mejor_mov is not None:
          return simular_movimiento(tablero, pos_g, mejor_mov, gato)
     
     #si no nos acercamos lo suficiente, elegir otro cualquiera
     mov_random = random.choice(movimientos)
     return simular_movimiento(tablero, pos_g, mov_random, gato)

def elegir_mejor_movimiento_raton(tablero, profundidad):
     pos_r = buscar_posicion(raton, tablero)
     if pos_r is None:
          return None
     
     movimientos = obtener_movimientos_validos(pos_r, tablero)
     if not movimientos:
          return None
     
     mejor_mov = None
     mejor_valor = -999999

     for mov in movimientos:
          copia = copiar_tablero(tablero)
          simular_movimiento(copia, pos_r, mov, raton)

          #turno del gato
          valor = minimax(copia, profundidad -1, False)

          if valor > mejor_valor:
               mejor_valor = valor
               mejor_mov = mov
            
     return mejor_mov


def mover_raton_minimax(tablero, profundidad=3):
     posicion_raton = buscar_posicion(raton, tablero)
     if posicion_raton is None:
          print('No se encontro al raton en el tablero')

     mejor_mov = elegir_mejor_movimiento_raton(tablero, profundidad)
     if mejor_mov is None:
          print('El raton no tiene movimientos validos')
          return 
     
     fila_vieja, columna_vieja = posicion_raton
     fila_nueva, columna_nueva = mejor_mov

     #si el raton cae en posicion del garo este lo captura
     if tablero[fila_vieja][columna_nueva] == gato:
          print('El gato atrapo al raton!')
          return 'FIN'
     
     tablero[fila_vieja][columna_vieja] = vacio
     tablero[fila_nueva][columna_nueva] = raton
               
imprimir_tablero(tablero)
juego(tablero)


