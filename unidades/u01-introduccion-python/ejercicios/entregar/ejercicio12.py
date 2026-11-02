#Pide al usuario dos pares de números x1, y1 y x2, y2, que representen dos puntos en el plano. Calcula y muestra la distancia entre ellos.
import math
x1 = float(input("Introduce el valor de x1 \n"))
y1 = float(input("Introduce el valor de y1 \n"))

x2 = float(input("Introduce el valor de x2 \n"))
y2 = float(input("Introduce el valor de y2 \n"))

distancia = (math.sqrt((x2 - x1) * 2 + (y2 - y1) * 2))

print(f"La distancia es {distancia:.2f}")
