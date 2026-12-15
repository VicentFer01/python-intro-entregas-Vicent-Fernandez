#Elabora un pequeño programa que gestionará una lista de la compra. El programa mostrará un menú con las opciones disponibles. Las opciones son las siguientes:
#Se trata de implementar cada una de las acciones. La opción 2 añade un solo elemento a la lista, por ejemplo, leche, mientras que la opción 5 es capaz de añadir varios elementos a la lista de una vez, escritos separados por coma, por ejemplo, cereales,jamón,agua

l = ["Leche" , "Pan" , "Agua"]

while True:

    print("\nGestión de Lista de la Compra") 
    print("1. Mostrar la lista") 
    print("2. Añadir elementos a la lista") 
    print("3. Borrar elementos de la lista") 
    print("4. Contar elementos de la lista") 
    print("5. Añadir una lista de elementos a la ya existente") 
    print("6. Borrar toda la lista") 
    print("7. Salir")
    opcion = int(input("Opcion: "))

    

    if opcion == 1:
        print(l)
    elif opcion == 2:
        nuevo_elemento = input("Elemento añadir:")
        l.append(nuevo_elemento)
    elif opcion == 3:
        borrar = input("Eliminar producto: ")
        l.remove(borrar)
    elif opcion == 4:
        print(f"Hay un total de "  + str(len(l)) + " elementos")
    elif opcion == 5:
        len_lista_nueva = input("Total elementos añadir")
        l_nueva = []
        for i in range(len_lista_nueva):
            l_nueva[i] = input(f"Valor {i}:  ")
            l.append(l_nueva[i])
    elif opcion == 6:
        l.remove
    elif opcion == 7:
        break
    else:
        print("Valor no valido")
        continue






