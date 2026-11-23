#Pide una IP base tipo 192.168. (incluye el punto final).
#Pide el rango de subred (tercer octeto) inicio y fin, y el máximo host (último octeto).
#Para cada subred, muestra primero la gateway (x.x.<subred>.1) y luego los hosts del 2 al máximo, saltando los múltiplos de 5 (no asignables).

ip_base = input("IP base (ej. 192.168.): ")
subred_inicio = int(input("Subred inicio: "))
subred_fin = int(input("Subred fin: "))
max_host = int(input("Máximo host: "))

for subred in range(subred_inicio, subred_fin + 1):
    print(f"--- Subred {subred} ---")
    print(f"Gateway: {ip_base}{subred}.1")

    for host in range(2, max_host + 1):
        if host % 5 == 0:
            continue
        print(f"Host: {ip_base}{subred}.{host}")

        #no he sabido hacerlo yo