#Un ciclista parte de una ciudad A a las HH horas, MM minutos y SS segundos. El tiempo de viaje hasta llegar a otra ciudad B es de T segundos. Escribir un algoritmo que determine la hora de llegada a la ciudad B.

hora = int(input("introduce la hora de salida: "))
min = int(input("Introduce los mins de salida: "))
sec = int(input("Introduce los secs de salida: "))

distancia_secs = int(input("Introduce distancia en secs: "))

hora_secs = hora * 3600
mins_secs = min * 60

secs_totales = hora_secs + mins_secs + sec + distancia_secs

hora_total = secs_totales // 3600   


mins_total = secs_totales % 3600   
mins_llegada = mins_total // 60

secs_llegada = mins_total % 60

print(f"La llegada sera a {hora_total}:{mins_llegada}:{secs_llegada}")






