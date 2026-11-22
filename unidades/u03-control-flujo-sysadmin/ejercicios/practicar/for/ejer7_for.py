#Escribe un programa que, dados dos números, uno real (base) y un entero positivo (exponente), saque por pantalla el resultado de la potencia. No se puede utilizar el operador de potencia. Para pedir el exponente, utiliza un bucle en el que obligues al usuario a introducir un número positivo.

base = int(input("Base: "))


for i in range(100):
    exponente = int(input("Exponenete: "))

    if not exponente > 0:
        continue
         
    contador = 0
    resultado = 1
   
    while contador < exponente:
        resultado = resultado * base
        contador += 1

    print(f"El resultado de la potencia es {resultado}")
    break


