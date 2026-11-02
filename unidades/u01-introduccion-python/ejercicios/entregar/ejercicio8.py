#Un vendedor recibe un sueldo base más un 10% extra por comisión de sus ventas, el vendedor desea saber cuánto dinero obtendrá por concepto de comisiones por las tres ventas que realiza en el mes y el total que recibirá en el mes tomando en cuenta su sueldo base y comisiones.

sueldo_base = int(input("Escribe el sueldo base \n"))

comision = sueldo_base * 0.1
sueldo_total = sueldo_base + (comision * 3)

print(f"El sueldo total es {sueldo_total}")

