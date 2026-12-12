import boardMechanics
from boardMechanics import tabloidM,enemiesPos,struct

import logicQuestions

from logicQuestions import acertijos

import playerMechanics

posJugador = (1,1)
turnos = 200
vidas = 10



boardMechanics.tabloidInitializer(posJugador)

while turnos > 0:

    if(len(acertijos) == 0):
        break

    if(vidas == 0):
        break

    print("TURNOS DISPONIBLES: ", turnos)
    print("VIDAS ACTUALES", vidas)
    print("ACERTIJOS RESPONDIDOS (" , (10-len(acertijos)), "/10)")

    antpos = posJugador

    posJugador = boardMechanics.actTablero(playerMechanics.movJugador(posJugador), posJugador)

    if(playerMechanics.verifyCollision(posJugador)):
        if(logicQuestions.lanzar_pregunta(acertijos)):
            
            if(posJugador in enemiesPos):
                enemiesPos.remove(posJugador)
            if(posJugador in struct):
                struct.remove(posJugador)
            boardMechanics.printTab()
            print()

        else:

            print("\n RESPUESTA INCORRECTA \n")
            tabloidM[posJugador[0]][posJugador[1]] = '👻'
            posJugador = antpos
            tabloidM[posJugador[0]][posJugador[1]] = '🙍'
            vidas -= 1
            boardMechanics.printTab()
            print()
            continue

    turnos -=1
    print()

if vidas != 0:
    print("\nHAS GANADO FELICIDADES\n")
else:
    print("\nHas perdido vuelvelo a intentar\n")