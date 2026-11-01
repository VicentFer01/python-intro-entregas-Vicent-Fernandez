
from pathlib import Path
import shutil

directorio = Path.cwd()
config_path = directorio / "config.ini"
ejemplo_path = directorio / "config.example.ini"

if config_path.exists():
  print("Config existente")
else:
  if not ejemplo_path.exists():
    print("Falta el archivo de ejemplo")
  else:
    shutil.copy(ejemplo_path, config_path)
    print("Carpeta/Archivo de configuración creado con éxito desde el ejemplo.")