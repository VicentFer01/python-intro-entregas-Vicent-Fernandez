#Programa que pida números hasta que se introduzca un cero. Debe imprimir la suma y la media de todos los números introducidos.

resultado = 0
contador = 0
limite = 100

for i in range(limite):
    
    numero = int(input("Numeros:"))

    if numero == 0:     
        break


    contador = contador + 1
    resultado = resultado + numero
    



media = resultado / contador
print(f"Resultado de suma {resultado}")
print(f"Media: {media}")
 