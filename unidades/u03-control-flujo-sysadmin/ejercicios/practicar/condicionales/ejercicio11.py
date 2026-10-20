#Programa que lea 3 datos de entrada A, B y C. Estos corresponden a las dimensiones de los lados de un triángulo. El programa debe determinar qué tipo de triangulo es, teniendo en cuenta los siguiente:
#Si se cumple Pitágoras entonces es triángulo rectángulo
#Si sólo dos lados del triángulo son iguales entonces es isósceles.
#Si los 3 lados son iguales entonces es equilátero.
#Si no se cumple ninguna de las condiciones anteriores, es escaleno.

a = float(input("A: "))
b = float(input("B: "))
c = float(input("C: "))

if a > b and a > c:
    hipotenusa = a
    cateto1 = b
    cateto2 = c
elif b > a and b > c:
    hipotenusa = b
    cateto1 = a
    cateto2 = c
elif c > a and c > b:
    hipotenusa = c
    cateto1 = a
    cateto2 = b

if (cateto1 ** 2 + cateto2 ** 2, 5) == round(hipotenusa ** 2, 5):
    print("Es un triangulo rectangulo")
else:
    print("No es un triangulo rectangulo")