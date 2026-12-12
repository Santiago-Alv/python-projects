from boardMechanics import tabloidM,enemiesPos,struct

import boardMechanics


possibleMovements = {
    "ARRIBA":1,
    "IZQUIERDA":2,
    "DERECHA":3,
    "ABAJO":4
}


def movJugador(posJugador):

    newPos = 0

    while True:
        print("Porfavor elije un movimiento: ")
        for mov, value in possibleMovements.items():
            print(mov, '[',value,']')

        selectMove = int(input(": "))

        if(selectMove == 1 and (tabloidM[posJugador[0]-1][posJugador[1]] != '|')): 
            newPos = (posJugador[0]-1,posJugador[1])
            #print(newPos)
        
        if(selectMove == 2 and (tabloidM[posJugador[0]][posJugador[1]-1] != '|')): 
            newPos = (posJugador[0],posJugador[1]-1)
           # print(newPos)

        if(posJugador[1]+ 1 != 40):    
            if(selectMove == 3 and (tabloidM[posJugador[0]][posJugador[1]+1] != '|')) : 
                newPos = (posJugador[0],posJugador[1]+1)
                #print(newPos)

        if(selectMove == 4 and (tabloidM[posJugador[0]+1][posJugador[1]] != '|')): 
            newPos = (posJugador[0]+1,posJugador[1])
            #print(newPos)

        if(newPos == 0):
            print("MOVIMIENTO INVALIDO")
            boardMechanics.printTab()
            continue


        return newPos


def verifyCollision(posJugador):

    if((posJugador in enemiesPos) or (posJugador in struct)):
        return True
    
    return False

