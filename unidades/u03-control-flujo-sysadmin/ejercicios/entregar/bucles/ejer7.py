#Pide al usuario un nombre de archivo hasta que exista en el directorio actual.
#Cuando exista, muestra su tamaño en bytes y termina el programa.
#Librerías: from pathlib import Path

from pathlib import Path

while True:
    file = input("Archivo: ")
    ruta = Path(file)

    if ruta.is_file():
        print(ruta)
        print(ruta.stat().st_size)
        break