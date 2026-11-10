while True:

    caracter = (input("Caracter: "))

    

    if len(caracter) != 1:
        continue


    if caracter in ("aeiouAEIOU"):
        print ("vocal")
    else:
        print ("no vocal")


    