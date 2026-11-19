#Ejercicio 1: Alerta por uso de disco #Pistas: shutil.disk_usage, sys.argv
#Pide (por argumento) un umbral de uso de disco en porcentaje (por ejemplo, 85). Obtén el uso de disco de la raíz y muestra:
#"ALERTA" si el porcentaje es mayor o igual que el umbral
#"OK" en caso contrario.

import sys
import shutil

if len(sys.argv) < 2:
    print("Falta el argumento del umbral")
    sys.exit(1)

umbral = int(sys.argv[1])

total, usado, libre = shutil.disk_usage("/")

porcentaje = (usado / total) * 100

if porcentaje >= umbral:
    print("ALERTA")
else:
    print("OK")

