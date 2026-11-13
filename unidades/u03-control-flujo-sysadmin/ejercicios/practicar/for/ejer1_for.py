#Realiza los 10 ejercicios que realizaste con el bucle while pero utilizando solo el bucle for.
#Crea un programa que pida un número y calcule su factorial (El factorial de un número es el producto de todos los enteros entre 1 y el propio número y se representa por el número seguido de un signo de exclamación. Por ejemplo 5! = 1x2x3x4x5=120).

num = int(input("Numero: "))

resultado = 1

for counter in range(1, num + 1):
    resultado = resultado * counter
    counter = counter +1
        
    
print(resultado)

