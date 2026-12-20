#Realiza un programa que lea por teclado las 5 notas obtenidas por un alumno. Debes controlar que las notas estén comprendidas entre 0 y 10 y pueden contener decimales. A continuación, debe mostrar todas las notas indicando su orden, es decir, “Nota 1: 5.5, Nota 2: 6, ...”, debe mostrar también la nota media, la nota más alta que ha sacado y la menor.

l = []

for i in range(5):
    nota = float(input(f"Nota numero {i} : "))

    if nota < 0 or nota > 10:
        print("Valor no valido")
        continue

    l.append(nota)


for numero in l:
    print(numero)


nota_media =  sum(l) / len(l)
maximo = max(l)
minimo = min(l)
print(f"Nota media: {nota_media}")
print(f"Nota maxima: {maximo}" )
print(f"Nota minima: {minimo}")

