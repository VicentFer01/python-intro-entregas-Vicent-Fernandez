#Escribe un programa que pida un nombre de usuario y una contraseña y si se ha introducido “pepe” y “asdasd” se indica “Has entrado al sistema”, sino se da un error.

user = input("User: ")
password = input("Password: ")

user_valido = "pepe"
pass_valida = "asdasd"

if user == user_valido and password == pass_valida:
    print("Has entrado al sistema")
elif user != user_valido and password != pass_valida:
    print("Credenciales incorrectas")
