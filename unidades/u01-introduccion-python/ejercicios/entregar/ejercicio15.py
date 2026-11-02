#Dadas dos variables numéricas A y B, que el usuario debe teclear, se pide realizar un algoritmo que intercambie los valores de ambas variables y muestre cuanto valen al final las dos variables.


numA = int(input("Valor A: "))
numB = int(input("Valor B: "))


C = numA
D = numB
numA = D
numB = C

print(f"A es {numA} y B es {numB}")