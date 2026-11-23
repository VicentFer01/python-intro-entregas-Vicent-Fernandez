#Pide una contraseña repetidamente hasta que cumpla los siguientes criterios: - Tiene al menos 6 caracteres - Contiene al menos un dígito

#Usa un bucle whilepara repetir la contraseña y un for para comprobar si algún carácter es dígito.


while True:

    passwd = input("Passwd: ")


    if len(passwd) < 6:
        print("Pass no valida")
        continue

    if not passwd.isalnum:
        print("Pass no valida")
        continue

    if len(passwd) > 6 and passwd.isalnum:
        print("Pass valida")
        break
