#Realizar un algoritmo que lea un número y que muestre su raíz cuadrada y su raíz cúbica. Utiliza potencias para ello.

num1 = float(input("Introduce el numero"))

raiz_quadrada = num1 ** (1/2)
raiz_cubica = num1 ** (1/3)

print(f"La raiz cuadrada es {raiz_quadrada:.2f}")
print(f"La raiz cubica es {raiz_cubica:.2f}")