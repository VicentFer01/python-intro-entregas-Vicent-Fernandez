#Escribe un programa que pida un número entero entre uno y doce e imprima el número de días que tiene el mes correspondiente.

num = int(input("Introduce numero 1-12: "))

if num == 1 or num == 3 or num == 5 or num == 7 or num == 8 or num == 10 or num == 12:
   print("Tiene 31 dias") 
elif num == 4 or num == 6 or num == 9 or num == 11:
   print("Tiene 30 dias")
elif num == 2:
   print("Tiene 28 dias")
else:
   print("Numero no valido")    