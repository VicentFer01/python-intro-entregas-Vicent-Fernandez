#El director de una escuela está organizando un viaje de estudios, y requiere determinar cuánto debe cobrar a cada alumno y cuánto debe pagar a la compañía de viajes por el servicio. La forma de cobrar es la siguiente: si son 100 alumnos o más, el costo por cada alumno es de 65 euros; de 50 a 99 alumnos, el costo es de 70 euros, de 30 a 49, de 95 euros, y si son menos de 30, el costo de la renta del autobús es de 2850 euros, sin importar el número de alumnos. Realiza un programa que permita determinar el pago a la compañía de autobuses y lo que debe pagar cada alumno por el viaje.


alumnos = int(input("Alumnos: "))

if alumnos > 0:
    if alumnos >= 100:
        costo_alumno = 65.0
        pago_compania = costo_alumno * alumnos
    elif alumnos >= 50:  
        costo_alumno = 70.0
        pago_compania = costo_alumno * alumnos
    elif alumnos >= 30:  
        costo_alumno = 95.0
        pago_compania = costo_alumno * alumnos
    else:  
        pago_compania = 2850.0
        costo_alumno = pago_compania / alumnos


    print(f"Pago total a la compañía de autobuses: {pago_compania:.2f} €")
    print(f"Lo que debe pagar individualmente cada alumno: {costo_alumno:.2f} €")
