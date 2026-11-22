#Crea un programa que modifique el ejercicio 16 para que muestre las tablas de multiplicar sin mostrar los resultados que sean múltiplos de 3. Utiliza la palabra clave continue.

for i in range(1, 5 + 1):
    print(f"Tabla de {i}")
    for j in range(1 ,10 + 1):
        resultado = i * j   


        if resultado % 3 == 0:
            continue
        
        print(resultado)
