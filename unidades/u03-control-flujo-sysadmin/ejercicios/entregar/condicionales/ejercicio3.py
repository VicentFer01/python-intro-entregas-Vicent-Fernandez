# ejercicio3.py
# Archivo base para resolver el ejercicio.
# Completa el programa siguiendo el enunciado correspondiente.

# TODO: escribe tu solución aquí

from pathlib import Path
import sys
from datetime import datetime
import random
import string


contraseña = random.choice(string.ascii_letters)


hoy = datetime.today
hora = datetime.hour
ruta = Path(".")

version =  sys.version
plataforma = sys.platform

if len(sys.argv < 2):
    sys.exit

cadena = "PC-01-03-05"

pos1 = cadena.find("-") # 2
pos2 = cadena.find("-", pos1 +1 , ) #5
print(pos2)