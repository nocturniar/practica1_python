import random

words = {
    "general" : ["python", "programa"],
    "datos" : ["cadena", "entero", "lista", "variable"],
    "estructuras" : ["bucle", "funcion"]
}

guessed = []
attempts = 6
puntos = 6

print("¡Bienvenido al Ahorcado!")
print()

eleccion = ""

while eleccion not in words:
    print("Categorias disponibles: ")
    
    for categoria in words.keys():
        print(" - ", categoria)
        
    eleccion = input("Elegí una categoria: ").lower()
    
    if eleccion not in words:
        print("Esa categoria no existe, intenta de nuevo")
        
print(f"Se juega con la categoria {eleccion}")
print()

word = random.choice(words[eleccion])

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
        break

    print(f"Intentos restantes: {attempts}")
    print(f"Letras usadas: {', '.join(guessed)}")

    letter = input("Ingresá una letra: ").lower()
    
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
        puntos -= 1
    print()

else:
    print(f"¡Perdiste! La palabra era: {word}")
    
print(f"Total de puntos: {puntos}")
