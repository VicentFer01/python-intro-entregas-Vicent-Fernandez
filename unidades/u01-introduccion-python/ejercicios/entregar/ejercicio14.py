#Dado un número entero de dos cifras, diseñe un algoritmo que permita obtener el número invertido utilizando operaciones aritméticas. Ejemplo, si se introduce 23 que muestre 32.

num = int(input("Introduce el numero de dos cifras"))

num1 = num // 10
num2 = num % 10


print(f"El numero invertido es {num2}{num1}")
