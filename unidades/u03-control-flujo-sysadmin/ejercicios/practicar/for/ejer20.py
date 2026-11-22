#Crea un programa que muestre en pantalla los N primeros número primos. Se pide por teclado la cantidad de números primos que queremos mostrar. Utiliza un bucle while y dentro un bucle for.

n = int(input("Primos total: "))

contador = 0
numero = 2

print(f"Los primeros {n} numeros primos son:")

while contador < n:
    for i in range(2, numero):
        if numero % i == 0:
            break
    else:
        print(numero)
        contador += 1
        
    numero += 1