import random 

Acertijo1 = {
    "Adivina adivinador" : "Canta sin tener voz, vuela sin tener alas, sin dinetes muerde y sin boca habla",
    "Elige una respuesta" : ["Radio", "Internet", "El viento", "El pensamiento"],
    "Respuesta correcta" : "El viento"
    }

Acertijo2 = {
    "Adivina adivinador" : "Tiene raíces que nadie ve, es más alta que los árboles, sube y sube, pero nunca crece",
    "Elige una respuesta" : ["La montaña", "El cielo", "El pensamiento", "El gobierno"],
    "Respuesta correcta" : "La montaña"
    }

Acertijo3 = {
    "Adivina adivinador" : "No se puede ver ni sentir, ocupa los espaciios vacíos, no se pye ni se guele, llega primero y se queda",
    "Elige una respuesta" : ["La religión", "Una idea", "El conocimiento", "La oscuridad"],
    "Respuesta correcta" : "La oscuridad"
    }

Acertijo4 = {
    "Adivina adivinador" : "Devora todas la cosas (aves, bestias, flores y árboles), roe el hierro, muerde el acero y pulveriza la piedra",
    "Elige una respuesta" : ["El tiempo", "Un ratón", "La sal", "El agua"],
    "Respuesta correcta" : "El tiempo"
    }

Acertijo5 = {
    "Adivina adivinador" : "Treinta caballos blancos en una colina roja; primero muerden, luego pisan y al final se quedan quietos",
    "Elige una respuesta" : ["La guerra", "Los dientes", "Los árboles", "Los ´pies"],
    "Respuesta correcta" : "Los dientes"
    }

Acertijo6 = {
    "Adivina adivinador" : "Una caja sin bisagras, llave ni tapa, pero dentro gusrada un tesoro dorado",
    "Elige una respuesta" : ["Un cofre", "El banco", "La miel", "Los huevos"],
    "Respuesta correcta" : "Los huevos"
    }

Acertijo7 = {
    "Adivina adivinador" : "Vivos sin aliento, fríos como la muerte, nunca tienen sed y siempre están bebiendo, vestidos de cota de malla y nunca hacen ruido",
    "Elige una respuesta" : ["Serpientes de agua", "Los peces", "Un pantano", "Pinguinos"],
    "Respuesta correcta" : "Los peces"
    }

Acertijo8 = {
    "Adivina adivinador" : "Te sigue a todas partes cuando hay luz, imita cada uno de tus pasos en silencio, pero desaparece por completo en la oscuridad. ¿Qué es?",
    "Elige una respuesta" : ["Un fantasma", "El reflejo", "La sombra", "La neblina"],
    "Respuesta correcta" : "La sombra"
    }

Acertijo9 = {
    "Adivina adivinador" : "Soy alta cuando soy joven y baja cuando soy vieja; con mi vida doy luz a la noche mientras derramo lágrimas sin sentir dolor.",
    "Elige una respuesta" : ["Una fogata", "Una vela", "Una linterna", "La luna"],
    "Respuesta correcta" : "Una vela"
    }

Acertijo10 = {
    "Adivina adivinador" : "Hablo sin tener boca y oigo sin tener oídos. No tengo cuerpo, pero cobro vida cuando tu voz cruza el lago",
    "Elige una respuesta" : ["El eco", "El agua", "Un árbol", "El silencio"],
    "Respuesta correcta" : "El eco"
    }

preguntas = [Acertijo1, Acertijo2, Acertijo3, Acertijo4, Acertijo5, Acertijo6, Acertijo7, Acertijo8, Acertijo9, Acertijo10]

def enviarPreguntas():
    acertijo_elegido = random.choice(preguntas)
    preguntas.remove(acertijo_elegido)

    print(acertijo_elegido["Adivina adivinador"])
    print("Opciones:")
    for opcion in acertijo_elegido["Elige una respuesta"]:
        print("-", opcion)

    return acertijo_elegido["Respuesta correcta"]


        
