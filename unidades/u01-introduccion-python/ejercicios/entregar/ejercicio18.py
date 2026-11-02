#Pedir el nombre y los dos apellidos de una persona y mostrar las iniciales.

nombre = str(input("Introduce tu nombre: "))
ape1 = str(input("Introduce tu primer apellido: "))
ape2 = str(input("Introduce tu segundo apellido: "))

inicial1 = nombre[0]
inicial2 = ape1[0]
inicial3 = ape2[0]

print(f"TUs iniciales son {inicial1}{inicial2}{inicial3}")