#Realiza un programa que reciba una cantidad de minutos y muestre por pantalla a cuantas horas y minutos corresponde. Por ejemplo: 1000 minutos son 16 horas y 40 minutos.

mins = int(input("Escribe la cantidad de minutos \n"))

horas = (mins // 60)
mins_restantes = mins % 60

print(f"La cantidad de horas es {horas} y los minutos restantes son {mins_restantes}")