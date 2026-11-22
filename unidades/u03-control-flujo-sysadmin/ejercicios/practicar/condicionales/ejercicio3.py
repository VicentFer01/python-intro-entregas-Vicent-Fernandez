#Escribe un programa que lea un número e indique si es par o impar.

num = int(input("Introduce numero: "))

if num % 2 == 0:
    print("El numero es par")
elif num % 2 != 0:
    print("El numero no es par")