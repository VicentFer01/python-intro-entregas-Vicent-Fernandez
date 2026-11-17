#Pide mediante un bucle while hostnames al usuario hasta que escriba FIN.

#Cuenta cuántos has introducido y muestra el total al final.

#No uses listas; solo un contador y cadenas

counter = -1
while True:
    counter = counter + 1

    hostname = input("hostname: ")



    if hostname == "FIN":
        print(counter)
        break