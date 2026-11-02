#Ejercicio 4: Analizar y trocear IP v4
#Pista: strip, count, find y [:]
#Dada la IP '  192.168.001.010  ': limpia bordes, cuenta puntos, extrae el primer octeto (hasta primer '.')
#  y último octeto (desde último '.'). Imprime estos 2 octetos.

ip = '  192.168.001.010  '
ip_limpia = ip.strip()
puntos = ip.count('.')
print("Numero de puntos:", puntos)

pos1 = ip_limpia.find('.') 
pos2 = ip_limpia.find('.', pos1 + 1) 
pos3 = ip_limpia.find('.', pos2 + 1) 

primer_octeto = ip_limpia[ : pos1]
ultimo_octeto = ip_limpia [pos3 + 1 : ]

print(f"Primer octeto: {primer_octeto}")
print(f"Último octeto: {ultimo_octeto}")