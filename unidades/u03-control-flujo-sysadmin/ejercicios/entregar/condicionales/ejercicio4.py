#Ejercicio 4: Validar hostname con ciertas características
#Pistas: sys.argv
#Dado un hostname (que se pide como argumento), muestra:
#"VÁLIDO" si empieza por "PC-" y su longitud es al menos 7
#"NO VÁLIDO" en caso contrario


import sys

if len(sys.argv) < 2:
        sys.exit(1)

host = (str(sys.argv[1]))

if (host.startswith("PC-") and len(host) > 7):
        print("Valido")
else:
        print("No valido")
