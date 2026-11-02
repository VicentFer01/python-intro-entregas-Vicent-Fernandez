#Ejercicio 6: Partes de un email institucional
#Pista: index/find y [:]
#Dado el email 'admin.redes@centro.edu', extrae el usuario (antes de '@'), el dominio (entre '@' y primer '.') y el tld (después del '.'). No uses bucles

email = "admin.redes@centro.edu"

arroba_pos = email.find("@")
pos2 = email.find(".", arroba_pos , )
pos3 = email.find(".", pos2 +1)

user = email[ : arroba_pos]
dominio = email[arroba_pos +1 : pos2]
tld = email[pos2 +1 : ]

print(f"{user}:{dominio}:{tld}")