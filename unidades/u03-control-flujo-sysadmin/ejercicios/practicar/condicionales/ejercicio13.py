#Escribe un programa que pida una fecha (día, mes y año) y diga si es correcta. Nota: debes tener en cuenta que cada mes tiene un número de días y también existen variaciones si el año es bisiesto.

dia = input("Dia: ")
mes = input("Mes: ")
año = input("Año: ")
año_bisiesto=False

if mes == 1 or mes == 3 or mes == 5 or mes == 7 or mes == 8 or mes == 10 or mes == 12:
    dias_maximos = 31

if mes == 4 or mes == 6 or mes == 9 or mes == 11:
    dias_maximos = 30

elif mes == 2:
    if (año % 4 == 0 and año % 100 != 0) or (año % 400 == 0):
        año_bisiesto = True
        dias_maximos = 29
    else:
        dias_maximos = 28

else:
    print("Fecha incorrecta")




if dia >= 1 and dia <= dias_maximos:
    print("Fecha valida")

else:
    print("Fecha incorrecta")



