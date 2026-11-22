#Crea un programa que permita adivinar un número. La aplicación genera un número aleatorio del 1 al 100 (utiliza la librería random). A continuación, va pidiendo números y va respondiendo si el número a adivinar es mayor o menor que el introducido, además de los intentos que te quedan (tienes 10 intentos para acertarlo). El programa termina cuando se acierta el número (además te dice en cuantos intentos lo has acertado), si se llega al límite de intentos te muestra el número que había generado.


import random


num = random.randint(1, 100)
contador = 0


for i in range(100):
    guess = int(input("Guess: "))
    contador += 1
    restantes = 10 - contador


    if contador > 10:
        print(f"Te has quedado sin intentos, numero era {num}")
        break

    if guess > num:
        print(f"El numero es mas pequeño, te quedan {restantes} intentos")
        continue

    if guess < num:
        print(f"El numero es mas grande, te quedan {restantes} intentos")
        continue

    if guess == num:
        print("Has acertado el numero")
        break