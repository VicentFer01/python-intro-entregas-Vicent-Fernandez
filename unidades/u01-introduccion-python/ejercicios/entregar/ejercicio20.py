#Diseñar un algoritmo que nos diga el dinero que tenemos (en euros y céntimos) después de pedirnos cuantas monedas tenemos (de 2€, 1€, 50 céntimos, 20 céntimos o 10 céntimos). Utiliza el operador %.

moneda2e = int(input("Introduce la cantidad de monedas de 2 euros: "))
moneda1e = int(input("INtrouce la cantidad de monedas de 1 euro: "))
moneda50c = float(input("Introduce la cantidad de monedas de 50c: "))
moneda20c = float(input("Introduce la cantidad de monedas de 20c: "))
moneda10c = float(input("Introduce la cantidad de monedas de 10c: "))

totalcent = (moneda2e * 200 + moneda1e * 100 + moneda50c * 50 + moneda20c * 20 + moneda10c * 10)

euros_total = totalcent // 100
cents_restantes = totalcent % 100       

print("Tienes", euros_total, "euros y", cents_restantes, "céntimos.")                      
