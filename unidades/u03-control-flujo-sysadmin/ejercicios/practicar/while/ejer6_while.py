#Realizar un programa que muestre la tabla de multiplicar de un número introducido por teclado.


num = int(input("Numero: "))
contador = 1

while contador <= 10:
    resultado = num * contador
    print(f"{num} * {contador} = {resultado}")
    contador += 1
