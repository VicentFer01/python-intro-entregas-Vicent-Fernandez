#Hacer un programa que inicialice una lista de 10 números con valores aleatorios, y posteriormente ordene los elementos de menor a mayor en la misma lista utilizando una función concreta. Deberá mostrarse la lista original y la ordenada.

import random


l =  ['0'] * 10

for i in range(len(l)):
    l[i] = random.randint(1 , 10)

print(l)
print("Lita ordenada")
l_ordenada = sorted(l)
print(l_ordenada)