#Ejercicio 1: Normalizar hostname de aula
#Pista: strip y replace
#Dado el texto '   pc -- aula -  07  \n' debes convertirlo a 'PC-AULA-07' sin usar condicionales ni bucles. Imprime el resultado

cadena = '  pc -- aula -  07  \n'

limpio = cadena.strip()
remplazo = limpio.replace(" ", "" )
guiones = remplazo.replace("--", "-")
upper = guiones.upper()
print(upper)    