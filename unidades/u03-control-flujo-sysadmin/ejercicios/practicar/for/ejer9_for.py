#Escribe un programa que pida el límite inferior y superior de un intervalo. Si el límite inferior es mayor que el superior lo tiene que volver a pedir. A continuación, se van introduciendo números hasta que introduzcamos el 0. Cuando termine el programa dará las siguientes informaciones:

#La suma de los números que están dentro del intervalo (intervalo abierto).
#Cuantos números están fuera del intervalo.
#Se informa si hemos introducido algún número igual a los límites del intervalo.



for i in range(100):
    inferior = int(input("Inferior: "))
    superior = int(input("SUperior: "))

    if inferior > superior:
        continue

    if inferior < superior:
        break


contador = 0
resultado = 0
numeroFueraRango = 0

for i in range(100):
    num = int(input("Numero: "))

    if num > inferior and num < superior:
        resultado = resultado + num
    else:
        numeroFueraRango += 1

    print(f"Total suma:  {resultado}")
    print(f"Numeros fuera de rango: {numeroFueraRango}")



    if num == 0:
        break