#Solicita al usuario que escriba una frase. Luego:
#Reemplaza todas las vocales (a, e, i, o, u) con asteriscos (*).
#Imprime la frase original y la frase modificada.

frase = input("Introduce una frase: ")

modificada = frase.replace("a", "*").replace("e", "*").replace("i", "*").replace("o", "*").replace("u", "*") # esto lo he buscado con ia porque con los apuntes no sabia como hacerlo

print(frase)
print(modificada)
