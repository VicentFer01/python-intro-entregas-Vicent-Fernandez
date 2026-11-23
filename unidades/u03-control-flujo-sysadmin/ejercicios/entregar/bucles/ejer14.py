# ejer14.py
# Archivo base para resolver el ejercicio.
# Completa el programa siguiendo el enunciado correspondiente.

# TODO: escribe tu solución aquí

from pathlib import Path

anio = int(input("Año: "))
mes_inicial = int(input("Mes inicial (1-12): "))
mes_final = int(input("Mes final (1-12): "))
num_dias = int(input("Número de días por mes: "))

for mes in range(mes_inicial, mes_final + 1):
    mm = f"{mes:02d}"
    for dia in range(1, num_dias + 1):
        dd = f"{dia:02d}"
        carpeta = Path("backups") / str(anio) / mm / f"dia_{dd}"
        carpeta.mkdir(parents=True, exist_ok=True)
        print(carpeta)