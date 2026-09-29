#Escribir un algoritmo para calcular la nota final de un estudiante, considerando que: por cada respuesta correcta 5 puntos, por una incorrecta -1 y por respuestas en blanco 0. Imprime el resultado obtenido por el estudiante.

correctas = int(input("Total correctas: "))
incorrectas = int(input("Total incorrectas: "))
vacias = int(input("vacias:"))

total_correctas = correctas * 5
total = total_correctas - incorrectas

print(f"La nota total es {total}")