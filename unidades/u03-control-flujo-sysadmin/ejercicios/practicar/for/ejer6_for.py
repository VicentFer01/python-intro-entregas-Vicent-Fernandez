##Realizar un programa que muestre la tabla de multiplicar de un número introducido por teclado.

num = int(input("Numero: "))


for i in range(1 , 11):
    resultado = num * i
    print(f"{num} * {i} = {resultado}")

