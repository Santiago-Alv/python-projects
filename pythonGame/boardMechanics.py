import random

height = 20
width = 40

tabloidM = []
enemiesPos = []
struct = []

def enemyPos():
    while len(enemiesPos) < 10:
        y = random.randint(1,width-3)
        x = random.randint(1,height-2)

        if((x,y) not in enemiesPos) and ((x,y) != (1,1)):
            enemiesPos.append((x,y))

    return enemiesPos

def structPos(enemiesPos): 
    while len(struct) < 5:
        y = random.randint(1,width-3)
        x = random.randint(1,height-2)

        if(((x,y) not in struct) and ((x,y) not in enemiesPos) and ((x,y) != (1,1))):
            struct.append((x,y))

    return struct
            

def tabloidInitializer(posJugador):

    enemiesPos = enemyPos()
    struct = structPos(enemiesPos)

    
  
    for i in range(height):
        fila = []
        for j in range(width):
            fila.append(0)
        tabloidM.append(fila)

    for i in range(height):
        for j in range(width):
            if (i == 0 or i == (height-1)) or (j == 0 or j == (width-1)):
                tabloidM[i][j] = '|'
            else:
                tabloidM[i][j] = ' '

    for x, y in enemiesPos:
        tabloidM[x][y] = '👻'
        tabloidM[x][y+1] = ''

    for x, y in struct:
            tabloidM[x][y] = '🏠'
            if(tabloidM[x][y+1] != '👻'):
                tabloidM[x][y+1] = ''

    tabloidM[posJugador[0]][posJugador[1]] = '🙍'

    if(tabloidM[posJugador[0]][posJugador[1]+1] != '👻') and (tabloidM[posJugador[0]][posJugador[1]+1] != '🏠') :
            tabloidM[posJugador[0]][posJugador[1]+1] = ''

    for i in tabloidM:
        for j in i:
            print(j, end="") 
        print()

    return

def actTablero(newPos, posJugador):

    tabloidM[posJugador[0]][posJugador[1]] = ' '
    tabloidM[newPos[0]][newPos[1]] = '🙍'


    if(tabloidM[newPos[0]][newPos[1]+1] != '👻') and (tabloidM[newPos[0]][newPos[1]+1] != '🏠') :
                if(newPos[1] > posJugador[1]):
                    tabloidM[newPos[0]][newPos[1]+1] = ''

                if newPos[1] < posJugador[1]:
                    tabloidM[posJugador[0]][posJugador[1]+1] = ' '
                    tabloidM[newPos[0]][newPos[1]+1] = ''
                
                if(newPos[0] > posJugador[0]):
                     tabloidM[newPos[0]-1][newPos[1]+1] = ' '
                     tabloidM[newPos[0]][newPos[1]+1] = ''

                if newPos[0] < posJugador[0]:
                    tabloidM[newPos[0]+1][newPos[1]+1] = ' '
                    tabloidM[newPos[0]][newPos[1]+1] = ''
                     

    for i in tabloidM:
            for j in i:
                print(j, end="") 
            print()

    posJugador = newPos

    return posJugador