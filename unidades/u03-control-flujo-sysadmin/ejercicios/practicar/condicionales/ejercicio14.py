#La asociación de vinicultores tiene como política fijar un precio inicial al kilo de uva, la cual se clasifica en tipos A y B, y además en tamaños 1 y 2. Cuando se realiza la venta del producto, ésta es de un solo tipo y tamaño, se requiere determinar cuánto recibirá un productor por la uva que entrega en un embarque, considerando lo siguiente: si es de tipo A, se le cargan 20 céntimos al precio inicial cuando es de tamaño 1; y 30 céntimos si es de tamaño 2. Si es de tipo B, se rebajan 30 céntimos cuando es de tamaño 1, y 50 céntimos cuando es de tamaño 2. Realiza un programa para determinar la ganancia obtenida.

precio_inicial = float(input("Introduce el precio inicial por kilo de uva: "))
tipo = input("Introduce el tipo de uva (A o B): ")
tamano = int(input("Introduce el tamaño de la uva (1 o 2): "))
kilos = float(input("Introduce los kilos de uva entregados en el embarque: "))

ajuste = 0.0

if tipo == 'A':
    if tamano == 1:
        ajuste = 0.20  
    elif tamano == 2:
        ajuste = 0.30  # 
    else:
        print("Tamaño no válido")

elif tipo == 'B':
    if tamano == 1:
        ajuste = -0.30  
    elif tamano == 2:
        ajuste = -0.50 
    else:
        print("Tamaño no válido")
else:
    print("Tipo de uva no válido.")

precio_final_kilo = precio_inicial + ajuste
ganancia_total = precio_final_kilo * kilos

print(f"Precio inicial por kilo: {precio_inicial:.2f} €")
print(f"Ajuste aplicado: {ajuste:+.2f} €")
print(f"Precio final por kilo: {precio_final_kilo:.2f} €")
print(f"Cantidad entregada: {kilos} kg")
print(f"Ganancia total obtenida: {ganancia_total:.2f} €")