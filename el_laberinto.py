import  random

#creamos las variables que definan el tablero y a los personajes.
vacio = '.'
pared = '#'
gato = 'G'
raton = 'R'
salida = 'S'

laberinto_texto = """
###############
#R....#......##
#.##.#.####.#.#
#.#..#......#.#
#.#.######.#..#
#.#......#.#..#
#.#.####.#.#..#
#....#..#.#.G.#
######..#.#S###
"""

# lanerinto_texto = [
#     [pared, pared, pared, pared, pared, pared, pared, pared, pared, pared, pared, pared, pared, pared, pared, pared],
#     [pared, raton, vacio, vacio, vacio, vacio, pared, vacio, vacio, vacio, vacio, vacio, pared, vacio, vacio, pared],
#     [pared, pared, pared, pared, vacio, pared, vacio, pared, pared, vacio, pared, vacio, pared, pared, vacio, pared],
#     [pared, vacio, vacio, vacio, vacio, pared, vacio, vacio, vacio, vacio, pared, vacio, vacio, vacio, vacio, pared],
#     [pared, vacio, pared, pared, vacio, pared, pared, pared, vacio, pared, pared, vacio, pared, vacio, vacio, pared],
#     [pared, vacio, pared, vacio, vacio, vacio, vacio, vacio, vacio, vacio, vacio, vacio, pared, vacio, vacio, pared],
#     [pared, vacio, pared, vacio, pared, pared, pared, pared, pared, pared, vacio, pared, vacio, vacio, vacio, pared],
#     [pared, vacio, pared, vacio, vacio, vacio, vacio, vacio, vacio, pared, vacio, pared, vacio, pared, pared, pared],
#     [pared, vacio, pared, pared, pared, pared, pared, vacio, pared, pared, vacio, vacio, vacio, pared, vacio, pared],
#     [pared, vacio, vacio, vacio, vacio, vacio, vacio, vacio, vacio, vacio, vacio, pared, vacio, pared, vacio, pared],
#     [pared, vacio, pared, pared, vacio, pared, vacio, pared, pared, pared, pared, pared, vacio, vacio, vacio, pared],
#     [pared, vacio, vacio, vacio, vacio, pared, vacio, vacio, vacio, vacio, vacio, vacio, vacio, vacio, gato, pared],
#     [pared, pared, pared, pared, pared, pared, pared, pared, pared, pared, pared, pared, pared, salida, pared, pared],
# ]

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
          if 0 < nf < len(tablero) and 0 <= nc < len(tablero[0]):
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
     if posicion_raton in None:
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

          #revisamos si el movimiento colisiona con paredes
          if tablero[nf][nc] == pared:
               print('Hay una pared ahi y el gato no puede pasar')
               continue

          #si las anteriores condiciones no se cumplen confirmamos que el movimiento sea valido
          #borramos la casilla vieja y escribimos al gato en la casilla nueva
          tablero[fila_gato][columna_gato] = vacio
          tablero[nf][nc] = gato

          #actualizamos posicion del gato para proximos turnos
          fila_gato, columna_gato = nf, nc       

          break     #terminamos el turno del gato cuando hizo un movimiento valido

def juego_simple(tablero, turnos_max=20):
    for turno in range(turnos_max):
        print(f"\n=== TURNO {turno + 1} ===")

        # 1. movimiento del ratón
        mover_raton_azar(tablero)

        # 2. imprimir tablero
        imprimir_tablero(tablero)

        # 3. revisar si el gato atrapó al ratón
        pos_r = buscar_posicion(raton, tablero)
        pos_g = buscar_posicion(gato, tablero)
        if pos_r is None or pos_g is None:
            print("Algo raro pasó, falta el gato o el ratón.")
            break

        if pos_r == pos_g:
            print("¡El gato atrapó al ratón!")
            break

        # 4. movimiento del gato (usuario)
        movimiento_gato_usuario(tablero)

        # 5. imprimir tablero otra vez
        imprimir_tablero(tablero)

        # 6. revisar otra vez colisión
        pos_r = buscar_posicion(raton, tablero)
        pos_g = buscar_posicion(gato, tablero)
        if pos_r == pos_g:
            print("¡El gato atrapó al ratón!")
            break

    else:
        print("Se acabaron los turnos. El ratón sobrevivió.")


# def buscar_posicion(simbolo, tablero):
#     fila = 0
#     columna = 0 
#     posicion = fila + columna
#     for fila in tablero:
#         arriba = fila-1, columna
#         abajo = fila+1, columna
#         izquierda = fila, columna-1
#         derecha = fila, columna+1

#         if posicion == '#':
#             print('Se salio del area de juego')

# def obtener_posicion(posicion):
#     nueva_pos = random.choice(movimientos_validos)


#- ALgoritmo de decision: Disenhar e implementar Minimax para dos jugadores.
## Procedimiento que dependiendo del estado que en base a los datos actuales se elige lamejr accion segun na regla. 
    #Si llueve → llevo paraguas; si n → gorra.
    #Si el precio baja → compro; si sube → espero.
## Minimax (dos jugadores, turnos alternados).
    # Max(tu) intenta subir el valor.
    # Min(rival) intenta bajar el valor.
    # Al final(hojas: victoria/derrota/empate),asignas un valor y lo "subes" hacia arriba alternando max y mini.
## Componentes mentales(Lo que necesitas tener claro).
    # Estado: como representas el juego ahora(tablero, turnos, etc).
    # Jugadas validas: que puedo hacer desde este estado.
    # Transicion: aplicar una jugada y producir el nuevo estado.
    # Terminal: ya termino? (gano alguien o no hay mas jugadas).
    # Evaluacion: si termino, que valor doy?
        # Gano: +1
        # Empate: 0
        # Pierdo: -1
        #(Para juegos mas complejos, una heuristica: "que tan bueno parece el estado".)
## Como "piensa" Minimax (mini ejemplo con numeros).
    # Imagina este arbolito corto: 
    #                          (turno MAX)
    #                        /             \
    #                       A               B
    #                   (MIN)               (MIN)
    #                   /   \               /   \
    #                  +1   -1             0     +1     (valores terminales)
    #        En A mueve MIN → elige lo peor para MAX → min(+1, -1)= -1.
    #        En B mueve MIN → min(0, +1)= 0.
    #        En la raiz (MAX) → max(-1, 0)= 0 → MAX elegiria B.
    # Eso es todo el truco: abajo min, arriba max, alternando.
#           function MINIMAX(estado, esTurnoDeMax):
#               si estado es terminal:
#                   retornar valor(estado)

#               si esTurnoDeMax:
#                   mejor = -infinito
#                   para cada jugada en jugadasValidas(estado):
#                       hijo = aplicar(estado, jugada)
#                       valorHijo = MINIMAX(hijo, true)
#                       mejor = min(mejor, valorHijo)
#                   retornar mejor


#- Modelado de entornos: Crear y gestionar un tablero bidimensional que sirva como campo de batalla.
#- Simulacion inteligente: Disenhar comportamientos evasivos y predictivos usando logica pura.
#- Optimizacion: Porque si tu programa tarda una eternidad, el queso se pudre.


## REQUISITOS OBLIGATORIOS(REGLAS DEL JUEGO).

## Definir el terreno del juego.

#- Crea un tablero bidimensional (matriz o clase personalizada) que represente el laberinto.
#- Define el punto de inicio para el gato y el raton.
#- Permite movimientos en 4 u 8 direcciones (e raton puede ser agil!).

## Simulacion de movimientos.

#- Comienzo con un ratonque se meve al azar (porque aun no ha despertado su genio).
#- Luego, transforma al raton en una mente brillante: que huya de forma inteligente, buscando rutas de escape.
#- El gato debe evolucionar tambien: que anticipe los movimientos del raton y trace estrategias para acorralarlo.

## Implementa el Algoritno Minimax.

#- Cada turno representa una decision: el raton quiere maximizar su posibilidad de escape, el gato quiere minimizar la distancia y atrapar.
#- Cada nodo del arbol representa un estado del tablero; cada rama, un posible  movimiento.

## Condiciones de finalizacion.

#- Define cuando termina el juego: el gato atrapo al raton? el raton logro escapar tras X turnos?

## Optimiza y Organiza.

#- Separa la logica en partes manejables.
#- usa estructuras de datos adecuadas para eficiencia.
#- Realiza pruebas con tableros de distintos tamanhos.

## ENTREGABLES, REGLAS Y BONUS OPCIONALES.

## Entregables:

#- Un archivo .py o un Jupyter Notebook con implementacion.
#- Un README corto que explique:

    #- Que creaste.
    #- Que funciono, que fue un desastre, y tu mejor "aja!" durante el proceso.


## Reglas.

#- Solo puedes usar Python estandar y librerias basicas como (random, copy, etc).
#- El uso de librerias externas de IA o juegos esta prohibido. Este reto es para construir desde cero.

## Bonus Opcionales.

#- Agrega obstaculos en el tablero (y si el queso tambien feura un objetivo?).
#- Anhade visualizaciones simples del tablero en consolar.
#- Implementa una interfaz por texto donde el usuario elija quien quiere ser: gao o raton?
#- Haz que el juego tenga distintos niveles de dificultad o variaciones de comportamiento.

## El Duelo Te Espera.

#Esta no es solo una simulacion. Es una batalla epica entre instinto y estrategia, entre velocidad y calculo.

#Con Python como tu espada y Minimax como tu escudo, disenha un mundo donde la inteligencia decide el destino del juego. Podra el raton burlar al gato? O sera el felino quien domine el tablero con frialdad matematica?

#Tu codigo cuenta la historia. Y el laberinto te espera.