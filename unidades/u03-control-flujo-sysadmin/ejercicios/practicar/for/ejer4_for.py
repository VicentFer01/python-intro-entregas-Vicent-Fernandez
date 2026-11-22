#Programa que pida caracteres e imprima VOCAL si son vocales y NO VOCAL en caso contrario, el programa termina cuando se introduce un espacio. Cuando pidas el carácter, asegúrate de que el usuario solo introduce un carácter (y no varios) con un bucle.


for i in range(100):
    
    caracter = input("Introduce caracter:")


    if caracter == " ":
           print("Saliendo..")
           break

     
    if len(caracter) != 1:
            continue
    
    if caracter in ("aeiouAEIOU"):
            print ("vocal")
    else:
            print ("no vocal")
