import random #LIBRERIA PARA NUMEROS ALEATORIOS

#VARIABLES GLOBALES DEL TABLERO
height = 20 #ALTURA DEL TABLERO
width = 40 #ANCHO DEL TABLERO

tabloidM = [] #MATRIZ PRINCIPAL DEL TABLERO
enemiesPos = [] #LISTA DE POSICIONES DE LOS ENEMIGOS
struct = [] #LISTA DE POSICIONES DE LAS ESTRUCTURAS

#FUNCION POSICIONES DE ENEMIGOS
def enemyPos():
    while len(enemiesPos) < 10: #GENERA 10 ENEMIGOS
        y = random.randint(1,width-3) #COORDENADA ALEATORIA EN COLUMNA
        x = random.randint(1,height-2) #COORDENADA ALEATORIA EN FILA

        if((x,y) not in enemiesPos) and ((x,y) != (1,1)): #VERIFICACION DE POSICION DISPONIBLE Y DISTINTA AL INICIO
            enemiesPos.append((x,y)) #AGREGA LA POSICION DEL ENEMIGO

    return enemiesPos #RETORNA LA LISTA DE ENEMIGOS

#FUNCION POSICIONES DE ESTRUCTURAS
def structPos(enemiesPos): 
    while len(struct) < 5: #GENERA 5 ESTRUCTURAS
        y = random.randint(1,width-3) #COORDENADA ALEATORIA EN COLUMNA
        x = random.randint(1,height-2) #COORDENADA ALEATORIA EN FILA

        if(((x,y) not in struct) and ((x,y) not in enemiesPos) and ((x,y) != (1,1))): #VERIFICACION DE QUE NO CHOQUE CON ESTRUCTURAS, ENEMIGOS O INICIO
            struct.append((x,y)) #AGREGA LA POSICION DE LA ESTRUCTURA

    return struct #RETORNA LA LISTA DE ESTRUCTURAS

def printTab():
    for i in tabloidM:
        for j in i:
            print(j, end="") #IMPRIME CADA CELDA SIN SALTO DE LINEA
        print() #SALTO DE LINEA AL TERMINAR LA FILA
    return

#FUNCION INICIALIZADORA DEL TABLERO
def tabloidInitializer(posJugador):

    #OBTENER POSICIONES INICIALES
    enemiesPos = enemyPos() #ASIGNA POSICIONES DE ENEMIGOS
    struct = structPos(enemiesPos) #ASIGNA POSICIONES DE ESTRUCTURAS

    #CREACION DE LA MATRIZ BASE
    for i in range(height):
        fila = [] #ARREGLO TEMPORAL PARA LA FILA
        for j in range(width):
            fila.append(0) #RELLENA CON CEROS INICIALES
        tabloidM.append(fila) #AGREGA LA FILA AL TABLERO

    #DIBUJADO DE BORDES Y ESPACIOS VACIOS
    for i in range(height):
        for j in range(width):
            if (i == 0 or i == (height-1)) or (j == 0 or j == (width-1)): #DETECTA SI ES BORDE DEL TABLERO
                tabloidM[i][j] = '|' #COLOCA EL MARCO DEL TABLERO
            else:
                tabloidM[i][j] = ' ' #COLOCA ESPACIO VACIO EN EL INTERIOR

    #COLOCACION DE ENEMIGOS EN EL TABLERO
    for x, y in enemiesPos:
        tabloidM[x][y] = '👻' #COLOCA EL EMOJI DEL ENEMIGO
        tabloidM[x][y+1] = '' #AJUSTE DE ANCHO POR DOBLE ESPACIO DEL EMOJI

    #COLOCACION DE ESTRUCTURAS EN EL TABLERO
    for x, y in struct:
            tabloidM[x][y] = '🏠' #COLOCA EL EMOJI DE LA ESTRUCTURA
            if(tabloidM[x][y+1] != '👻'): #VERIFICA QUE NO SOBREESCRIBA UN ENEMIGO ADYACENTE
                tabloidM[x][y+1] = '' #AJUSTE DE ANCHO POR DOBLE ESPACIO DEL EMOJI

    #COLOCACION DEL JUGADOR EN EL TABLERO
    tabloidM[posJugador[0]][posJugador[1]] = '🙍' #COLOCA EL EMOJI DEL JUGADOR

    if(tabloidM[posJugador[0]][posJugador[1]+1] != '👻') and (tabloidM[posJugador[0]][posJugador[1]+1] != '🏠') : #VERIFICA QUE NO HAYA ENTIDADES A LA DERECHA
            tabloidM[posJugador[0]][posJugador[1]+1] = '' #AJUSTE DE ANCHO POR DOBLE ESPACIO DEL EMOJI

    #IMPRESION DEL TABLERO INICIAL
    printTab()

    return

#FUNCION ACTUALIZACION DEL TABLERO
def actTablero(newPos, posJugador):

    #ACTUALIZAR POSICION DEL JUGADOR EN MATRIZ
    tabloidM[posJugador[0]][posJugador[1]] = ' ' #LIMPIA LA POSICION ANTERIOR DEL JUGADOR
    tabloidM[newPos[0]][newPos[1]] = '🙍' #COLOCA AL JUGADOR EN LA NUEVA POSICION
    if(newPos[1]+1 == width or newPos[0]+1 == height):
            printTab()

            posJugador = newPos #ACTUALIZA LA VARIABLE DE POSICION DEL JUGADOR

            return posJugador 
    #AJUSTE DE ESPACIOS DEL EMOJI SEGUN DIRECCION DE MOVIMIENTO
    if(tabloidM[newPos[0]][newPos[1]+1] != '👻') and (tabloidM[newPos[0]][newPos[1]+1] != '🏠') : #VERIFICA QUE NO SOBREESCRIBA ENEMIGOS O ESTRUCTURAS
                #HACIA LA DERECHA
                if(newPos[1] > posJugador[1]):
                    tabloidM[newPos[0]][newPos[1]+1] = '' #AJUSTA EL ESPACIO ADYACENTE DERECHO

                #HACIA LA IZQUIERDA
                if newPos[1] < posJugador[1]:
                    tabloidM[posJugador[0]][posJugador[1]+1] = ' ' #RESTAURA EL ESPACIO ANTERIOR
                    tabloidM[newPos[0]][newPos[1]+1] = '' #AJUSTA EL NUEVO ESPACIO ADYACENTE

                #HACIA ABAJO
                if(newPos[0] > posJugador[0]):
                     tabloidM[newPos[0]-1][newPos[1]+1] = ' ' #RESTAURA EL ESPACIO DE LA FILA ANTERIOR
                     tabloidM[newPos[0]][newPos[1]+1] = '' #AJUSTA EL NUEVO ESPACIO ADYACENTE

                #HACIA ARRIBA
                if newPos[0] < posJugador[0]:
                    tabloidM[newPos[0]+1][newPos[1]+1] = ' ' #RESTAURA EL ESPACIO DE LA FILA INFERIOR
                    tabloidM[newPos[0]][newPos[1]+1] = '' #AJUSTA EL NUEVO ESPACIO ADYACENTE
                     
    #REIMPRESION DEL TABLERO ACTUALIZADO
    printTab()

    posJugador = newPos #ACTUALIZA LA VARIABLE DE POSICION DEL JUGADOR

    return posJugador #RETORNA LA NUEVA POSICION