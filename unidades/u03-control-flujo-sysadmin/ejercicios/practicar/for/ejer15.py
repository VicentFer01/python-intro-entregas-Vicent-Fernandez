#Una empresa les paga a sus empleados en base a las horas trabajadas durante la semana. Realizar un programa para determinar el sueldo semanal de cada uno de los N trabajadores y, además, calcular cuánto pagó la empresa por los N empleados en total.

total_empleados = int(input("Total empleados: "))
sueldo_hora = float(input("Sueldo hora: "))
coste_empresa = 0

for i in range(1 ,total_empleados +1):
    horas_trabajadas = float(input(f"Trabajador nº {i}, cuantas horas has trabajado esta semana?"))
    sueldo_trabajador = float(horas_trabajadas * sueldo_hora)
    print(f"Trabajador nº {i} ha trabajado {horas_trabajadas} horas y recibido {sueldo_trabajador} € de sueldo")
    coste_empresa = coste_empresa + sueldo_trabajador

print(f"Coste de mantener empleados semanalmente para la empresa es {coste_empresa}")



