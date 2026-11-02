#Una tienda ofrece un descuento del 15% sobre el total de la compra y un cliente desea saber cuánto deberá pagar finalmente por su compra.

base_compra = float(input("Introduce el total base de la compra \n"))
descuento = base_compra * 0.15
total_compra = base_compra - descuento

print(f"El total de la compra es {total_compra}")