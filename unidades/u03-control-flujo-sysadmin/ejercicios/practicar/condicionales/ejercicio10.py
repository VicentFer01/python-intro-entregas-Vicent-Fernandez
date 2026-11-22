#Algoritmo que pida los puntos centrales x1, y1, x2, y2 y los radios r1, r2 de dos circunferencias y las clasifique en uno de estos estados: exteriores, tangentes exteriores, secantes, tangentes interiores, interiores o concéntricas. Nota: podéis buscar por Internet qué significa cada uno de estos estados o incluso dibujos.
import math

x1 = float(input("x1: "))
y1 = float(input("y1: "))
x2 = float(input("x2: "))
y2 = float(input("y2: "))

r1 = float(input("r1: "))
r2 = float(input("r2; "))

distancia = math.sqrt((x2 - x1) ** 2 + (y2 -y1) ** 2)

if d == 0 and r1 == r2:
    print("Las circunferencias son iguales (coincidentes).")
elif d == 0:
    print("Las circunferencias son concéntricas.")
elif d > r1 + r2:
    print("Las circunferencias son exteriores.")
elif d == r1 + r2:
    print("Las circunferencias son tangentes exteriores.")
elif d == abs(r1 - r2):
    print("Las circunferencias son tangentes interiores.")
elif d < abs(r1 - r2):
    print("Las circunferencias son interiores.")
else: # abs(r1 - r2) < d < r1 + r2
    print("Las circunferencias son secantes.")
## hecho con ia 

