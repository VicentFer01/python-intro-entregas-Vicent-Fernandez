#Solicita al usuario que escriba una oración y una palabra. Muestra si la palabra proporcionada está o no dentro de la oración utilizando el operador in. Muestra el resultado como True o False.

oracion = input("Introduce una oración: ")
palabra = input("Introduce una palabra: ")
print("¿La palabra está en la oración?", palabra in oracion)
