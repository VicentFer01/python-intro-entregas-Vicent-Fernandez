#Ejercicio 1: Alerta por uso de disco #Pistas: shutil.disk_usage, sys.argv
#Pide (por argumento) un umbral de uso de disco en porcentaje (por ejemplo, 85). Obtén el uso de disco de la raíz y muestra:
#"ALERTA" si el porcentaje es mayor o igual que el umbral
#"OK" en caso contrario.

import sys
import shutil

total, usado, libre = shutil.disk_usage("/")

if len(sys.argv) >= 2:
    argumento = int(sys.argv[1]) 
else:
    print("No has pasado parametro")


   

