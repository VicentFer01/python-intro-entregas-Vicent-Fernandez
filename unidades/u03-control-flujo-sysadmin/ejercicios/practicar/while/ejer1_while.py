#Crea un programa que pida un número y calcule su factorial (El factorial de un número es el producto de todos los enteros entre 1 y el propio número y se representa por el número seguido de un signo de exclamación. Por ejemplo 5! = 1x2x3x4x5=120).


num1 = int(input("Numero: "))
counter=1
resultado=1


while counter <= num1:
    resultado = resultado * counter
    counter = counter +1
    

print(resultado)