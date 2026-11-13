#Realizar un programa para determinar cuánto ahorrará una persona en un año, si al final de cada mes deposita cantidades variables de dinero; además, se quiere saber cuánto lleva ahorrado cada mes.

ahorrado_total = 0

for i in range(1 , 13):
    ahorrado = int(input(f"Cuanto has ahorrado en el mes numero {i}?: "))

    ahorrado_total = ahorrado_total + ahorrado
    print(f"Ahorrado total {ahorrado_total}")



print(f"En total has ahorrado {ahorrado_total} ")