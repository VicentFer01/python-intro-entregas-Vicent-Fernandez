#Una empresa quiere tener el registro de las horas que trabaja diariamente un empleado durante la semana (seis días) para determinar el total de éstas, así como el sueldo que recibirá por las horas trabajadas. Por tanto, deberás pedir por teclado cuantas horas ha trabajado cada día, así como a cuánto cobra la hora. El precio por hora es único.


sueldo_hora = int(input("Cuanto cobras a la hora €: "))
horas_total = 0

for i in range(1, 6 +1):
    horas_dia = int(input(f"Cuantas horas has trabajado el dia de la semana {i}: "))

    horas_total = horas_total + horas_dia

sueldo_semana = horas_total * sueldo_hora
print(f"Has trabajado un total de {horas_total} horas, Tu sueldo de esta semana es de {sueldo_semana} €")