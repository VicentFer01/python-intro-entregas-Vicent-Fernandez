#Escribir un programa que convierta un valor dado en grados Fahrenheit a grados Celsius. Recordar que la fórmula para la conversión es:
#C = (F-32) * 5/9

fahren = int(input("Escribe los grados en Fahrenheit \n")) 

celsius = ((fahren - 32) * 5/9)

print(f"Los grados en celsius es {celsius:.2f}")