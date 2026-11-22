#Una persona adquirió un producto para pagar en 10 meses. El primer mes pagó 10 €, el segundo 20 €, el tercero 40 € y así sucesivamente. Es decir, cada mes el pago se dobla. Realizar un programa para determinar cuánto debe pagar mensualmente y el total de lo que pagó después de los 10 meses.


pago_base = 10

for i in range(1, 10 +1):
    pago_base = pago_base * 2
    print(f"En el mes numero {i} se debe pagar {pago_base}")

print(f"Despues de los 10 meses deberás pagar {pago_base}")