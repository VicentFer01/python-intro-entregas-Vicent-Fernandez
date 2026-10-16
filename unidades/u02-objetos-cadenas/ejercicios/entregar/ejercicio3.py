#Ejercicio 3: Partes de una ruta Windows
#Pista: find o index y [:]
#Dada una ruta como 'C:\\Users\\alumno\\Desktop\\proyecto', extrae: unidad 'C', usuario 'alumno' y carpeta 'Desktop' usando find/index y [:]. Imprime cada uno de los valores.3

ruta = 'C:\\Users\\alumno\\Desktop\\proyecto'

pos1 = ruta.find("\\") ## 2
pos2 = ruta.find("\\", pos1 +1) ## 8
pos3 = ruta.find("\\", pos2 +1) ## 15
pos4 = ruta.find("\\", pos3 +1) ## 23
pos4 = ruta.find("\\", pos4 +1) ## 23






subcadenaDisco = ruta[ : pos1 -1] ## C
subcadenaUsers = ruta[pos1 +1 : pos2] ## Users
subcadenaAlumno = ruta[pos2 +1 : pos3] ## alumno
subcadenaDesktop = ruta[pos3 +1 : pos4] ## Desktop






