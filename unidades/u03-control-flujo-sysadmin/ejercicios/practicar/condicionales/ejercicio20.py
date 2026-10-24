#Una compañía de transporte internacional tiene servicio en algunos países de América del Norte, América Central, América del Sur, Europa y Asia. El costo por el servicio de transporte se basa en el peso del paquete y la zona a la que va dirigido. Lo anterior se muestra en la tabla:

peso = float(input("Gramos paquete: "))
zona = int(input("Zona a enviar (1. America Norte 2. America central 3. America del sur 4. Europa 5. Asia):"))

if zona == 1:
    total = peso * 24
elif zona == 2:
    total = peso * 20
elif zona == 3:
    total = peso * 21
elif zona == 4:
    total = peso * 10
elif zona == 5:
    total = peso * 18
else:
    print("Zona invalida")
    

print(f"Coste total: {total}")
