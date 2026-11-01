# ejercicio8.py
# Archivo base para resolver el ejercicio.
# Completa el programa siguiendo el enunciado correspondiente.

# TODO: escribe tu solución aquí

from pathlib import Path
import sys

if len(sys.argv) < 2:
  print("Debes proporcionar el nombre del archivo")
  sys.exit(1)

nombre_archivo = sys.argv[1]
archivo_path = Path(nombre_archivo)

if not archivo_path.exists():
  print(f"El archivo '{nombre_archivo}' no existe en la ruta actual.")
  sys.exit(1)

tamanio_bytes = archivo_path.stat().st_size
limite_mb = 1_048_576 

if tamanio_bytes >= limite_mb:
  print("GRANDE")
else:
  print("PEQUEÑO")