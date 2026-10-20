#Crea un programa que pida al usuario dos números y muestre su división si el segundo no es cero, o un mensaje de aviso en caso contrario.

num1 = int(input("Numero1: "))
num2 = int(input("Numero2: "))

if num2 == 0:
    print ("El numero es cero, no se puede dividir")
else:
    division = print(num1 / num2)