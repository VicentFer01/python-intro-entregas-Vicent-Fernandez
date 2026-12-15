#Queremos guardar la temperatura mínima y máxima de los 7 días de la semana pasada en dos listas. Para ello pide las temperaturas por teclado. Realiza un programa que dé la siguiente información:

#Calcule la temperatura media de cada día.

#Calcule los días con menos temperatura.

#Lea una temperatura por teclado y se muestre los días cuya temperatura máxima coincide con ella. Si no existe ningún día se mostrará un mensaje informativo.

l_maxima = []
l_minima = []

l_media = []

for i in range(1,8):
    temperatura = input(f"Temperatura minima dia {i}: ")
    l_minima.append(temperatura)


for i in range(1,8):
    temperatura = input(f"Temperatura maxima dia {i}: ")
    l_maxima.append(temperatura)


for i in range(7):
    l_media.append((int(l_maxima[i]) + int(l_minima[i]) ) / 2)

print(l_media)


    
