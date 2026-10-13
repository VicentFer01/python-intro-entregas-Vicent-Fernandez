#Crea un programa que:
#Solicite al usuario que escriba un carácter.
#Muestra el valor Unicode del carácter utilizando ord().
#Solicite al usuario que escriba un número entre 32 y 126.
#Muestra su representación ASCII utilizando chr()

caracter = input("Introduce un caracter: ")
print("El valor Unicode del caracter es:", ord(caracter))

numero = int(input("Introduce un número entre 32 y 126: "))
print("La representación ASCII del número es:", chr(numero))
