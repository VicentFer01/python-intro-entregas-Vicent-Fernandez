#Escribir un programa que imprima todos los números pares entre dos números que se le pidan al usuario.

num1 = int(input("Numero 1: "))
num2 = int(input("Numero 2: "))
contador = num1

for i in range(num1, num2 + 1):
    if i % 2 == 0:
        print(i)


