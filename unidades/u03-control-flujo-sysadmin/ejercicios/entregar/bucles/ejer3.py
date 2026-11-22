#Pide mediante un bucle while hostnames al usuario hasta que escriba FIN.

#Cuenta cuántos has introducido y muestra el total al final.

#No uses listas; solo un contador y cadenas

counter = -1
while True:

    hostname = input("hostname: ")
    counter = counter + 1


    if hostname == "FIN":
        print(f"Has tardado estos intentos {counter}")
        break