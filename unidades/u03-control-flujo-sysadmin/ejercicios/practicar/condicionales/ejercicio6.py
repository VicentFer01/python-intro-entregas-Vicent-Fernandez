#Programa que lea una cadena por teclado y compruebe si es todo mayúsculas.

cadena = str(input("Introduce una cadena: "))

if cadena.isupper():
    print("La cadena está en mayusculas")
else:
    print("La cadena no está en mayusculas")
