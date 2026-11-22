#Genera mediante un bucle 7 nombres de ficheros backup a partir de hoy en formato backup_AAAA_MM_DD.zip e imprímelos.
#Es decir, backup_2025_11_15.zip, backup_2025_11_16.zip, etc.
#Librerías: from datetime import datetime, timedelta

from datetime import datetime
from datetime import timedelta

hoy = datetime.now()


for i in range(7 +1):
    fecha = hoy + timedelta(days=i)
    nombre_fichero = fecha.strftime("backup_%Y_%m_%d.zip")
    print(nombre_fichero)



