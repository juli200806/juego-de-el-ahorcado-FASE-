

# Diccionario de palabras por categorías
import random


CATEGORIAS = {
    "tecnologia": [
        "python",
        "programacion",
        "desarrollo",
        "computadora",
        "algoritmo",
        "inteligencia",
        "servidor",
    ],
    "animales": [
        "elefante",
        "jirafa",
        "dinosaurio",
        "canguro",
        "murcielago",
        "rinoceronte",
    ],
    "paises": [
        "argentina",
        "colombia",
        "japon",
        "canada",
        "australia",
        "portugal",
    ],
import random

 
categorias = {"paises": ["argentina", "colombia", "japon", "canada", "australia", "portugal"],
    "tecnologia": ["python", "programacion", "desarrollo", "computadora", "algoritmo", "inteligencia", "servidor"],
    "animales": ["elefante", "jirafa", "dinosaurio", "canguro", "murcielago", "rinoceronte"]
}

    if __name__ == "__main__":
        jugar()
    


def obtener_palabra():
    """Solicita al usuario elegir una categoría y retorna una palabra secreta."""
    print("\nCategorías disponibles: tecnologia, animales, paises")
    while True:
        cat = input("Elige una categoría: ").lower().strip()
        if cat in CATEGORIAS:
            return random.choice(CATEGORIAS[cat]), cat
        print("Categoría no válida, intenta de nuevo.")
    



def jugar():
    """Ejecuta una ronda completa del juego del ahorcado."""
    palabra, categoria = obtener_palabra()
    letras_adivinadas = []
    intentos_maximos = len(ETAPAS) - 1
    intentos_fallidos = 0
    puntos = 100

    print(f"\n¡Adivina la palabra oculta de la categoría '{categoria}'!")

    while intentos_fallidos < intentos_maximos:
        print(ETAPAS[intentos_fallidos])

        # Construir el tablero con letras adivinadas o guiones
        tablero = [
            letra if letra in letras_adivinadas else "_" for letra in palabra
        ]
        print("\nPalabra:", " ".join(tablero))
        print(f"Letras usadas: {', '.join(letras_adivinadas)}")
        print(f"Puntos actuales: {puntos}")

        # Comprobar si el jugador ganó
        if "_" not in tablero:
            print(
                f"\n¡Felicidades, ganaste! Adivinaste '{palabra}' con {puntos}"
                " puntos."
            )
            return puntos

        # Pedir letra al usuario
        intento = input("Adivina una letra: ").lower().strip()

        # Validaciones de entrada
        if len(intento) != 1 or not intento.isalpha():
            print("Por favor, ingresa solo una letra.")
            continue

        # Comprobar si la letra ya fue usada
        if intento in letras_adivinadas:
            print("Ya has usado esa letra. Intenta con otra.")
            continue

        letras_adivinadas.append(intento)

        # Comprobar si la letra está en la palabra
        if intento in palabra:
            print("¡Bien hecho! La letra está en la palabra.")
        else:
            print("Lo siento, esa letra no está en la palabra.")
            intentos_fallidos += 1
            puntos -= 10