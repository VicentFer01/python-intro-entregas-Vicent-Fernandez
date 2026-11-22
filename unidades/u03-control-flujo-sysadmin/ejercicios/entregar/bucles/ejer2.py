#Recorre el directorio actual y suma el tamaño (en bytes) de todos los ficheros .log.
#Muestra la suma y, si es mayor o igual que 1 MB, imprime ALTO VOLUMEN, si no, imprime OK.
#Librerías: from pathlib import Path

from pathlib import Path
total = 0


for file in Path(".").iterdir():

    if file.name.endswith(".log"):
        datos = file.stat()
        tamaño = datos.st_size
        total = total + tamaño

        mb = total / (1024 * 1024)

        if mb > 1:
            print("ALTO VOLUMEN")
        else:
            print("OK")

print(f"Total mb -> {mb}")