import random 
palabras = ["python", "programacion", "ahorcado", "desarrollo", "computadora"]
# Selecciona una palabra al azar
palabra_ahorcado = random.choice(palabras)
# Crea una lista para mostrar las letras ocultas
oculta = ["_"] * len(palabra_ahorcado)
# Número de intentos permitidos antes de perder
intentos = 6
# Comienza el juego
print("Bienvenido al juego")
# El juego continúa hasta que el jugador adivine la palabra o se quede sin intentos
while intentos > 0 and "_" in oculta:
# Muestra el estado actual de la palabra y los intentos restantes
    print("Palabra: " + " ".join(oculta))
# Muestra los intentos restantes
    print(f"Intentos restantes: {intentos}")
# Solicita al jugador que ingrese una letra
    letra = input("Ingresa una letra: ").lower()
# Verifica si la letra ingresada está en la palabra del ahorcado
    if letra in palabra_ahorcado:
# Si la letra es correcta actualiza la lista oculta para mostrar la letra en su posición correspondiente
        for i in range(len(palabra_ahorcado)):
# Si la letra en la posición i de la palabra del ahorcado es igual a la letra ingresada actualiza la lista oculta en esa posición con la letra
# Esto permite mostrar la letra correcta en su posición correspondiente en la palabra oculta
            if palabra_ahorcado[i] == letra:
# Si la letra en la posición i de la palabra del ahorcado es igual a la letra ingresada actualiza la lista oculta en esa posición con la letra
                oculta[i] = letra
# Si la letra ingresada no está en la palabra del ahorcado reduce el número de intentos restantes en 1 y muestra un mensaje indicando que la letra es incorrecta
    else:
        intentos -= 1
        print("Letra equivocada.")