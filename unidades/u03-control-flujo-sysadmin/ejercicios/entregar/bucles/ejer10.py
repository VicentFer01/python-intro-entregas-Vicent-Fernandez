#Pide por teclado nombres de archivos de backup hasta que el usuario introduzca FIN.
#Cuenta cuántos terminan en .zip y cuántos en .tar.gz o .tgz y muéstralo al final. Cuenta también los archivos introducidos con cualquier otra extensión.
#Librerías: from pathlib import Path


from pathlib import Path

archivo = ""
zip_counter = 0
tar_counter = 0
otros_counter = 0

while archivo != "FIN":

    archivo = input("Archivo: ")

    if archivo.endswith(".zip"):
        zip_counter =+ 1
    elif archivo.endswith(".tar.gz") or archivo.endswith(".tgz"):
        tar_counter =+ 1
    else:
        otros_counter =+ 1

    print(f"ZIP COUNTER: {zip_counter}")
    print(f"TAR COUNTER: {tar_counter}")
    print(f"Otros: {otros_counter}")