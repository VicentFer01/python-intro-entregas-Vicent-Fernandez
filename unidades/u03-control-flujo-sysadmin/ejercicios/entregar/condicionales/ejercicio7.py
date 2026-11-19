# ejercicio7.py
# Archivo base para resolver el ejercicio.
# Completa el programa siguiendo el enunciado correspondiente.

# TODO: escribe tu solución aquí


from datetime import datetime

dia_actual = datetime.now().weekday()
if dia_actual == 5 or dia_actual == 6:
  print("Ventana de mantenimiento")
else:
  print("Operación normal")