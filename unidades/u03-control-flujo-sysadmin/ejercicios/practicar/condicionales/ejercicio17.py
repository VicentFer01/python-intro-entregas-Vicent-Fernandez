#Realiza un programa que pida por teclado el resultado (dato entero) obtenido al lanzar un dado de seis caras y muestre por pantalla el número en letras (dato cadena) de la cara opuesta al resultado obtenido.

resultado = int(input("Introduce el resultado obtenido al lanzar el dado (1-6): "))

if 1 <= resultado <= 6:
    if resultado == 1:
        cara_opuesta = "seis"
    elif resultado == 2:
        cara_opuesta = "cinco"
    elif resultado == 3:
        cara_opuesta = "cuatro"
    elif resultado == 4:
        cara_opuesta = "tres"
    elif resultado == 5:
        cara_opuesta = "dos"
    elif resultado == 6:
        cara_opuesta = "uno"
        
    print(f"La cara opuesta al {resultado} es el: {cara_opuesta}")
