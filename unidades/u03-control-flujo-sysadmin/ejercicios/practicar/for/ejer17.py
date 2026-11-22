#Una empresa les paga a sus empleados en base a las horas trabajadas durante la semana. Realizar un programa para determinar el sueldo semanal de cada uno de los N trabajadores y, además, calcular cuánto pagó la empresa por los N empleados en total. Utiliza un bucle anidadi


total_empleados = int(input("Total empleados: "))
coste_empresa = 0
total_horas_semana = 0

for i in range(1 ,total_empleados +1):
    sueldo_hora = float(input(f"Cual es tu sueldo hora trabajador nº {i}: "))
    dias_trabajados = int(input("Cuantos dias has trabajado esta semana?: "))


    for j in range(1 , dias_trabajados +1 ):
        horas_trabajadas_hoy = int(input(f"Cuantas horas has trabajado el dia de la semana {j} trabajador nº {i} "))
        total_horas_semana = total_horas_semana + horas_trabajadas_hoy
        sueldo_semana = total_horas_semana * sueldo_hora



    print(f"Trabajador nº {i} ha trabajado {total_horas_semana} horas y recibido {sueldo_semana} € de sueldo")
    coste_empresa = coste_empresa + sueldo_semana

print(f"Coste de mantener empleados semanalmente para la empresa es {coste_empresa}")