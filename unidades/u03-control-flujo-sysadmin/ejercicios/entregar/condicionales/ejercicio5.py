#Pistas: librería pathlib, librería os
#Obtén el directorio actual con la clase Path de la librería pathlib e imprímelo por pantalla. Obtén su contenido con la función listdir de la librería os e imprime por pantalla. A continuación, comprueba si existe la carpeta "logs" en el directorio actual. Para ello, monta tú mismo la ruta para que sea de tipo Path.
#Si no existe, créala y muestra "Carpeta creada".
#Si existe, muestra "Carpeta ya existe".


from pathlib import Path
import os

carpeta = Path.cwd()
print(f"Directorio:  {carpeta} ")

contenido = os.listdir(carpeta)
print(f"Contenido:  {contenido}")

logs_path = carpeta / "logs"

if logs_path.exists() and logs_path.is_dir():
  print("Carpeta ya existe")
else:
  logs_path.mkdir(parents=True, exist_ok=True)
  print("Carpeta creada")