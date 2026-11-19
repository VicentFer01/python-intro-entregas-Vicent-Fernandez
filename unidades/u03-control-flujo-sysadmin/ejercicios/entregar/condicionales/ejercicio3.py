#Ejercicio 3: Detectar SO y gestor recomendado
#Pistas: librería platform
#Detecta e imprime el sistema operativo, la versión y el procesador del equipo en donde se ejecuta el script. A continuación, muestra el gestor de paquetes recomendado según las siguientes indicaciones:
#Windows -> "winget"
#Linux -> "apt"
#macOS (Darwin) -> "brew"
#Para otros sistemas, muestra "gestor no definido".

import platform 

print("Sistema operativo:", platform.system()) 
print("Versión:", platform.release()) 
print("Procesador:", platform.processor()) 

if platform.system() == "Windows": 
    print("Winget")

elif platform.system() == "Linux":
    print("apt")

elif platform.system() == "Darwin":
    print("brew")

else:
    print("Gestor no definido")