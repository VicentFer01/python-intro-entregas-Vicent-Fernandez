#Escribir un programa que imprima todos los números pares entre dos números que se le pidan al usuario.


num1 = int(input("Numero 1: "))
num2 = int(input("Numero 2: "))
contador = num1

while contador < num2:

    contador += 1

    if contador % 2 != 0:
        contador += 1


    print(contador)
