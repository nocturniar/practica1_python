import random

words = {
    "general": ["python", "programa"],
    "datos": ["cadena", "entero", "lista", "variable"],
    "estructuras": ["bucle", "funcion"]
}

print("¡Bienvenido al Ahorcado!")
print()

eleccion = ""

# bucle para elegir y verificar q exista una categoria
while eleccion not in words:
    print("Categorias disponibles: ")

    for categoria in words.keys():
        print(" - ", categoria)

    eleccion = input("Elegí una categoria: ").lower()

    if eleccion not in words:
        print("Esa categoria no existe, intenta de nuevo")

print(f"Se juega con la categoria {eleccion}")
print()

palabras_categoria = random.sample(words[eleccion], len(words[eleccion]))

# contador que lleva cuántas palabras ya se usaron
cont = 0

puntos = 0

for word in palabras_categoria:
    guessed = []
    attempts = 6
    puntos_ronda = 6  # puntos_ronda comienza en 6 y se descuenta por errores

    while attempts > 0:
        # Mostrar progreso: letras adivinadas y guiones para las que faltan
        progress = ""
        for letter in word:
            if letter in guessed:
                progress += letter + " "
            else:
                progress += "_ "

        print(progress)

        if "_" not in progress:
            print("¡Ganaste!")
            print()
            break

        print(f"Intentos restantes: {attempts}")
        print(f"Letras usadas: {', '.join(guessed)}")

        letter = input("Ingresá una letra: ").lower()

        # verificacion de entrada
        if len(letter) != 1 or not letter.isalpha():
            print("Entrada no válida")
            continue

        if letter in guessed:
            print("Ya usaste esa letra.")
        elif letter in word:
            print("¡Bien! Esa letra está en la palabra.")
            guessed.append(letter)
        else:
            print("Esa letra no está en la palabra.")
            guessed.append(letter)
            attempts -= 1
            puntos_ronda -= 1
        print()

    else:
        print(f"¡Perdiste! La palabra era: {word}")

    cont += 1

    puntos += puntos_ronda

    print(f"Puntos obtenidos en esta ronda: {puntos_ronda}")
    print()

    # condicion para preguntar al jugador si quiere seguir jugando
    # pregunta si el jugador quiere seguir, mientras queden palabras disponibles
    if cont < len(palabras_categoria):

        seguir = input("Querés seguir jugando? Ingrese (s/n) ").lower()

        # validacion de entrada
        while seguir not in ["s", "n"]:
            seguir = input("Ingrese únicamente (s/n): ").lower()

        if seguir == "n":
            print("Gracias por jugar")
            break
    else:
        print("No hay más palabras en la categoria")
        print()

print(f"Total de puntos: {puntos}")
