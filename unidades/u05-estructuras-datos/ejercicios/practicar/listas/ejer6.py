#Crea un programa que pida un número de mes al usuario entre 1 y 12 (por ejemplo, el 4, que sería abril) y diga cuántos días tiene (por ejemplo, 30) y el nombre del mes. Debes usar listas para guardar los días de los meses y los nombres. Para simplificarlo vamos a suponer que febrero tiene 28 días. Controla con un bucle while que el número de mes esté entre 1 y 12.

l_meses = ["Enero" , "Febrero" , "Marzo" , "Abril" , "Mayo" , "Junio" , "Julio" , "Agosto" , "Septimbre" , "Octubre" , "Noviembre" , "Diciembre"]
l_dias = ["31" , "28" , "31" , "30" , "31" , "30" , "31" , "31" , "30" , "31", "30" , "31"]

n_mes = 0
while n_mes < 1 or n_mes > 12:
    n_mes = int(input("Numero mes: "))
    


print(f"El mes es {l_meses[n_mes -1]} y tiene {l_dias[n_mes -1]}")
