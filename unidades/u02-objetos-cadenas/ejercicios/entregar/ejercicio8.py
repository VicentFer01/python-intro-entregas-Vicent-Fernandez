#Ejercicio 8: Username a partir de nombre y apellido
#Pista: librería string, librería random, strip, replace, [:]
#Vamos a generar un nombre de usuario. Dado un nombre=' Ana ' y un apellido=' López ' genera su usuario con las primeras 3 letras del nombre + las 3 primeras letras de su apellido + dos dígitos aleatorios. Ten en cuenta que el nombre de usuario no puede tener vocales con acentos. Suponemos que sólo existen acentos en español.

import random
import string

nombre=" Ana "
apellido= " López "

nombre_limpio = nombre.strip().lower().replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u")
apellido_limpio = apellido.strip().lower().replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u")

user_1 = nombre_limpio[ : 3]
user_2 = apellido_limpio[ : 3]

digitos = random.choice(string.digits) + random.choice(string.digits)
final_user = user_1 + user_2 + digitos

print(final_user)