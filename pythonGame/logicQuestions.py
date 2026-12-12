import random

acertijos = {

    "Canta sin tener voz, vuela sin tener alas, sin dientes muerde y sin boca habla": {
        "A": "Radio",
        "B": "Internet",
        "C": "El viento",
        "D": "El pensamiento",
        "correcta": "C"
    },

    "Tiene raíces que nadie ve, es más alta que los árboles, sube y sube, pero nunca crece": {
        "A": "La montaña",
        "B": "El cielo",
        "C": "El pensamiento",
        "D": "El gobierno",
        "correcta": "A"
    },

    "No se puede ver ni sentir, ocupa los espacios vacíos, no se oye ni se huele, llega primero y se queda": {
        "A": "La religión",
        "B": "Una idea",
        "C": "El conocimiento",
        "D": "La oscuridad",
        "correcta": "D"
    },

    "Devora todas las cosas (aves, bestias, flores y árboles), roe el hierro, muerde el acero y pulveriza la piedra": {
        "A": "El tiempo",
        "B": "Un ratón",
        "C": "La sal",
        "D": "El agua",
        "correcta": "A"
    },

    "Treinta caballos blancos en una colina roja; primero muerden, luego pisan y al final se quedan quietos": {
        "A": "La guerra",
        "B": "Los dientes",
        "C": "Los árboles",
        "D": "Los pies",
        "correcta": "B"
    },

    "Una caja sin bisagras, llave ni tapa, pero dentro guarda un tesoro dorado": {
        "A": "Un cofre",
        "B": "El banco",
        "C": "La miel",
        "D": "Los huevos",
        "correcta": "D"
    },

    "Vivos sin aliento, fríos como la muerte, nunca tienen sed y siempre están bebiendo, vestidos de cota de malla y nunca hacen ruido": {
        "A": "Serpientes de agua",
        "B": "Los peces",
        "C": "Un pantano",
        "D": "Pingüinos",
        "correcta": "B"
    },

    "Te sigue a todas partes cuando hay luz, imita cada uno de tus pasos en silencio, pero desaparece por completo en la oscuridad. ¿Qué es?": {
        "A": "Un fantasma",
        "B": "El reflejo",
        "C": "La sombra",
        "D": "La neblina",
        "correcta": "C"
    },

    "Soy alta cuando soy joven y baja cuando soy vieja; con mi vida doy luz a la noche mientras derramo lágrimas sin sentir dolor": {
        "A": "Una fogata",
        "B": "Una vela",
        "C": "Una linterna",
        "D": "La luna",
        "correcta": "B"
    },

    "Hablo sin tener boca y oigo sin tener oídos. No tengo cuerpo, pero cobro vida cuando tu voz cruza el lago": {
        "A": "El eco",
        "B": "El agua",
        "C": "Un árbol",
        "D": "El silencio",
        "correcta": "A"
    }

}


def lanzar_pregunta(acertijos):

    acertijo = random.choice(list(acertijos))

    print("\nPREGUNTA")
    print(acertijo)

    print("A)", acertijos[acertijo]["A"])
    print("B)", acertijos[acertijo]["B"])
    print("C)", acertijos[acertijo]["C"])
    print("D)", acertijos[acertijo]["D"])

    respuesta = input("RESPONDEME...").strip().upper()

    if respuesta == acertijos[acertijo]["correcta"]:
        del acertijos[acertijo]
        return True

    del acertijos[acertijo]
    return False
