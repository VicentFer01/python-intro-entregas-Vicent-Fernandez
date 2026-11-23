#Pide por teclado un umbral de uso de disco (entre 0 y 100).

#Si no es válido, vuelve a pedirlo (máximo 3 intentos).

#A continuación, muestra el porcentaje real de uso de la raíz / y dí si supera o no el umbral.

#Librerías: import shutil


import shutil
counter = 0
max_intentos = 3
umbral = None

while counter < max_intentos:
    umbral = int(input("Umbral: "))

    if umbral <= 0 or umbral > 100:
        print("Valor no valido")
        counter = counter + 1
        break

    total, usado, libre = shutil.disk_usage("/")
    porcentaje_uso = (usado / total) * 100
    print(f"Usado: {porcentaje_uso}")

    if porcentaje_uso > umbral:
        print(f"El uso ({porcentaje_uso:.2f}%) SUPERA el umbral ({umbral}%).")
    else:
        print(f"El uso ({porcentaje_uso:.2f}%) NO supera el umbral ({umbral}%).")