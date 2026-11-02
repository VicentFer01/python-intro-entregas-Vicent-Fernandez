#Ejercicio 5: Fecha desde nombre de backup
#Pista: find, [:] y replace
#Dado un nombre de archivo llamado 'backup_2025_09_03.tar.gz' extrae la fecha en formato '03-09-2025' (puedes extraer el año, mes y día y luego unirlos con guiones) e imprímela. Luego cambia a '.zip' el nombre del archivo original y muéstralo.

file = "backup_2025_09_03.tar.gz"

pos1 = file.find("_") ## 6
pos2 = file.find("_", pos1 +1 , ) ##11
pos3 = file.find("_", pos2 +1 ,) ## 14
pos4 = file.find(".", pos3 +1 ,) # 17
pos5 = file.find(".", pos4 +1 ,) ## 21

año = file[pos1 +1 : pos2]
mes = file[pos2 +1 : pos3]
dia = file[pos3 +1 : pos4]

extension = file[pos5 +1 : ]
reemplazo = file.replace(extension, "zip")

print(reemplazo)
fecha = print(f"{año}-{mes}-{dia}")



