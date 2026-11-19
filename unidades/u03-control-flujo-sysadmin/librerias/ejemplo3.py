from pathlib import Path

archivo = Path("informe.log")


if archivo.exists():
    datos = archivo.stat()
    print(datos.st_size)
    print(datos.st_mtime)
