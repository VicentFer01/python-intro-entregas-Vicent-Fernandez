#Programa que pida números hasta que se introduzca un cero. Debe imprimir la suma y la media de todos los números introducidos.

resultado=0
contador=-1


while True:
    numeros = int(input("Numeros:"))
    contador = contador + 1

    resultado = resultado + numeros
   
    if numeros == 0:
        
        break

media = resultado / contador
print(f"Resultado de suma {resultado}")
print(f"Media: {media}")
