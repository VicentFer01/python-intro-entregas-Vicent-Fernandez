#Dados los catetos de un triángulo rectángulo, calcular su hipotenusa.

import math


print("Introduce el cateto 1")
cateto1 = float(input())
print("Introduce el cateto 2")
cateto2 = float(input())

hipotenusa = math.sqrt(cateto1**2 + cateto2**2)
print(hipotenusa)