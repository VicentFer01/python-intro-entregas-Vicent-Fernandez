productos = ["Leche", "Pan", "Agua"]
precios = [1.20, 0.90, 0.65]
cantidades = [2, 1, 6]

while True:
    print("\n--- GESTION DE LISTA DE LA COMPRA ---")
    print("1. Crear una nueva lista de la compra")
    print("2. Anadir un producto con su precio y cantidad")
    print("3. Eliminar un producto de la lista")
    print("4. Contar los productos en la lista")
    print("5. Anadir una lista de productos con precios y cantidades")
    print("6. Borrar toda la lista")
    print("7. Ordenar la lista por precio o cantidad")
    print("8. Calcular el importe total de la compra")
    print("9. Mostrar los productos de la lista")
    print("10. Salir")

    opcion = int(input("Opcion: "))

    if opcion == 1:
        productos = []
        precios = []
        cantidades = []
        print("Nueva lista creada.")

    elif opcion == 2:
        prod = input("Producto: ")
        prec = float(input("Precio: "))
        cant = int(input("Cantidad: "))
        productos = productos + [prod]
        precios = precios + [prec]
        cantidades = cantidades + [cant]

    elif opcion == 3:
        borrar = input("Producto a eliminar: ")
        encontrado = -1
        for i in range(len(productos)):
            if productos[i] == borrar:
                encontrado = i
                break
        if encontrado != -1:
            del productos[encontrado]
            del precios[encontrado]
            del cantidades[encontrado]
            print("Producto eliminado.")
        else:
            print("No encontrado.")

    elif opcion == 4:
        print("Total de productos:", len(productos))

    elif opcion == 5:
        texto_prod = input("Productos separados por coma: ")
        texto_prec = input("Precios separados por coma: ")
        texto_cant = input("Cantidades separadas por coma: ")

        nuevos_prod = texto_prod.split(",")
        nuevos_prec = texto_prec.split(",")
        nuevos_cant = texto_cant.split(",")

        for i in range(len(nuevos_prod)):
            productos = productos + [nuevos_prod[i]]
            precios = precios + [float(nuevos_prec[i])]
            cantidades = cantidades + [int(nuevos_cant[i])]

    elif opcion == 6:
        productos = []
        precios = []
        cantidades = []
        print("Lista borrada.")

    elif opcion == 7:
        criterio = input("Ordenar por 'precio' o 'cantidad': ")
        for i in range(len(productos)):
            for j in range(i + 1, len(productos)):
                cambiar = False
                if criterio == "precio" and precios[j] < precios[i]:
                    cambiar = True
                elif criterio == "cantidad" and cantidades[j] < cantidades[i]:
                    cambiar = True

                if cambiar:
                    productos[i], productos[j] = productos[j], productos[i]
                    precios[i], precios[j] = precios[j], precios[i]
                    cantidades[i], cantidades[j] = cantidades[j], cantidades[i]

    elif opcion == 8:
        total = 0
        for i in range(len(productos)):
            total = total + (precios[i] * cantidades[i])
        print("Importe total:", total)

    elif opcion == 9:
        for i in range(len(productos)):
            print(productos[i], "- Unidades:", cantidades[i], "- Precio:", precios[i])

    elif opcion == 10:
        break

    else:
        print("Opcion no valida")