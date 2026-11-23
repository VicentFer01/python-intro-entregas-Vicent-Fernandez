#Vamos a crear una carpeta para un aula determinada, y dentro de esa carpeta, crearemos una carpeta para cada PC.
#Pide el nombre del aula (texto cualquiera) y un número de equipos M.
#Crea las carpetas: <AULA>/PC-01, <AULA>/PC-02 ... <AULA>/PC-0M utilizando la librería pathlib.
#Usa un bucle for para generar los números de los PCs formateados con dos dígitos mediante la función zfill.
#Tanto si ya existe la carpeta como si no, debes indicarlo. En caso de que la carpeta no exista la creas.
#Librerías: from pathlib import Path

from pathlib import Path

nombre_aula = str(input("Nombre aula: "))
n_equipos = int(input("Total equipos:"))


for i in range(n_equipos):
    ruta = Path.cwd()
    carpeta_pc = Path(f"{nombre_aula}/PC{i}")

    if carpeta_pc.exists:
        print(f"Carpeta {carpeta_pc} ya creada")
    else:
        carpeta_pc.mkdir(parents=True, exist_ok=True)
        print("Carpeta creada")

