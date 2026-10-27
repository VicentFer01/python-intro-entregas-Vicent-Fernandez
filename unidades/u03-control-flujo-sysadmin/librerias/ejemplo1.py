from pathlib import Path 

ruta = Path.cwd() 
print("Ruta actual:", ruta) 

# Crear carpeta ejercicios si no existe 
carpeta_ejer = ruta / "ejercicios" 
if not carpeta_ejer.exists(): 
    carpeta_ejer.mkdir() 
    print("Carpeta 'ejercicios' creada.") 
else:
    print("Carpeta ya existe")