#Realiza un programa que cree 2 listas de cinco enteros cada una, y pida sus valores por teclado. A continuación, debe unir las 2 listas en una lista resultado e imprimir sus valores

import random

l_uno =  ['0'] * 5
l_dos = ['0'] * 5


print("Valores lista 1: ")
for i in range(len(l_uno)):
    l_uno[i] = input(f"Valor {i}: ")


print ("Valores lista 2:")
for i in range(len(l_dos)):
    l_dos[i] = input(f"Valor {i}: ")

l_combinada = l_uno + l_dos




print("Combinada")
print(l_combinada)



