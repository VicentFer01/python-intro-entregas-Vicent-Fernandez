import shutil 
from pathlib import Path 

origen = Path("backup.zip") 
destino = Path("copias/backup.zip") 

# Crear carpeta destino si no existe 
destino.parent.mkdir(exist_ok=True) 

if origen.exists(): 
    shutil.copy(origen, destino) 
    print("Backup copiado a carpeta 'copias'.")
    