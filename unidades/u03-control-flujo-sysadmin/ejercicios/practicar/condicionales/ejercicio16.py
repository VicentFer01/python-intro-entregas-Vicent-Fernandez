#La política de cobro de una compañía telefónica es: cuando se realiza una llamada, el cobro es por el tiempo que ésta dura, de tal forma que los primeros cinco minutos cuestan 1 euro, los siguientes tres, 80 céntimos, los siguientes dos minutos, 70 céntimos, y a partir del décimo minuto, 50 céntimos. Además, se carga un impuesto de 3 % cuando es domingo, y si es otro día, en turno de mañana, 15 %, y en turno de tarde, 10 %. Realiza un programa para determinar cuánto debe pagar por cada concepto una persona que realiza una llamada.


minutos = float(input("Introduce la duración de la llamada en minutos: "))
dia = input("¿Qué día es? (Introduce 'domingo' u otro día): ")
turno = ""

if dia != "domingo":
    turno = input("Introduce el turno (mañana / tarde): ")

costo_base = 0.0

if minutos <= 5:
    costo_base = minutos * 1.00
elif minutos <= 8:
    costo_base = (5 * 1.00) + ((minutos - 5) * 0.80)
elif minutos <= 10:
    costo_base = (5 * 1.00) + (3 * 0.80) + ((minutos - 8) * 0.70)
else:
    costo_base = (5 * 1.00) + (3 * 0.80) + (2 * 0.70) + ((minutos - 10) * 0.50)

porcentaje_impuesto = 0.0

if dia == "domingo":
    porcentaje_impuesto = 0.03  
elif dia != "domingo":
    if turno == "mañana":
        porcentaje_impuesto = 0.15  
    elif turno == "tarde":
        porcentaje_impuesto = 0.10  
    

monto_impuesto = costo_base * porcentaje_impuesto
total_pagar = costo_base + monto_impuesto

print(f"Duración de la llamada: {minutos} minutos")
print(f"Costo base de la llamada: {costo_base:.2f} €")
print(f"Impuesto aplicado ({porcentaje_impuesto * 100:.0f}%): {monto_impuesto:.2f} €")
print(f"Total a pagar por la llamada: {total_pagar:.2f} €")