#Pide un número N por teclado y crea carpetas backup_1 ... backup_N en el directorio actual.
#Si alguna ya existe, no pasa nada. Indica para cada carpeta si la creas o si ya existía.
#Librerías: from pathlib import Path

from pathlib import Path

n = int(input("Carpetas: "))


for i in range(n):
    carpeta = Path(f"backup_{i}")

    if carpeta.exists():
        print(f"Carpeta {i} ya existe")

    else:
        carpeta.mkdir
        print(f"Carpeta {i} creada ")



