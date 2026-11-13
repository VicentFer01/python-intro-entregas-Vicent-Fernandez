#Escribe un programa que diga si un número introducido por teclado es o no primo. Un número primo es aquel que sólo es divisible entre él mismo y la unidad. Utiliza la estructura for-else.

#ota: Es suficiente probar hasta la raíz cuadrada del número para ver si es divisible por algún otro número.

import math

num = int(input("Numero: "))


if num <= 1:
    print ("No es primo")

elif num == 2:
    print("Es primo")

elif num % 2 == 0:
    print ("No es primo")

else:
    for i in range(3, int(math.sqrt(num)) + 1, 2):
        if num % i == 0:
            print("No es primo")
            break
        else:
            print("Es primo")



        