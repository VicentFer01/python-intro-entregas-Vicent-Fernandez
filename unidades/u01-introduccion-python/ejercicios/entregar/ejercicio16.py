#Dos vehículos viajan a diferentes velocidades (v1 y v2) y están distanciados por una distancia d. El que está detrás viaja a una velocidad mayor. Se pide hacer un algoritmo para ingresar la distancia entre los dos vehículos (km) y sus respectivas velocidades (km/h) y con esto determinar y mostrar en que tiempo (minutos) alcanzará el vehículo más rápido al otro.

v1 = float(input("Introduce la velocidad 1: "))
v2 = float(input("Introduce la velocidad 2 (coche rapido): "))

d = float(input("Introduce la distancia: "))

t = d / (v2 - v1) 

t_min = t * 60
print(f"El tiempo que tardara en alcanzar el coche lento es de {t_min:.2f} minutos")


