# ejer15.py
# Archivo base para resolver el ejercicio.
# Completa el programa siguiendo el enunciado correspondiente.

# TODO: escribe tu solución aquí

from pathlib import Path

num_aulas = int(input("Numero de aulas: "))
num_pcs = int(input("Numero de PCs por aula: "))

total_general = 0

for a in range(1, num_aulas + 1):
    aula = f"AULA-{str(a).zfill(2)}"
    total_aula = 0

    for p in range(1, num_pcs + 1):
        pc = f"PC-{str(p).zfill(2)}"
        carpeta_pc = Path(aula) / pc

        if carpeta_pc.exists() and carpeta_pc.is_dir():
            for elemento in carpeta_pc.iterdir():
                if elemento.is_file() and elemento.suffix == ".log":
                    total_aula += 1

    print(f"{aula}: {total_aula} archivos .log")
    total_general += total_aula


print(f"Total general: {total_general} archivos .log")
