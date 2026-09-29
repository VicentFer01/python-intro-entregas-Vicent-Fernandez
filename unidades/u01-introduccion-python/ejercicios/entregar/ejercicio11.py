#Pide al usuario dos números y muestra la “distancia” entre ellos (el valor absoluto de su diferencia, de modo que el resultado sea siempre positivo).

num1 = float(input("Introduce el numero 1: "))
num2 = float(input("Introduce el numero 2: "))

distancia = abs(num1 - num2)
print(f"La distancia entre los dos números es: {distancia}")

