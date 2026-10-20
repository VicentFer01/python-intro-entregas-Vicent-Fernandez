#Realiza un algoritmo que calcule la potencia, para ello pide por teclado la base y el exponente. Pueden ocurrir tres cosas:
#El exponente sea positivo, sólo tienes que imprimir la potencia.
#El exponente sea 0, el resultado es 1.
#El exponente sea negativo, el resultado es 1/potencia con el exponente positivo


base = float(input("La base es: "))
exponenete = float(input("El exponente es: "))

if exponenete > 0:
    print(base * exponenete)
elif exponenete == 0:
    print("El resultado es 1")
elif exponenete < 0:
    potencia = base ** abs(exponenete)
    print(1 / potencia)
