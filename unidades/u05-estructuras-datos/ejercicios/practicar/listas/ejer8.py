#Queremos guardar los nombres y las edades de los alumnos de un curso. Para ello utilizarás dos listas, una para nombres y otra para edades. Realiza un programa que introduzca el nombre y la edad de cada alumno. El proceso de lectura de datos terminará cuando se introduzca como nombre un asterisco (*) Al finalizar se mostrará los siguientes datos:

#Todos los alumnos mayores de edad (su nombre y edad).
#Los alumnos mayores, es decir, los que tienen más edad (su nombre y edad).


l_nombres = []
l_edades = []


while True:

    nombre = str(input("Nombre: "))

    if nombre == "*":
        break

    l_nombres.append(nombre)

    edad = int(input("Edad: "))

    if edad >= 18:
        l_edades.append(edad)
    else:
        l_nombres.remove(nombre)


print(l_nombres)
print(l_edades)