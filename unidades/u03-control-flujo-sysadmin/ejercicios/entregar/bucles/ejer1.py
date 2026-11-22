#Recorre el directorio actual y cuenta cuántos archivos terminan en .log.
#Muestra el total encontrado.
#Librerías: from pathlib import Path

import os
contador = 0

lista = os.listdir(".")

for file in lista:
    if file.endswith(".log"):
        contador += 1
        print(f"Total .log -> {contador} ")
        print(file)
