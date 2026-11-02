#Ejercicio 2: Prefijo y extracción de aula y número
#Pista: startswith, find y [:]
#Dada la etiqueta 'PC-AULA-23', verifica si empieza por 'PC-' (solo muestra True o False) y extrae 'AULA' y '23' usando find y [:] (troceado de cadenas). No uses condicionales; solo imprime las partes obtenidas.

cadena = "PC-AULA-23"

check = print(cadena.startswith("PC-"))

pos1 = cadena.find("-") ## 2
pos2 = cadena.find("-", pos1 +1) ## 7

subcadena1 = cadena[pos1 +1 : pos2]
print(subcadena1)

subcadena2 = cadena[pos2 +1 : ]
print(subcadena2)

