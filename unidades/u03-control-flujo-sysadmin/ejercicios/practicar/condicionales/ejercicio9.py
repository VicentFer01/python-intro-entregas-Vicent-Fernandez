#Algoritmo que pida tres números y los muestre ordenados (de mayor a menor)

num1 = float(input("num1: "))
num2 = float(input("num2: "))
num3 = float(input("num3: "))

if num1 > num2 and num1 > num3:
    if num2 > num3:
        print(num1, num2, num3)
    elif num3 > num2:
        print(num1, num3, num2)
if num2 > num1 and num2 > num3:
    if num1 > num3:
        print(num2, num1, num3)
    elif num3 > num2:
        print(num2, num3, num1)
if num3 > num1 and num3 > num2:
    if num2 > num1:
        print(num3, num2, num1)
    elif num3 > num2:
        print(num3, num1, num2)

