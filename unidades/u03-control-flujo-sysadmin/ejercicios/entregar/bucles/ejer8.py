#Muestra un menú en bucle con opciones:

# 1) Listar archivos del directorio actual 2) Crear carpeta 'logs' 3) Salir

#Usa while True y condicionales para implementar cada una de las opciones.

#Librerías: from pathlib import Path

from pathlib import Path


while True:

    print("1. Listar archivos del directorio actual")
    print("2. Crear carpeta logs")
    print("3. Salir")

    entrada = int(input("Opcion:"))

    if entrada == 1:
        ruta = Path.cwd()
        for file in ruta.iterdir():
            print(file)

    elif entrada == 2:
        ruta = Path.cwd()
        nombre_carpeta =  ruta / "logs"

        if not nombre_carpeta.exists():
            nombre_carpeta.mkdir()
            print("Carpeta creada")
        else:
            print("Carpeta ya existe")

    elif entrada == 3:
        break

    else: 
        print("Bloque no valido")
    