#Realizar un programa que pida números (se pedirá por teclado la cantidad de números a introducir). El programa debe informar de cuantos números introducidos son mayores que 0, menores que 0 e iguales a 0.


total_nums = int(input("Total numeros a introducir: "))
counter = 0
negativos = 0
positivos = 0
ceros = 0

while True:
    numeros = int(input("Numeros:"))
    counter += 1

    if numeros < 0:
        negativos += 1

    if numeros > 0:
        positivos += 1

    if numeros == 0:
        ceros += 1
    

    if counter == total_nums:
        print(f"Positivos: {positivos}")
        print(f"Negativos: {negativos}")
        print(f"Negativos: {negativos}")

        



        break


