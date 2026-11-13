#Realiza un programa que muestre la tabla de multiplicar de los números 1,2,3,4 y 5. Utiliza un bucle anidado

for i in range(1, 5 + 1):
    print(f"Tabla de {i}")
    for j in range(1 ,10 + 1):
        resultado = i * j   
        print(resultado)
