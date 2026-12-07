import boardMechanics

import playerMechanics

posJugador = (1,1)

boardMechanics.tabloidInitializer(posJugador)

while True:

    posJugador = boardMechanics.actTablero(playerMechanics.movJugador(posJugador), posJugador)

    playerMechanics.verifyCollision(posJugador)